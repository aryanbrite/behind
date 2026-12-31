import os
import httpx
from dotenv import load_dotenv
from mcp.server import MCPServer
from datetime import date, timedelta

mcp = MCPServer("hackatime")
load_dotenv()
mcp.run()
