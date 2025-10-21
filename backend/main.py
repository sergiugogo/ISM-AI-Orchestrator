from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from agents.controller import run_workflow
import asyncio

app = FastAPI(title="AI Workflow Orchestrator – ISM")

@app.get("/")
def home():
    return {"message": "✅ Backend running"}

@app.post("/run_workflow")
async def orchestrate_workflow(task: str):
    """
    Streams the generated AI report to the frontend.
    """
    async def generate():
        final_report = await run_workflow(task)
        for line in final_report.split("\n"):
            yield line + "\n"
            await asyncio.sleep(0.05)  # controls smooth streaming
    return StreamingResponse(generate(), media_type="text/plain; charset=utf-8")
