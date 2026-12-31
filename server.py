from mcp.server import MCPServer

mcp = MCPServer("hackatime")

@mcp.tool()

def ping():
    return "pong"
    '''this returns pong when you call this'''


mcp.run()