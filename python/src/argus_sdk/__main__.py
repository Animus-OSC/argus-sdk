import json
from .contracts import contract_names
print(json.dumps({"sdk": "0.1.0", "contracts": contract_names(), "network_client": "NOT_IMPLEMENTED", "mcp_server": "NOT_IMPLEMENTED"}))
