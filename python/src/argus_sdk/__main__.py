import json
from . import __version__, contract_names

print(json.dumps({
    "sdk": __version__,
    "contracts": contract_names(),
    "network_client": "NOT_IMPLEMENTED",
    "mcp_server": "NOT_IMPLEMENTED",
}))
