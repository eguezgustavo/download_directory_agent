from typing import Sequence, Callable, Literal

from langchain_ollama import ChatOllama
from langgraph.prebuilt import ToolNode
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from pydantic import BaseModel


class Message(BaseModel):
    type: Literal["system", "user"]
    content: str


class OllamaAgent:
    _MODEL = "gpt-oss"

    def __init__(self, tools: Sequence[Callable], prompt: str, ollama_host: str):
        llm = ChatOllama(
            model=self._MODEL,
            validate_model_on_init=True,
            base_url=ollama_host,
            temperature=0,
        ).bind_tools(tools)    

        agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt=prompt,
        )

        self.agent = agent.with_config(
            {"tool_executor": ToolNode(tools)}
        )
        self.messages: Sequence[Message] = []

    def invoke_open(self, prompt: str) -> Message:
        result = self.agent.invoke({
            "messages": [
                {"role": message.type, "content": message.content}
                for message in self.messages
            ]
        })

        self.messages = [
            Message(
                type="user" if isinstance(message, HumanMessage) else "system",
                content=message.content,
            ) for message in result["messages"]
        ]

        return self.messages[-1]
