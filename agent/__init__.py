import os

from . import _agent
from . import _tools

_PROMPT_PATH = "agent/agent_prompt"

with open(_PROMPT_PATH, "r") as prompt_file:
    agent = _agent.OllamaAgent(
        tools=[_tools.get_week_day_tool],
        prompt=prompt_file.read(),
        ollama_host=os.environ.get("OLLAMA_HOST"),
    )
