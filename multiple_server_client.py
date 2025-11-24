import asyncio 
import os
from dotenv import load_dotenv,find_dotenv
from contextlib import AsyncExitStack
from agents.mcp import MCPServerStreamableHttpParams,MCPServerStreamableHttp
from agents import Agent,AsyncOpenAI,OpenAIChatCompletionsModel,Runner

from mcp.client.streamable_http import streamablehttp_client
from mcp import ClientSession

MCP_SERVERS=[
    "http://localhost:8000/mcp",
    "http://localhost:8001/mcp"
]

_=load_dotenv(find_dotenv())
key = os.getenv("GEMINI_API_KEY")
client = AsyncOpenAI(
    api_key=key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)


async def main():
    mcp_servers=[]
    async with AsyncExitStack() as stack:

        for url in MCP_SERVERS:
            params = MCPServerStreamableHttpParams(url=url)
            client_session = await stack.enter_async_context(
                MCPServerStreamableHttp(params=params,name=f"mcp:{url}")
            )
            mcp_servers.append(client_session)

           
            
            
            tool=await client_session.list_tools()
            print("="* 50)
            print("tool_list",tool)

        assistant = Agent(
            name="simple_agent",
            model=OpenAIChatCompletionsModel(model="gemini-2.0-flash",openai_client=client),
            mcp_servers=mcp_servers
        )

        result = await Runner.run(assistant,"can you greet me my name is sami")
        print(result.final_output)

if __name__=="__main__":
    asyncio.run(main())