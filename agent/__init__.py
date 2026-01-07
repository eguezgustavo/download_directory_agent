import os

from . import _agent, _tools

_PROMPT_PATH = "agent/agent_prompt"
_SANITIZE_PATH = "agent/sanitize_prompt"

with open(_PROMPT_PATH, "r") as prompt_file:
    with open(_SANITIZE_PATH, "r") as sanitize_file:
        agent = _agent.OllamaAgent(
            tools=[_tools.get_week_day_tool],
            prompt=prompt_file.read(),
            ollama_host=os.environ.get("OLLAMA_HOST"),
            sanitize_prompt=sanitize_file.read(),
        )
