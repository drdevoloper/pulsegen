from bs4 import BeautifulSoup


class HTMLCleaner:
    """
    Cleans raw HTML content by removing non-essential elements
    and extracting meaningful documentation text.
    """

    def __init__(self):
        self.remove_tags = [
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "form",
            "noscript",
        ]

    def clean_html(self, html):
        """
        Removes unwanted HTML elements and returns cleaned soup.
        """
        soup = BeautifulSoup(html, "html.parser")

        # Remove unwanted tags
        for tag in self.remove_tags:
            for element in soup.find_all(tag):
                element.decompose()

        return soup

    def extract_text_blocks(self, soup):
        """
        Extracts structured text blocks such as headings,
        paragraphs, and lists.
        """
        content_blocks = []

        for element in soup.find_all(["h1", "h2", "h3", "p", "li"]):
            text = element.get_text(strip=True)

            if not text or len(text) < 20:
                continue

            content_blocks.append(
                {
                    "tag": element.name,
                    "text": text,
                }
            )

        return content_blocks

    def process(self, html):
        """
        Full pipeline: clean HTML and extract content blocks.
        """
        soup = self.clean_html(html)
        blocks = self.extract_text_blocks(soup)
        return blocks
