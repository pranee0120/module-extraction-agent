# Module Extraction Agent

## Overview

The Module Extraction Agent is a documentation analysis system that automatically crawls B2B documentation websites and extracts a structured hierarchy of **modules and submodules** along with concise descriptions and confidence scores.

The system is designed to work with real-world documentation portals, handling deep nesting, sparse content, partial failures, and performance constraints. It provides both a **Streamlit-based web interface** and a **CLI workflow**, and is optimized using asynchronous crawling.

---

## Architecture

User Input (URLs)
↓
Async Web Crawler
↓
HTML Structure Extraction
↓
Module Consolidation
↓
Summarization + Confidence Scoring
↓
Streamlit UI / JSON Output


### Components

- **Async Crawler**
  - Concurrent page fetching using `aiohttp`
  - Handles timeouts, redirects, and partial failures
  - Filters irrelevant or external links

- **Structure Extractor**
  - Parses HTML headings (`h1`, `h2`, `h3`)
  - Supports deep nesting and sparse documentation

- **Consolidator**
  - Merges modules across multiple pages
  - Normalizes submodule names

- **Summarizer**
  - Extractive summarization (no hallucination)
  - Uses only extracted documentation content

- **Confidence Scoring**
  - Heuristic score based on content completeness
  - Added at both module and submodule level

- **Streamlit UI**
  - Interactive execution
  - JSON preview and download
  - Built-in caching for performance

---

## Setup Instructions

### Local Setup

```bash
pip install -r requirements.txt
streamlit run app.py

CLI Usage
python main.py --urls https://www.chargebee.com/docs/2.0/


Output is saved to:
output/final_output.json

Conclusion

The Module Extraction Agent provides a robust, performant, and extensible solution for analyzing real-world B2B documentation. The system balances correctness, usability, and performance while handling common edge cases found in enterprise documentation portals.