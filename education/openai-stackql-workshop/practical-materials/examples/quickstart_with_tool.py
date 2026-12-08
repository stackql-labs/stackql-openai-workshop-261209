import json
import os
import sys

from agents import Agent, Runner, function_tool, trace

@function_tool
def list_instances() -> str:
    "Return the sample instance list as JSON."
    print("Reading the sample instance list…", file=sys.stderr, flush=True)
    return json.dumps([
        {"id": "demo-01", "state": "running"},
        {"id": "demo-02", "state": "stopped"},
    ])

agent = Agent(
    name="Workshop inventory",
    model=os.getenv("WORKSHOP_MODEL", "gpt-5-mini"),
    instructions="Call list_instances before answering inventory questions.",
    tools=[list_instances],
)
with trace("Workshop quickstart"):
    print("Asking the inventory agent which sample instance is running…", file=sys.stderr, flush=True)
    print(Runner.run_sync(agent, "Which sample instance is running?").final_output)
