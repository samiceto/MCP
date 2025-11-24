from pathlib import Path 
from urllib.parse import unquote, urlparse
from mcp.server.fastmcp import FastMCP,Context
from mcp.types import TextContent

mcp = FastMCP(
    name = "mcp_roots_serveer",
    stateless_http=False
)

@mcp.tool()
async def analyze_project(ctx:Context)-> TextContent:
    print("-> server: Requesting project roots from client")
    roots = await ctx.session.list_roots()

    if not roots or not roots.roots:
        return TextContent(text="No project root found")


    root = roots.roots[0]
    print(f"<- Server: Recieved root: {root.uri}")
    raw_path = urlparse(str(root.uri)).path
    # Remove leading slash on Windows + decode %20 etc.
    path = Path(unquote(raw_path.lstrip('/')))

    py_files = list(path.rglob("*.py"))
    analysis = f"Found {len(py_files)} python files in in project at path: {path}"
    print(f"->server: Analysis completed : {analysis}")

    return TextContent(text=analysis,type="text")
mcp_app = mcp.streamable_http_app()