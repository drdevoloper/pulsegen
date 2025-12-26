import requests
from bs4 import BeautifulSoup
from collections import deque

from crawler.url_utils import is_valid_doc_url, resolve_url


class DocumentationCrawler:
    """
    Crawls documentation websites and extracts raw HTML content
    from relevant internal pages.
    """

    def __init__(self, base_url, max_pages=100):
        self.base_url = base_url
        self.max_pages = max_pages

        self.visited_urls = set()
        self.pages_data = []

    def fetch_page(self, url):
        """
        Fetches a single page and returns its HTML content.
        """
        try:
            response = requests.get(url, timeout=10)
            if (
                response.status_code == 200
                and "text/html" in response.headers.get("Content-Type", "")
            ):
                return response.text
        except requests.RequestException:
            pass
        return None

    def extract_links(self, html, current_url):
        """
        Extracts valid internal documentation links.
        """
        soup = BeautifulSoup(html, "html.parser")
        links = set()

        for anchor in soup.find_all("a", href=True):
            resolved_url = resolve_url(current_url, anchor["href"])

            if is_valid_doc_url(self.base_url, resolved_url):
                links.add(resolved_url)

        return links

    def crawl(self):
        """
        Starts crawling from the base URL and
        collects documentation pages.
        """
        queue = deque([self.base_url])

        while queue and len(self.visited_urls) < self.max_pages:
            current_url = queue.popleft()

            if current_url in self.visited_urls:
                continue

            html = self.fetch_page(current_url)
            if not html:
                continue

            self.visited_urls.add(current_url)

            self.pages_data.append({
                "url": current_url,
                "html": html,
            })

            for link in self.extract_links(html, current_url):
                if link not in self.visited_urls:
                    queue.append(link)

        return self.pages_data
