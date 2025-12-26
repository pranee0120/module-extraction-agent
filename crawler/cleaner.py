from bs4 import BeautifulSoup

def clean_html(html_text):
    """
    Cleans unwanted sections from HTML text.
    """
    soup = BeautifulSoup(html_text, "lxml")

    # Remove common noisy tags
    for tag in soup(["nav", "footer", "header", "aside", "script", "style"]):
        tag.decompose()

    return soup.get_text(separator=" ", strip=True)
