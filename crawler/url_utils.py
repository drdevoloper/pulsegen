from urllib.parse import urlparse, urljoin


IGNORED_EXTENSIONS = (
    ".pdf",
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".svg",
    ".zip",
    ".mp4",
    ".avi",
)


def normalize_url(url: str) -> str:
    """
    Normalizes URL by removing fragments and trailing slashes.
    """
    url = url.split("#")[0]
    return url.rstrip("/")


def is_same_domain(base_url: str, target_url: str) -> bool:
    """
    Checks if target URL belongs to the same domain as base URL.
    """
    return urlparse(base_url).netloc == urlparse(target_url).netloc


def is_valid_doc_url(base_url: str, target_url: str) -> bool:
    """
    Validates whether a URL should be crawled.
    """
    parsed = urlparse(target_url)

    if parsed.scheme not in ("http", "https"):
        return False

    if not is_same_domain(base_url, target_url):
        return False

    if target_url.lower().endswith(IGNORED_EXTENSIONS):
        return False

    return True


def resolve_url(base_url: str, link: str) -> str:
    """
    Resolves relative URLs into absolute URLs.
    """
    return normalize_url(urljoin(base_url, link))
