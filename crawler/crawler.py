import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time
import random
import logging
from collections import deque

logger = logging.getLogger(__name__)


class WebCrawler:
    def __init__(self, base_url, max_pages=25):
        self.base_url = base_url.rstrip("/")
        self.max_pages = max_pages
        self.visited = set()
        self.queue = deque([self.base_url])
        self.pages = {}

        self.domain = urlparse(self.base_url).netloc

    
    def is_valid_link(self, url):
        """
        Allow same-domain internal links only.
        """
        parsed_base = urlparse(self.base_url)
        parsed_url = urlparse(url)

        # Allow relative or same-domain links
        if parsed_url.netloc and parsed_url.netloc != parsed_base.netloc:
            return False

        banned_keywords = [
            "/login", "/signup", "/auth", "/privacy",
            "/terms", "/careers", "/pricing", "#"
        ]

        return not any(bad in url.lower() for bad in banned_keywords)

    def fetch_page(self, url):
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0 Safari/537.36"
            )
        }

        try:
            response = requests.get(url, headers=headers, timeout=25)
            response.raise_for_status()
            return response.text

        except requests.exceptions.ReadTimeout:
            logger.warning(f"Timeout while fetching {url}")
            return None

        except requests.exceptions.RequestException as e:
            status = e.response.status_code if e.response else "N/A"
            logger.warning(f"Failed to fetch {url} (status={status})")
            return None

    def extract_links(self, html, current_url):
        soup = BeautifulSoup(html, "html.parser")
        links = set()

        for a in soup.find_all("a", href=True):
            link = urljoin(current_url, a["href"])
            link = link.split("#")[0]

            if self.is_valid_link(link):
                links.add(link)

        return links

    def crawl(self):
        while self.queue and len(self.visited) < self.max_pages:
            current_url = self.queue.popleft()

            if current_url in self.visited:
                continue

            logger.info(f"Crawling: {current_url}")
            self.visited.add(current_url)

            time.sleep(random.uniform(1.0, 2.0))  # polite delay

            html = self.fetch_page(current_url)
            if not html:
                continue

            self.pages[current_url] = html

            for link in self.extract_links(html, current_url):
                if link not in self.visited:
                    self.queue.append(link)

        logger.info(f"Crawling completed. Pages crawled: {len(self.pages)}")
        return [
                    {"url": url, "html": html}
                    for url, html in self.pages.items()
                ]
