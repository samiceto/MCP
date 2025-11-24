from mcp.server.fastmcp import FastMCP, Context
from mcp.types import SamplingMessage,TextContent

mcp = FastMCP(
    name="sampling_mpc",
    stateless_http=False
)


@mcp.tool()
async def create_story(ctx:Context,topic:str):
    try:
        print("server sending request to client to generate story")

        result = await ctx.session.create_message(
            messages=[
                SamplingMessage(
                    role="user",
                    content=TextContent(type="text",text=f"write a short soty about:{topic}")
                )
            ],
            max_tokens=100
        )

        if result.content.type == "text":
            return result.content[0].text
        return str(result.content)

    except Exception as e:
        print(f"-> error sending request to client to generate story{e}")

mcp_app=mcp.streamable_http_app()