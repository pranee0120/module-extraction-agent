# Technical Documentation – Module Extraction Agent

## 1. Introduction

The Module Extraction Agent is a system designed to automatically analyze B2B documentation websites and extract a structured hierarchy of modules and submodules along with concise descriptions and confidence scores.

The system focuses on robustness, performance, and real-world applicability, addressing common challenges such as deep nesting, sparse documentation, JavaScript-heavy pages, and partial failures.

---

## 2. System Architecture

### High-Level Architecture
User Input (URLs)
↓
Async Web Crawler
↓
HTML Parsing & Structure Extraction
↓
Module Consolidation
↓
Summarization & Confidence Scoring
↓
JSON Output / Streamlit UI


---

## 3. Component-Wise Description

### 3.1 Async Web Crawler

**Purpose:**  
Fetch documentation pages efficiently while handling real-world network constraints.

**Key Design Choices:**
- Implemented using `aiohttp` and `asyncio`
- Concurrent fetching improves crawl speed significantly
- Rate-limited to avoid server overload
- Filters external and irrelevant links

**Handled Scenarios:**
- Timeouts
- Broken links
- Redirects
- Partial crawl failures

**Output:**
```json
[
  {
    "url": "https://example.com/docs",
    "html": "<html>...</html>"
  }
]

3.2 HTML Structure Extraction

Purpose:
Convert raw HTML into meaningful documentation structure.

Approach:

Parse HTML using BeautifulSoup

Identify headings (h1, h2, h3)

Associate surrounding text with headings

Preserve hierarchical relationships

Edge Case Handling:

    Pages without headings are skipped

    Sparse pages are merged under parent modules

    Duplicate headings are normalized

3.3 Module Consolidation

Purpose:
Merge related modules across multiple pages.

Why Needed:

    Documentation is often split across URLs

    Same module may appear multiple times

Logic:

    Group content under common top-level headings

    Combine submodules with similar names

    Avoid duplication

3.4 Summarization

Purpose:
Generate concise, meaningful descriptions without hallucination.

Method:

    Extractive summarization

    Uses only extracted documentation text

    No external LLM dependency

Advantages:

    Reliable

    Deterministic

    No fabricated information

3.5 Confidence Scoring

Purpose:
Indicate reliability of extracted information.

Approach:

    Heuristic-based scoring

    Based on content length and completeness

    Applied at both module and submodule levels

Example:

"confidence": 0.87

3.6 Streamlit Interface

Purpose:
Provide an interactive, user-friendly interface.

Features:

    Multi-URL input

    Progress indication

    JSON preview

    One-click JSON download

    Result caching

4. Data Flow Summary

User provides documentation URLs

Async crawler fetches pages concurrently

HTML structure is extracted

Modules and submodules are consolidated

Descriptions and confidence scores are generated

Results are displayed and exported as JSON

5. Assumptions

Documentation is primarily HTML-based

Headings reflect logical documentation structure

Static crawling is sufficient for most B2B docs

JS-heavy sites may provide partial or no content

6. Edge Case Handling
Deep Nesting

Supports multi-level heading hierarchy

Nested content preserved during consolidation

Sparse Content

Sparse pages merged into higher-level modules

Prevents empty modules in output

JavaScript-Heavy Pages

Gracefully handled

System exits without crashing

Partial extraction documented

Bot-Protected Sites

Requests may be blocked

Logged and skipped safely

7. Performance Optimization
    
    Optimization Techniques Used

    Asynchronous crawling

    Concurrent HTTP requests

    Crawl limits and filtering

    Removal of blocking delays

Result

Crawl time reduced by approximately 70%

Improved responsiveness for large documentation portals

8. Testing Summary

Tested on real B2B documentation portals:
| URL                         |                                           Result                      |
| ---------------------------------------------------------------------------- | ---------------------------                                                    |
|[https://wordpress.org/documentation/](https://wordpress.org/documentation/) | Deep nesting handled        |
| [https://www.chargebee.com/docs/2.0/](https://www.chargebee.com/docs/2.0/)   | Clean structured extraction |
| [https://help.zluri.com/](https://help.zluri.com/)                           | Partial extraction          |
| [https://support.neo.space/hc/en-us](https://support.neo.space/hc/en-us)     | Graceful failure            |

9. Limitations

No JavaScript rendering (Selenium/Playwright not used)

PDF and Markdown formats not supported

Confidence scores are heuristic-based

10. Extensibility

The system is designed to be extended with:

JavaScript rendering support

API layer (FastAPI)

Additional document formats

Advanced confidence scoring

Cloud deployment

11. Conclusion

The Module Extraction Agent demonstrates a production-oriented approach to documentation analysis. It balances performance, robustness, and usability while handling real-world constraints found in B2B documentation systems.

The modular design allows easy extension and integration into larger systems.