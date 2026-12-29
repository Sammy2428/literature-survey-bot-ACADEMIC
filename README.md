# Literature Survey Bot (CrewAI Multi-Agent System)

An automated Multi-Agent System (MAS) built with **CrewAI**, **Google Gemini (`gemini-3.5-flash-lite`)**, and the **Crossref REST API** for the **Generative AI (ELA-5m)** course project. Given any research title, the system extracts academic keywords, retrieves and filters real peer-reviewed papers, and generates a structured Markdown literature survey with exact titles, authors, publication years, and DOIs.

## Multi-Agent Architecture

The workflow runs three sequential agents:

1. **Research Keyword Extractor** — Analyzes the research title to generate 5–7 focused academic keywords and a concise search query string for Crossref.
2. **Academic Paper Retriever & Relevance Filter** — Queries the live Crossref REST API (`crossref_paper_search` tool), filters out irrelevant entries, and selects the 6 most relevant papers while preserving exact titles, authors, publication years, and DOIs.
3. **Literature Survey Writer** — Synthesizes the selected references into a clean, publication-ready `literature_survey.md` report featuring a summary table, key themes, research gaps, and references.

## Tech Stack

- **Framework:** CrewAI (Sequential Multi-Agent Process)
- **LLM:** Google Gemini (`gemini/gemini-3.5-flash-lite`)
- **External API:** Crossref REST API (`api.crossref.org/works`)
- **Language:** Python 3.11+

## Files in This Repository

- `literature-survey-bot.py` — Complete single-file CrewAI multi-agent script.
- `literature_survey.md` — Sample generated literature survey output for *CropMate AI: Multi-Agent Agricultural Advisory System Using Large Language Models*.

## How to Run Locally

1. **Install dependencies:**
   ```bash
   pip install "crewai[google-genai]" python-dotenv
