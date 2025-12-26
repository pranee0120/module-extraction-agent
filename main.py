import os
import argparse
import json
from utils.validators import is_valid_url, is_reachable
from utils.logger import get_logger
from crawler.crawler import WebCrawler
from analyzer.structure import extract_structure
from analyzer.consolidator import consolidate_structures
from analyzer.summarizer import summarize_text

logger = get_logger(__name__)


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Module Extraction AI Agent"
    )
    parser.add_argument(
        "--urls",
        nargs="+",
        required=True,
        help="One or more documentation URLs"
    )
    return parser.parse_args()

def is_valid_url(url):
    """
    Basic URL format validation.
    Avoids rejecting enterprise docs.
    """
    return isinstance(url, str) and url.startswith(("http://", "https://"))

def run_pipeline(urls):
    """
    Core pipeline:
    URLs → Crawl → Extract → Consolidate → Summarize
    """

    from crawler.crawler import WebCrawler

    pages = []

    #  CRAWLING PHASE 
    for url in urls:
        crawler = WebCrawler(url, max_pages=30)
        crawled_pages = crawler.crawl()

        # Ensure list of dicts
        for p in crawled_pages:
            if isinstance(p, dict) and "html" in p:
                pages.append(p)
    print("Total crawled pages:", len(pages))
    if pages:
        print("Sample HTML length:", len(pages[0]["html"]))

    #  EXTRACTION PHASE
    all_structures = []

    for page in pages:
        html_text = page["html"]

        if not html_text:
            continue

        structure = extract_structure(html_text)
        if structure:
            all_structures.append(structure)

    consolidated_structure = consolidate_structures(all_structures)

    #SUMMARIZATION PHASE
    final_output = []

    for module, submodules in consolidated_structure.items():
        module_text = " ".join(submodules.values())
        module_description = summarize_text(module_text, max_sentences=3)

        submodule_descriptions = {}
        for submodule, text in list(submodules.items())[:8]:
            submodule_descriptions[submodule] = summarize_text(
                text, max_sentences=2
            )

        final_output.append({
            "module": module,
            "Description": module_description,
            "confidence": calculate_confidence(module_text),
            "Submodules": {
                sub: {
                    "description": desc,
                    "confidence": calculate_confidence(desc)
                     }
                for sub, desc in submodule_descriptions.items()
                         }})

    return final_output
def calculate_confidence(text: str) -> float:
    """
    Simple heuristic confidence score based on text length.
    """
    if not text:
        return 0.0
    return round(min(0.95, 0.4 + len(text) / 2000), 2)


def main():
    args = parse_arguments()
    urls = args.urls

    valid_urls = []

    for url in urls:
        logger.info(f"Validating URL: {url}")

        if not is_valid_url(url):
            logger.error(f"Invalid URL format: {url}")
            continue

        if not is_reachable(url):
            logger.error(f"URL not reachable: {url}")
            continue

        valid_urls.append(url)
        logger.info(f"URL accepted: {url}")

    if not valid_urls:
        logger.error("No valid URLs provided. Exiting.")
        return
    logger.info(f"Validated URLs: {valid_urls}")

    for url in valid_urls:
        logger.info(f"Starting crawler for: {url}")

        crawler = WebCrawler(url, max_pages=30)
        pages = crawler.crawl()

        logger.info(f"Extracted {len(pages)} pages from {url}")

        # Print sample content (for verification)
        for page_url, content in list(pages.items())[:1]:
            logger.info(f"Sample content from {page_url}(length={len(content)})")
    
    all_structures = []

    for page_url, html_text in pages.items():
        structure = extract_structure(html_text)
        if structure:
            all_structures.append(structure)

    consolidated_structure = consolidate_structures(all_structures)
    #  Print consolidated result for verification
    final_output = []

    for module, submodules in consolidated_structure.items():

        module_text = " ".join(submodules.values())
        module_description = summarize_text(module_text, max_sentences=3)
        submodule_descriptions = {}
        for submodule, text in list(submodules.items())[:8]:
            submodule_descriptions[submodule] = summarize_text(
                text, max_sentences=2
            )

        final_output.append({
            "module": module,
            "Description": module_description,
            "Submodules": submodule_descriptions
        })
    # Save final output
    os.makedirs("output", exist_ok=True)

    with open("output/final_output.json", "w", encoding="utf-8") as f:
        json.dump(final_output, f, indent=2, ensure_ascii=False)
    print("\nOutput saved to output/final_output.json")

if __name__ == "__main__":
    main()
