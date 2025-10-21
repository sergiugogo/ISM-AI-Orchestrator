import asyncio
from ddgs import DDGS

async def research_agent(task: str):
    """
    Research Agent:
    Performs localized DuckDuckGo search for Romanian websites and provides reasoning logs.
    """
    print("🔍 Research Agent: running localized search...")
    await asyncio.sleep(0.2)

    query = f"{task} site:imobiliare.ro OR site:olx.ro OR site:storia.ro OR site:profit.ro"
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=5, region="ro-ro"):
            results.append({
                "title": r.get("title"),
                "href": r.get("href"),
                "snippet": r.get("body")
            })

    if not results:
        print("⚠️ No results found, applying fallback query...")
        query = f"Romanian market trends for {task}"
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=5, region="ro-ro"):
                results.append({
                    "title": r.get("title"),
                    "href": r.get("href"),
                    "snippet": r.get("body")
                })

    print(f"📚 Research Agent: {len(results)} results found.")
    reasoning = f"Search query used: {query}\nFound {len(results)} results."
    return {"task": task, "data": results, "reasoning": reasoning}
