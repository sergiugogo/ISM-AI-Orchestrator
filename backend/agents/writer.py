import asyncio
from utils.llm_client import stream_llm

async def writer_agent(analysis_result: dict):
    """
    Writer Agent:
    Streams the generation of the final report in real time.
    """
    print("📝 Writer Agent: generating final report...")
    await asyncio.sleep(0.2)

    prompt = f"""
    You are a professional report writer.
    Write a markdown-formatted report based on the following analysis.

    Task: {analysis_result['task']}
    Analysis:
    {analysis_result['summary']}

    Include a title, introduction, and clean structure.
    """

    reasoning = f"Prompt sent to LLM:\n{prompt[:500]}..."
    return stream_llm(prompt), reasoning
