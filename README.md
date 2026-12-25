# match-video-agent

An AI agent project I am building on top my another ML project, Soccer Action Recognition

An AI agent answers questions in plain english about full soccer match videos, for exmaple: 
    "Show me every corner in the second half", or "clip all the shots"

The agent plans what to look for and queries a database of detected match events. It does this through my own MCP Server.

It then reasons and returns the timestamps and highlight clips. I measure accuracy against SoccerNet's human-made labels.
