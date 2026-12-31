from mcp.server import MCPServer
from httpx import get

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
    r = get("https://hackatime.hackclub.com/api/v1/users/17924/stats", params={"start_date": todaydate, "end_date": onedate})
    data=r.json()
    t=data["data"]["total_seconds"]
    return str(t)

@mcp.tool()

def totaltimefromdate(fromdate):
    '''tells total time from a perticular date. here the from date is inclusive'''
    r = get("https://hackatime.hackclub.com/api/v1/users/17924/stats", params={"start_date": fromdate, "end_date": onedate})
    data=r.json()
    t=data["data"]["total_seconds"]
    return str(t)
@mcp.tool()
def aretheybanned():
    '''tells if that user is banned'''
    r = get("https://hackatime.hackclub.com/api/v1/users/17924/stats")
    data=r.json()
    t=data["trust_factor"]["trust_level"]
    a=""
    if t == "blue":
        a="not banned"
    else:
        a="banned"
    return str(a)



# I just figured out that the end date is exclusive so the today tool should have Tomorrow's date as end date



mcp.run()