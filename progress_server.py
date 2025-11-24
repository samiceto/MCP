# import asyncio 
# import logging
# from mcp.server.fastmcp import FastMCP
# from mcp.server.fastmcp.server import Context

# logging.basicConfig(level=logging.INFO)
# loggger = logging.getLogger(__name__)

# mcp = FastMCP(
#     name = "logging_proggress",
#     stateless_http=False
# )

# @mcp.tool()
# async def download_file(filename:str,size_mb:int,ctx:Context)->str:


#     await ctx.info(f"Starting downloading of {filename} ({size_mb})")
#     total_chunks = size_mb * 10

#     for chunk in range(size_mb +1):
#         proggress = chunk
#         percentage = (chunk / total_chunks) * 100

#         await ctx.report_progress(
#             progress=proggress,
#             total = total_chunks,
#             message=f"Downloading {filename}.... {percentage:.1f}%"
#         )
#         await asyncio.sleep(0.1)
#     await ctx.info(f"Download completed: {filename}")
#     return f"Successfully downloaded file {filename} ({size_mb})MB"

# async def process_data(record:int,ctx:Context)->str:
#         await ctx.info(f"Starting to proccess data {record} records")
#         for i in range(record +1):
#             if i ==0:
#                 message="Initializing data process..."
#             elif i < record // 4:
#                 message="Loding and validating records"
#             elif i < record //2:
#                 message = "Applying transformations..."
#             elif i < record * 3 // 4:
#                 message = "Running calculations..."
#             else:
#                 message = "Finalaizing results..."

#             await ctx.report_progress(
#                 progress=i,
#                 total = record,
#                 message = message
#             )
#             await asyncio.sleep(0.5)
#         await ctx.info(f"Poccessing completed : {record} records")
#         return f"Successfully processed {record} records"
# mcp_app = mcp.streamable_http_app()










# import asyncio
# import logging
# from mcp.server.fastmcp import FastMCP
# from mcp.server.fastmcp.server import Context

# # Setup logging for our console
# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)

# # Create MCP server - FastMCP automatically supports progress via Context
# mcp = FastMCP("Simple Progress Server", stateless_http=False)

# @mcp.tool()
# async def download_file(filename: str, size_mb: int, ctx: Context) -> str:
#     """
#     Simulate downloading a file with progress tracking.
    
#     Args:
#         filename: Name of the file to download
#         size_mb: Size of the file in MB (determines duration)
#         ctx: MCP context for progress reporting
#     """
#     await ctx.info(f"Starting download of {filename} ({size_mb}MB)")
    
#     # Simulate download with progress updates
#     total_chunks = size_mb * 10  # 10 chunks per MB
    
#     for chunk in range(total_chunks + 1):
#         # Calculate progress
#         progress = chunk
#         percentage = (chunk / total_chunks) * 100
        
#         # Report progress
#         await ctx.report_progress(
#             progress=progress,
#             total=total_chunks,
#             message=f"Downloading {filename}... {percentage:.1f}%"
#         )
        
#         # Simulate work (faster for demo)
#         await asyncio.sleep(0.1)
    
#     await ctx.info(f"Download completed: {filename}")
#     return f"Successfully downloaded {filename} ({size_mb}MB)"

# @mcp.tool()
# async def process_data(records: int, ctx: Context) -> str:
#     """
#     Simulate processing data records with progress tracking.
    
#     Args:
#         records: Number of records to process
#         ctx: MCP context for progress reporting
#     """
#     await ctx.info(f"Starting to process {records} records")
    
#     for i in range(records + 1):
#         # Report progress with descriptive messages
#         if i == 0:
#             message = "Initializing data processor..."
#         elif i < records // 4:
#             message = "Loading and validating records..."
#         elif i < records // 2:
#             message = "Applying transformations..."
#         elif i < records * 3 // 4:
#             message = "Running calculations..."
#         else:
#             message = "Finalizing results..."
            
#         await ctx.report_progress(
#             progress=i,
#             total=records,
#             message=message
#         )
        
#         # Simulate processing time
#         await asyncio.sleep(0.05)
    
#     await ctx.info(f"Processing completed: {records} records")
#     return f"Successfully processed {records} records"

# # Create the streamable HTTP app
# mcp_app = mcp.streamable_http_app()



import asyncio
import logging
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.server import Context

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

mcp = FastMCP("Simple Progress Server", stateless_http=False)


@mcp.tool()
async def download_file(filename: str, size_mb: int, ctx: Context) -> str:
    await ctx.info(f"Starting download of {filename} ({size_mb}MB)")

    total_chunks = size_mb * 10

    for chunk in range(total_chunks):  # ← Removed +1
        progress = chunk + 1  # Now 1 to total_chunks (feels more natural)

        await ctx.progress(  # ← Correct modern method
            progress=progress,
            total=total_chunks,
            message=f"Downloading {filename}... {(progress / total_chunks * 100):.1f}%"
        )

        await asyncio.sleep(0.1)

    await ctx.info(f"Download completed: {filename}")
    return f"Successfully downloaded {filename} ({size_mb}MB)"


@mcp.tool()
async def process_data(records: int, ctx: Context) -> str:
    await ctx.info(f"Starting to process {records} records")

    for i in range(records):  # ← Removed +1
        progress = i + 1

        if progress <= records // 4:
            message = "Loading and validating records..."
        elif progress <= records // 2:
            message = "Applying transformations..."
        elif progress <= records * 3 // 4:
            message = "Running calculations..."
        else:
            message = "Finalizing results..."

        await ctx.progress(
            progress=progress,
            total=records,
            message=message
        )

        await asyncio.sleep(0.05)

    await ctx.info(f"Processing completed: {records} records")
    return f"Successfully processed {records} records"


mcp_app = mcp.streamable_http_app()