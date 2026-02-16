from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup

def normalize_url(url:str) -> str:
    """
    Normalize a URL into a standard format.

    Args:
        url (str): the input url

    Returns:
        str: The normalized url
    """
    parsed_url = urlparse(url)
    full_path = f"{parsed_url.netloc}{parsed_url.path}"
    full_path = full_path.rstrip("/")
    return full_path.lower()

def get_h1_from_html(html):
    soup = BeautifulSoup(html, "html.parser")
    h1 = soup.find("h1")
    if h1 is None:
        return ""
    return h1.get_text()

def get_first_paragraph_from_html(html):
    soup = BeautifulSoup(html, "html.parser")
    p = soup.select_one("main p")
    if p is None:
        p = soup.select_one("p")
    if p is None:
        return ""
    return p.get_text()

def get_urls_from_html(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    urls = []
    for a in soup.find_all("a"):
        href = a.get("href")
        if href is None:
            continue
        url = urljoin(base_url, href)
        urls.append(url)
    return urls

def get_image_urls_from_html(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    urls = []
    for img in soup.find_all("img"):
        src = img.get("src")
        if src is None:
            continue
        url = urljoin(base_url, src)
        urls.append(url)
    return urls

def extract_page_data(html, page_url):
    return {
        "url": page_url,
        "h1": get_h1_from_html(html),
        "first_paragraph": get_first_paragraph_from_html(html),
        "outgoing_links": get_urls_from_html(html, page_url),
        "image_urls": get_image_urls_from_html(html, page_url),
    }