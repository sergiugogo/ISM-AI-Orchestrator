import asyncio
from utils.llm_client import query_llm

async def analysis_agent(research_data: dict):
    """
    Analysis Agent:
    Summarizes and extracts insights from collected search results.
    """
    print("🧠 Analysis Agent: reasoning over research data...")
    await asyncio.sleep(0.2)

    sources_text = "\n".join([
        f"{i+1}. {item['title']} — {item['snippet']}"
        for i, item in enumerate(research_data["data"])
    ])

    prompt = f"""
    You are an analytical AI assistant.
    Analyze the following search results and extract the 3 most relevant insights.

    Task: {research_data['task']}
    Sources:
    {sources_text}

    Return a short structured summary in bullet points.
    """

    reasoning = f"Prompt sent to LLM:\n{prompt[:500]}..."
    summary = query_llm(prompt)
    return {"task": research_data["task"], "summary": summary, "reasoning": reasoning}
