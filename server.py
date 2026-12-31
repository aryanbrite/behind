from mcp.server import MCPServer

mcp = MCPServer("hackatime")
from datetime import date,timedelta

todaydate = date.today()
onedate = todaydate + timedelta(days=1)

@mcp.tool()

def ping():
    '''this retrurns pong'''
    return "pong"

@mcp.tool()

def eco(text):
    '''give text get text'''
    return text

@mcp.tool()

def today():
    '''returns today's total tracked time'''
    

# I just figured out that the end date is exclusive so the today tool should have Tomorrow's date as end date



mcp.run()