import os
import sys

from agents import Agent, Runner

agent = Agent(name="Workshop assistant", model=os.getenv("WORKSHOP_MODEL", "gpt-5-mini"))
print("Asking the workshop assistant for a response…", file=sys.stderr, flush=True)
result = Runner.run_sync(agent, "Say ready in one short sentence.")
print(result.final_output)
