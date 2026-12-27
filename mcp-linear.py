import os
import anthropic
from dotenv import load_dotenv

load_dotenv(".env.local")  # loads ANTHROPIC_API_KEY and LINEAR_MCP_TOKEN
client = anthropic.Anthropic()

response = client.beta.messages.create(
    model="claude-opus-5",
    max_tokens=4096,
    messages=[
        {"role": "user", "content": "What tools do you have available?Show them as a numbered list"}
    ],
    mcp_servers=[
        {
            "type": "url",
            "url": "https://mcp.linear.app/mcp",
            "name": "linear",
            "authorization_token": os.environ["LINEAR_MCP_TOKEN"],
        }
    ],
    tools=[
    {
        "type": "mcp_toolset",
        "mcp_server_name": "linear",
        "default_config": {
            "enabled": False,
        },
        "configs": {
            "list_issues": {"enabled": True},
            "get_issue": {"enabled": True},
        },
    }
],
    betas=["mcp-client-2025-11-20"],
)

print(response)