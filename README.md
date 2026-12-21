# Argus SDK 0.2.0

Six local JSON Schema Draft 2020-12 contracts for [Argus](https://github.com/Animus-OSC/argus-connection).
Python 3.10 or newer. The bundle has no runtime dependencies, network calls, workers or model clients.
[DataLab SDK](https://github.com/Animus-OSC/animus-datalab-sdk) is a separate project.

```python
from argus_sdk import contract_names, load_schema

for name in contract_names():
    print(name, load_schema(name)["$id"])
```

Run `python -m argus_sdk` for the package version and ordered list.
`load_schema` returns a fresh document after comparing its raw bytes with the packaged digest.
An unknown name or a mismatch raises `ValueError`. The local registry detects corruption.
Authenticate the distribution independently before installing it.

## Compatibility

| SDK | Core contract source | Ordered names |
|---|---|---|
| 0.1.0 bootstrap | Original four v1 schemas | task-v1, plan-v1, receipt-v1, outcome-v1 |
| 0.2.0 candidate | [v0.1.0 contracts at 08828343](https://github.com/Animus-OSC/argus-connection/tree/08828343efa3d2fa86ef4edb00b591327399b382/schemas) | Original four, then audit-plan-v1, audit-results-v1 |

The original files, order, operation names, schema IDs and API remain unchanged.
Consumers that unpack four values should use explicit names or check membership before upgrading.
The strings in `$id` identify contracts, including historical `argus-open` identifiers.
Resolve the outcome schema's relative reference using the bundled receipt, with remote lookup disabled.
A breaking change requires a new versioned name, old and new examples and an explicit migration.
No aliases, implicit upgrades or cross-format conversions are supported.

Schema acceptance establishes structure only. An observation set missing E2E can satisfy the schema.
The core audit compares it with the approved plan and returns BLOCKED.
The strict core receipt reader additionally rejects duplicate keys, aliases, malformed times,
inconsistent states and mismatched digests. Passing a digest check does not authenticate the worker.

## Offline verification

From a clean SDK checkout with Python 3.12, pip, venv and setuptools 84.2.1 available locally, run in Bash.

```bash
set -eu
root=$(pwd -P)
work=$(mktemp -d)
PYTHONPATH="$root/python/src" python3 -B -m unittest discover -s python/tests -v
SOURCE_DATE_EPOCH=1704067200 python3 -I -m pip wheel --no-cache-dir --no-index \
  --no-build-isolation --no-deps --wheel-dir "$work" ./python
python3 -m venv "$work/env"
mkdir "$work/empty"
cd "$work/empty"
python="$work/env/bin/python"
"$python" -I -m pip install --no-index --no-deps --no-cache-dir "$work/animus_argus_sdk-0.2.0-py3-none-any.whl"
"$python" -I -B -m unittest discover -s "$root/python/tests" -v
"$python" -I -B -m argus_sdk
```

The package includes [the contract registry](contracts.lock.json), LICENSE and NOTICE.
Copies inside the Python project allow independent wheel builds. Tests compare those copies byte for byte.
Keep the wheel and check its contents against the reviewed sources in the core interoperability gate.
