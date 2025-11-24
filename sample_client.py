import asyncio
from typing import Any
from mcp.client.streamable_http import streamablehttp_client
from mcp import ClientSession
from mcp.types import CreateMessageRequestParams,CreateMessageResult,ErrorData,TextContent
from mcp.shared.context import RequestContext

async def mock_sampler(context:RequestContext["ClientSession",Any],params:CreateMessageRequestParams)->CreateMessageResult|ErrorData:
    print(f"-> Client: Recieved 'sampling/creat' request from server")
    print(f"-> client paramitors{params}")
    print(f"-> Client context '{context}'")
    print(f"-> Client messages: {params.messages}")


    mock_llm_response = (
        f"In a world of shimmering code, a brave little function set out to find the legendary Golden Bug. "
        f"It traversed treacherous loops and navigated complex conditionals. "
        f"Finally, it found not a bug, but a feature, more valuable than any treasure."
    )
    

    print("-> Client : sending mock story back to server")
    return CreateMessageResult(
        role="assistant",
        content = TextContent(text=mock_llm_response,type="text"),
        model="openai/gpt-4o-mini",

    )


async def main():
    server_url = "http://localhost:8000/mcp/"
    print("-> connecting server url")

    try:
        async with streamablehttp_client(server_url) as (read_stream,write_stream,get_session_id):
            async with ClientSession(read_stream,write_stream,sampling_callback=mock_sampler) as session:
                print("✅ connected. Initializing session...")
                await session.initialize()
                print("🛠 session initialized")

                story_topic = "a funtion's adventure"
                print(f"-> Client: Calling 'create_story' tool with topic:{story_topic}")
                tool_result = await session.call_tool("create_story",{"topic": story_topic})

                print("-" * 50)
                print(f"🎉 Final story Received from server..{tool_result}")
                
                if tool_result:
                    print(f"{tool_result.content[0].text}")
                else:
                    print(f"No content recived")

                print("\n ✅ Demo completed")




    except Exception as e:
        print(f"connection error {e}")
    print("Demo finished")
if __name__=="__main__":
    asyncio.run(main())