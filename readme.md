<p align="center"> <img src="assets/logo.png" width="128" height="128" alt="Aryan Brite website logo">
</p>

<h1 align="center">Hackatime MCP server</h1>

<p align="center">let your AI and your friend's agents know about your coding time. Working on a YSWS with a friend ? use this !
</p>

---


<p align="center">

  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge&amp;labelColor=222222" alt="License">
  <img src="https://img.shields.io/badge/Open-Source-blue?style=for-the-badge&amp;labelColor=222222" alt="Open Source">
  <img src="https://img.shields.io/badge/Built%20With-Python-3776AB?style=for-the-badge&amp;labelColor=222222" alt="Built With Python">
  <img src="https://img.shields.io/badge/MCP-Server-8A2BE2?style=for-the-badge&amp;labelColor=222222" alt="MCP Server">
  <img src="https://img.shields.io/badge/Based%20on-Hackatime-ec3750?style=for-the-badge&amp;labelColor=222222" alt="Used Hackatime">
  <img src="https://img.shields.io/badge/Made%20with-❤-red?style=for-the-badge&amp;labelColor=222222" alt="Made with Love">
</p>

> [!IMPORTANT]
> **AI Usage:** I used [Jane Street socratic tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) skill to understand how MCP works and how the endpoints of Hackatime actually works
>
> ### Things I learned
> - I learned how to start a MCP server.
> - How a client MCP server gets to know about all the tools that a MCP server has
> - I learned how to use MCP inspector tools while developing a MCP server.
> - I as we are moving to agentic side of AI now. I future we might not need MCP server of a lot of things as these agents can use web really easily.
> - I used [MCP Inspector](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector) to build this MCP

## Use It
It's live at https://hackatime.aryan.my/mcp
You can fetch all of the public Hackatime data from this.

All you need is their Slack ID. Dates are in `YYYY-MM-DD` format.

| Tool | What you pass | What you get back |
| --- | --- | --- |
| `today` | slackid | Total amount of time tracked today  |
| `totaltimefromdate` | fromdate, slackid | Everything from that date up to today, start date included |
| `aretheybanned` | slackid | It tells if the user is `banned` or `not banned`|
| `languagealltime` | slackid | Gives the language breakdown of all the time ever logged |
| `streak` | slackid | Returns the current streak |
| `languagecustom` | slackid, fromdate, onedate | Language breakdown between two dates, start date is included and end is excluded |
| `everything` | slackid | The whole public stats object |
| `everythingcustom` | slackid, fromdate, onedate | The whole stats object for a date range |

## Future
In the future, I might be willing to make more MCP servers to make my daily workflows easier using agents :D


## Need Help ?
- read ["How the Model Context Protocol works by Thomas Gauvin"](https://thomasgauvin.com/writing/learning-how-mcp-works-by-reading-logs-and-building-mcp-interceptor/)
- dont know how to connect a MCP server ? [read docs by mcp.tc](https://mcp.tc/docs/connect)

## Screenshot

<img src="assets/ss.png" alt="Hackatime MCP server demo" width="420">



## Tech Stack
- Python
- MCPServer
- Hosted on Hack Club nest

## Running Locally

1) Clone the repository:

```sh
 git clone https://github.com/aryanbrite/behind.git 
```

2) Cd inside

```sh
 cd behind
```


3) Install dependencies

```sh
 pip install -r requirements.txt
```
or (for mac)
```sh
 pip3 install -r requirements.txt
```

4) Run locally
```sh
 python server.py
```

---

Made with love, bad decisions, and way too much free time.

© [The MIT LIcense](LICENSE) - Aryan Brite
