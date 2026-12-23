import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent


async def main() -> None:
    load_dotenv()

    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError(
            "GROQ_API_KEY is missing. Add it to a .env file in this folder."
        )

    math_server_path = Path(__file__).with_name("math_server.py")

    client = MultiServerMCPClient(
        {
            "Math": {
                "command": sys.executable,
                "args": [str(math_server_path)],
                "transport": "stdio",
            },
            "Weather": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "streamable_http",
            },
        }
    )

    # get_tools() is asynchronous.
    tools = await client.get_tools()

    print("Available MCP tools:")
    for tool in tools:
        print(f"- {tool.name}")

    model = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0,
    )

    agent = create_react_agent(model, tools)

    queries = [
        "What is (3 + 5) * 4? Use the math tools.",
        "What's the weather in Pune? Use the weather tool.",
    ]

    for query in queries:
        print(f"\nUSER: {query}")
        result = await agent.ainvoke(
            {"messages": [{"role": "user", "content": query}]}
        )
        result["messages"][-1].pretty_print()


if __name__ == "__main__":
    asyncio.run(main())
