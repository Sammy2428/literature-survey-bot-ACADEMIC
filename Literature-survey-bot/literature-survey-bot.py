import os
import json
import urllib.parse
import urllib.request
from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import tool

# Optional: load .env if python-dotenv is installed
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Verify API key is available
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or "YOUR_KEY" in api_key or "Get-Content" in api_key:
    raise EnvironmentError(
        'GEMINI_API_KEY is not set properly. Run in PowerShell:\n'
        '  $env:GEMINI_API_KEY="YOUR_KEY"'
    )

# Initialize Gemini LLM (updated model)
llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=api_key,
    temperature=0.3
)


@tool("crossref_paper_search")
def crossref_paper_search(query: str, rows: int = 12) -> str:
    """Search academic papers using the Crossref REST API and return JSON results."""
    params = urllib.parse.urlencode({
        "query": query,
        "rows": min(max(int(rows), 1), 20),
    })
    url = f"https://api.crossref.org/works?{params}"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "LiteratureSurveyBot/1.0 (mailto:student@example.com)"}
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        items = data.get("message", {}).get("items", [])
        results = []
        for item in items:
            title_list = item.get("title") or ["Untitled"]
            title = title_list[0] if isinstance(title_list, list) else str(title_list)

            year = (
                item.get("published-print", {}).get("date-parts", [[None]])[0][0]
                or item.get("published-online", {}).get("date-parts", [[None]])[0][0]
                or item.get("created", {}).get("date-parts", [[None]])[0][0]
            )
            authors = []
            for a in item.get("author", [])[:3]:
                name = f"{a.get('given', '')} {a.get('family', '')}".strip()
                if name:
                    authors.append(name)

            results.append({
                "title": title,
                "year": year,
                "authors": ", ".join(authors) if authors else "Unknown",
                "doi": item.get("DOI", "N/A"),
            })
        return json.dumps(results, indent=2)
    except Exception as e:
        return json.dumps({"error": f"Crossref API request failed: {e}"})


def main():
    print("=== Generative AI (ELA-5m) Literature Survey Bot (CrewAI MAS) ===")
    research_title = input("Enter Research Title: ").strip()
    if not research_title:
        print("Error: Research title cannot be empty.")
        return

    # Agent 1: Keyword Extractor
    keyword_agent = Agent(
        role="Research Keyword Extractor",
        goal="Extract focused academic keywords and a concise search query for Crossref.",
        backstory="An experienced academic librarian skilled at turning project titles into high-precision database queries.",
        llm=llm,
        verbose=True,
        allow_delegation=False
    )

    # Agent 2: Paper Retriever & Filter
    retriever_agent = Agent(
        role="Academic Paper Retriever and Relevance Filter",
        goal="Search Crossref, remove irrelevant papers, and select the 6 most relevant academic references.",
        backstory="A research analyst who verifies paper titles, publication years, and DOIs strictly from API outputs without inventing citations.",
        tools=[crossref_paper_search],
        llm=llm,
        verbose=True,
        allow_delegation=False
    )

    # Agent 3: Survey Writer
    writer_agent = Agent(
        role="Literature Survey Writer",
        goal="Write a structured, publication-ready Markdown literature survey from the selected papers.",
        backstory="A technical writer who synthesizes academic references into clear comparison tables, thematic summaries, and research gaps.",
        llm=llm,
        verbose=True,
        allow_delegation=False
    )

    # Task 1: Extract Keywords
    task_keywords = Task(
        description=(
            f"Research Title: '{research_title}'\n\n"
            "Extract 5 to 7 relevant academic keywords and 1 concise search query string "
            "(4 to 6 words) suitable for Crossref."
        ),
        expected_output="A bulleted list of 5-7 academic keywords and 1 concise Crossref search query string.",
        agent=keyword_agent
    )

    # Task 2: Retrieve & Filter Papers
    task_retrieve = Task(
        description=(
            f"Using the keywords and search query for '{research_title}', call `crossref_paper_search` "
            "(you may call it 1-2 times with refined queries). From the returned JSON, filter out irrelevant "
            "entries and select the 6 most relevant papers. Preserve the exact Title, Publication Year, Authors, and DOI."
        ),
        expected_output="A structured list of the 6 most relevant papers with exact Title, Publication Year, Authors, and DOI from Crossref.",
        agent=retriever_agent,
        context=[task_keywords]
    )

    # Task 3: Write Survey Report
    task_write = Task(
        description=(
            f"Write a complete Markdown literature survey for '{research_title}' using ONLY the 6 papers "
            "returned in the previous task. Include:\n"
            "1. Title & Overview\n"
            "2. Summary Table (No., Title, Authors, Year, DOI)\n"
            "3. Key Themes & Findings\n"
            "4. Research Gaps & Future Scope\n"
            "5. References (exact Title, Year, DOI)"
        ),
        expected_output="A complete, clean Markdown literature survey report ready to save to literature_survey.md.",
        agent=writer_agent,
        context=[task_retrieve]
    )

    crew = Crew(
        agents=[keyword_agent, retriever_agent, writer_agent],
        tasks=[task_keywords, task_retrieve, task_write],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    output_file = "literature_survey.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(str(result))

    print(f"\n=== Done! Saved literature survey to {output_file} ===")


if __name__ == "__main__":
    main()
