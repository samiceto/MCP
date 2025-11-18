import mimetypes
from mcp.server.fastmcp import FastMCP
from mcp.types import TextContent

mcp = FastMCP(
    name = "my_mcp",
    stateless_http = True
)
# doc = {
#     "1": "This is the first document",
#     "2": "This is the second document",
#     "3": "This is the third document",
# }
# @mcp.tool()
# def read_doc(doc_id:str)->str:
#     return doc.get(doc_id, "Document not found")
# @mcp.tool()
# def edit_doc(doc_id:str, content:str)->str:
#     doc[doc_id] = content
#     return doc[doc_id]
# @mcp.tool()
# def delete_doc(doc_id:str)->str:
#     doc.pop(doc_id, None)
#     return "Document deleted successfully"
# @mcp.tool()
# def list_docs()->list[str]:
#     return list(doc.keys())
# @mcp.tool()
# def create_doc(content:str)->str:
#     doc_id = str(len(doc) + 1)
#     doc[doc_id] = content
#     return f"Document created successfully with ID: {doc_id}"











docs = {
    "intro": "This is a simple example of a stateless MCP server.",
    "readme": "This server supports basic MCP operations.",
    "guide": "Refer to the documentation for more details.",
}


@mcp.resource("docs://documents",
                mime_type="applicaton/json")
def list_docs():
    "List all docs"
    return list(docs.keys())


@mcp.resource("docs://documents/{document}",
                mime_type="application/json")
def read_docs(document):
    if document in docs:
        return docs[document]

    else:
        raise mcp.ResourceNotFound("document not availabe")

@mcp.prompt()
def greeting(name:str):
    return f"hello{name}"


my_app=mcp.streamable_http_app()