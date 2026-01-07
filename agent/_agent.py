from typing import Callable, Literal, Sequence

from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain_ollama import ChatOllama
from langgraph.prebuilt import ToolNode
from pydantic import BaseModel


class Message(BaseModel):
    type: Literal["system", "user"]
    content: str


class OllamaAgent:
    _MODEL = "gpt-oss"

    def __init__(
        self, tools: Sequence[Callable], prompt: str, ollama_host: str, sanitize_prompt: str
    ):
        self.llm = ChatOllama(
            model=self._MODEL,
            validate_model_on_init=True,
            base_url=ollama_host,
            temperature=0,
        ).bind_tools(tools)

        agent = create_agent(
            model=self.llm,
            tools=tools,
            system_prompt=prompt,
        )

        self.agent = agent.with_config({"tool_executor": ToolNode(tools)})
        self.messages: Sequence[Message] = []
        self.sanitize_prompt = sanitize_prompt

    def invoke_open(self, prompt: str) -> Message:
        messages = [{"role": message.type, "content": message.content} for message in self.messages]

        messages.append({"role": "user", "content": prompt})

        result = self.agent.invoke({"messages": messages})

        self.messages = [
            Message(
                type="user" if isinstance(message, HumanMessage) else "system",
                content=message.content,
            )
            for message in result["messages"]
        ]

        return self.messages[-1]

    def invoke(self, prompt: str) -> Message:
        sanitized_prompt = self.__sanitize(prompt)
        return self.invoke_open(sanitized_prompt)

    def __sanitize(self, prompt: str) -> str:
        result = self.llm.invoke(
            self.sanitize_prompt.format(prompt),
        )

        return result.content
