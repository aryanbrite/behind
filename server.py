from mcp.server import MCPServer
from httpx import get
import httpx

mcp = MCPServer("hackatime")
from datetime import date,timedelta





@mcp.tool()

def today(slackid):
    todaydate = date.today()
    onedate = todaydate + timedelta(days=1)
    '''tells Today's total time'''
    try:
        r = get(f"https://hackatime.hackclub.com/api/v1/users/{slackid}/stats", params={"start_date": todaydate, "end_date": onedate})
    except httpx.TimeoutException:
        return "hackatime slow, try again"
    if r.status_code==404:
            return "wrong slack id"
    elif r.status_code != 200:
            return f"hackatime error. code:{r.status_code}"
    else:
        data=r.json()
        t=data["data"]["total_seconds"]
        minutes=t/60
        if minutes >= 60:
             hourwithdecimal = minutes/60
             hourr=int(hourwithdecimal)
             hourminute = hourwithdecimal - hourr
             mins = int(hourminute*60)
             hour = f"{hourr} Hour {mins} Minutes"
             return hour
        else:
            return str(int(minutes))

@mcp.tool()

def totaltimefromdate(fromdate,slackid):
    todaydate = date.today()
    onedate = todaydate + timedelta(days=1)
    '''tells total time from a perticular date. here the from date is inclusive'''
    try:
        r = get(f"https://hackatime.hackclub.com/api/v1/users/{slackid}/stats", params={"start_date": fromdate, "end_date": onedate})
    except httpx.TimeoutException:
        return "hackatime slow, try again"
    if r.status_code==404:
            return "wrong slack id"
    elif r.status_code != 200:
            return f"hackatime error. code:{r.status_code}"
    else:
        data=r.json()
        t=data["data"]["total_seconds"]
        minutes=t/60
        if minutes >= 60:
             hourwithdecimal = minutes/60
             hourr=int(hourwithdecimal)
             hourminute = hourwithdecimal - hourr
             mins = int(hourminute*60)
             hour = f"{hourr} Hour {mins} Minutes"
             return hour
        else:
            return str(int(minutes))
@mcp.tool()
def aretheybanned(slackid):
    '''tells if that user is banned'''
    try:
        r = get(f"https://hackatime.hackclub.com/api/v1/users/{slackid}/stats")
    except httpx.TimeoutException:
        return "hackatime slow, try again"
    if r.status_code==404:
        return "wrong slack id"
    elif r.status_code != 200:
        return f"hackatime error. code:{r.status_code}"
    else:
        data=r.json()
        t=data["trust_factor"]["trust_level"]
        a=""
        if t == "blue":
            a="not banned"
        elif t == "green":
            a="not banned"
        else:
            a="banned"
        return str(a)

@mcp.tool()
def languagealltime(slackid):
    '''tells your total language stats'''
    try:
        r = get(f"https://hackatime.hackclub.com/api/v1/users/{slackid}/stats")
    except httpx.TimeoutException:
        return "hackatime slow, try again"
    if r.status_code==404:
        return "wrong slack id"
    elif r.status_code != 200:
        return f"hackatime error. code:{r.status_code}"
    else:
        data=r.json()
        t=data["data"]["languages"]
        return t

@mcp.tool()
def streak(slackid):
    '''tells the streak of user'''
    try:
        r = get(f"https://hackatime.hackclub.com/api/v1/users/{slackid}/stats")
    except httpx.TimeoutException:
        return "hackatime slow, try again"
    if r.status_code==404:
        return "wrong slack id"
    elif r.status_code != 200:
        return f"hackatime error. code:{r.status_code}"
    else:
        data=r.json()
        t=data["data"]["streak"]
        return t

@mcp.tool()
def languagecustom(slackid, fromdate, onedate):
    '''tells your total language stats on custom data. the end date is exclusive and start date is inclusive'''
    try:
        r = get(f"https://hackatime.hackclub.com/api/v1/users/{slackid}/stats", params={"start_date": fromdate, "end_date": onedate})
    except httpx.TimeoutException:
        return "hackatime slow, try again"
    if r.status_code==404:
            return "wrong slack id"
    elif r.status_code != 200:
            return f"hackatime error. code:{r.status_code}"
    else:
        data=r.json()
        t=data["data"]["languages"]
        return t

@mcp.tool()
def everything(slackid):
    '''tell all the public info of the user's hackatime'''
    try:
        r = get(f"https://hackatime.hackclub.com/api/v1/users/{slackid}/stats")
    except httpx.TimeoutException:
        return "hackatime slow, try again"
    if r.status_code==404:
        return "wrong slack id"
    elif r.status_code != 200:
        return f"hackatime error. code:{r.status_code}"
    else:
        data=r.json()
        t=data["data"]
        return t

@mcp.tool()
def everythingcustom(slackid, fromdate, onedate):
    '''tell all the public info of the user's hackatime'''
    try:
        r = get(f"https://hackatime.hackclub.com/api/v1/users/{slackid}/stats", params={"start_date": fromdate, "end_date": onedate})
    except httpx.TimeoutException:
        return "hackatime slow, try again"
    if r.status_code==404:
            return "wrong slack id"
    elif r.status_code != 200:
            return f"hackatime error. code:{r.status_code}"
    else:
        data=r.json()
        t=data["data"]
        return t



# I just figured out that the end date is exclusive so the today tool should have Tomorrow's date as end date



mcp.run(transport="streamable-http")