# Argus SDK

Public Apache-2.0 integration surface for Argus Open Source and future Cloud/self-hosted services.

**Bootstrap implementation:** a zero-runtime-dependency Python contract-schema bundle and versioned JSON schemas. The running synthetic CLI and Go interfaces live in [argus-open](https://github.com/Animus-OSC/argus-open). No network client, MCP server, hosted endpoint or production service is claimed by this bootstrap.

```sh
PYTHONPATH=python/src python3 -m unittest discover -s python/tests -v
PYTHONPATH=python/src python3 -m argus_sdk
```

MCP is the planned AI-facing adapter; SDK includes contracts and future typed clients/adapters. Model output never grants execution or deployment authority.

Private Cloud, Enterprise and DataLab implementations are not included. The free DataLab SDK is a separate project: https://github.com/Animus-OSC/animus-datalab-sdk.
