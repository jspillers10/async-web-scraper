import sys
from crawl import normalize_url, extract_page_data
from csv_report import write_csv_report
from urllib.parse import urlparse
import asyncio
import aiohttp

class AsyncCrawler:
    def __init__(self, base_url, max_concurrency=10, max_pages=100):
        self.base_url = base_url
        self.base_domain = urlparse(base_url).netloc
        self.page_data = {}
        self.lock = asyncio.Lock()
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.session = None
        self.max_pages = max_pages
        self.should_stop = False
        self.all_tasks = set()

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    async def add_page_visit(self, normalized_url):
        async with self.lock:
            if self.should_stop:
                return False
            
            if normalized_url in self.page_data:
                return False

            if len(self.page_data) >= self.max_pages:
                self.should_stop = True
                print("Reached maximum number of pages to crawl")
                for task in self.all_tasks:
                    task.cancel()
                return False
            
            self.page_data[normalized_url] = None
            return True

    async def get_html(self, url):
        try:
            async with self.session.get(url, headers={"User-Agent": "BootCrawler/1.0"}) as resp:
                if resp.status >= 400:
                    raise Exception(f"Error-level code: {resp.status}")

                content_type = resp.headers.get("content-type", "")
                if "text/html" not in content_type:
                    raise Exception(f'HTTP header {content_type} returned, but "text/html" was expected')

                return await resp.text()
        except aiohttp.ClientError as e:
            raise Exception(f"Network error: {e}")
    
    async def crawl_page(self, current_url):
        if self.should_stop:
            return
        
        if urlparse(current_url).netloc != self.base_domain:
            return

        normalized = normalize_url(current_url)
        is_new = await self.add_page_visit(normalized)
        if not is_new:
            return

        print(f"Crawling: {current_url}")

        try:
            async with self.semaphore:
                html = await self.get_html(current_url)
        except Exception as e:
            print(f"Error fetching {current_url}: {e}")
            return

        data = extract_page_data(html, current_url)

        async with self.lock:
            self.page_data[normalized] = data

        new_tasks = []
        for link in data.get("outgoing_links", []):
            if self.should_stop:
                break
            
            normalized_link = normalize_url(link)
            if normalized_link in self.page_data:
                continue

            task = asyncio.create_task(self.crawl_page(link))
            self.all_tasks.add(task)
            new_tasks.append(task)

        if new_tasks:
            try:
                await asyncio.gather(*new_tasks, return_exceptions=True)
            finally:
                for t in new_tasks:
                    self.all_tasks.discard(t)

    async def crawl(self):
        await self.crawl_page(self.base_url)
        return self.page_data
    

async def crawl_site_async(base_url, max_concurrency=10, max_pages=100):
    async with AsyncCrawler(base_url, max_concurrency, max_pages) as crawler:
        final_data = await crawler.crawl()
        return final_data
    

async def main_async():
    if len(sys.argv) < 2:
        print("Usage: python main.py <url> [max_concurrency] [max_pages]")
        sys.exit(1)

    base_url = sys.argv[1]

    max_concurrency = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    max_pages = int(sys.argv[3]) if len(sys.argv) > 3 else 100

    print(f"starting crawl of: {base_url}")
    print(f"Settings: Concurrency={max_concurrency}, Max Pages={max_pages}")
    page_data = await crawl_site_async(base_url, max_concurrency, max_pages)
    
    print(f"\nCrawl complete. Found {len(page_data)} pages")
    print("Writing results to report.csv...")

    write_csv_report(page_data)

    print("Done!")

if __name__ == "__main__":
    asyncio.run(main_async())
