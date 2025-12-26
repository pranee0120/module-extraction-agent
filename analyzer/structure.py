from bs4 import BeautifulSoup
from collections import defaultdict


def extract_structure(html_text):
    """
    Extracts hierarchical structure from HTML content.
    Returns a nested dictionary:
    """

    soup = BeautifulSoup(html_text, "lxml")

    # Remove noisy tags
    for tag in soup(["nav", "footer", "header", "aside", "script", "style"]):
        tag.decompose()

    structure = defaultdict(lambda: defaultdict(str))

    current_module = None
    current_submodule = None

    # Detect if h1 exists at all
    has_h1 = bool(soup.find("h1"))

    # Iterate in document order
    for element in soup.find_all(["h1", "h2", "h3", "p", "li"]):

        # MODULE LEVEL
        if element.name == "h1":
            current_module = element.get_text(strip=True)
            current_submodule = None

        elif element.name == "h2":
            if has_h1:
                # h2 is submodule if h1 exists
                current_submodule = element.get_text(strip=True)
            else:
                # h2 is module if no h1 exists
                current_module = element.get_text(strip=True)
                current_submodule = None

        # SUBMODULE LEVEL
        elif element.name == "h3":
            if current_module:
                current_submodule = element.get_text(strip=True)

        # CONTENT
        elif element.name in ["p", "li"]:
            text = element.get_text(strip=True)
            if not text or not current_module:
                continue

            if current_submodule:
                structure[current_module][current_submodule] += text + " "
            else:
                structure[current_module]["_overview"] += text + " "

    return structure
