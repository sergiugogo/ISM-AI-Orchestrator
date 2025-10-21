from .research import research_agent
from .analysis import analysis_agent
from .writer import writer_agent

async def run_workflow(task: str):
    """
    Orchestrates the 3 agents sequentially:
    1. Research Agent → web search
    2. Analysis Agent → insights extraction
    3. Writer Agent → final report generation (streamed)
    """
    print(f"🧭 Starting workflow for task: {task}")

    # --- Research Phase ---
    research_data = await research_agent(task)

    # --- Analysis Phase ---
    analysis_result = await analysis_agent(research_data)

    # --- Writer Phase (streamed output) ---
    writer_stream, _ = await writer_agent(analysis_result)

    # Collect the final report fully
    final_report = ""
    for chunk in writer_stream:
        final_report += chunk

    print("✅ Workflow complete.")
    return final_report
