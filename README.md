# AsyncPy-Crawler 🕷️

A high-performance, asynchronous web crawler built with Python, asyncio, and aiohttp. This tool recursively maps a target domain, extracts key metadata (H1s, paragraphs, and images), and exports the results to a structured CSV report.

## 🚀 Key Features
* **Asynchronous Architecture:** Leverages asyncio for non-blocking I/O, allowing for high-speed crawling without sequential bottlenecks.
* **Concurrency Management:** Implements asyncio.Semaphore to limit concurrent requests, ensuring responsible crawling and preventing server-side blocking.
* **Recursive Discovery:** Automatically discovers and follows internal links while respecting domain boundaries.
* **Strict Rate Limiting:** Features a thread-safe locking mechanism to enforce a max_pages limit, effectively handling race conditions in concurrent environments.
* **Data Persistence:** Generates a report.csv with semicolon-delimited lists for easy data analysis.

## 🛠️ Technical Stack
* **Language:** Python 3.12+
* **HTTP Client:** aiohttp
* **Parsing:** BeautifulSoup4
* **Environment:** Managed with uv (or pip)

## 📦 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/jspillers10/async-web-scraper.git](https://github.com/jspillers10/async-web-scraper.git)
   cd async-web-scraper
   ```
2. **Run the crawler:**
  ```bash
  # Usage: python main.py <url> <concurrency> <max_pages>
  python main.py [https://crawler-test.com/](https://crawler-test.com/) 5 20
  ```
3. **Run Tests**
  ```bash
  python test_crawl.py
  ```
