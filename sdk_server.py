from mcp.server.fastmcp import FastMCP


mcp= FastMCP(
    name = "sdk_server",
    stateless_http=True
)

@mcp.tool()
async def greeting(name:str):
    return f"welcome to the first ever server of sdk with mcp:M/Mr:{name}"


@mcp.tool()
async def greeting_params(name:str):
    return f" hi {name} i'm greeting you with your params"


@mcp.prompt()
async def doctor(name:str):
    return f"you are doctor to help:{name}"


@mcp.prompt()
async def machanic(name:str):
    return f"you are car machanic to help: {name}"

mcp_app=mcp.streamable_http_app()