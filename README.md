<p align="center">
  <a href="https://github.com/Animus-OSC"><img src="assets/argus-sdk.webp" width="100%" alt="ANIMUS OSC · Argus SDK — JSON schemas for Python" /></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> &nbsp;·&nbsp;
  <a href="https://github.com/Animus-OSC/argus-sdk/releases/tag/v0.1.0-rc.1">RC 1</a> &nbsp;·&nbsp;
  <a href="https://github.com/Animus-OSC/argus-connection">CLI</a>
  <br />
  <strong>English</strong> &nbsp;·&nbsp;
  <a href="README.ru.md" lang="ru">Русский</a> &nbsp;·&nbsp;
  <a href="README.ka.md" lang="ka">ქართული</a>
</p>

**Argus SDK packages six [Argus](https://github.com/Animus-OSC/argus-connection) JSON schemas for Python.** Load a schema by name to see which fields a test runner must record, or pass it to a validator before sending results to the CLI. The schemas ship with the package and load offline with no runtime dependencies.

**Python 3.10+ · SDK 0.2.0 · [Argus 0.1.0 RC 1](https://github.com/Animus-OSC/argus-sdk/releases/tag/v0.1.0-rc.1).** The tag `v0.1.0-rc.1` identifies the Argus release. The Python package has its own version.

## Quick start

In a fresh directory, run these commands in Bash with Python, `venv` and pip. The first install downloads the [wheel](https://github.com/Animus-OSC/argus-sdk/releases/download/v0.1.0-rc.1/animus_argus_sdk-0.2.0-py3-none-any.whl) and checks its SHA-256. This pre-release was built locally without a hosted attestation.

```bash
python3 -m venv .venv
source .venv/bin/activate
url=https://github.com/Animus-OSC/argus-sdk/releases/download/v0.1.0-rc.1
wheel=animus_argus_sdk-0.2.0-py3-none-any.whl
sha=2bd154955612d888cfde0e0ba2270201bf0fb2b49726f2f80d268715eabbdda8
python -m pip install --no-index --no-deps "$url/$wheel#sha256=$sha"
python -m argus_sdk
```

`python -m argus_sdk` prints the version and registered names. To check the bytes of all six schemas, load each one in the same environment.

```python
from argus_sdk import contract_names, load_schema

schemas = {name: load_schema(name) for name in contract_names()}
print(len(schemas))
print(schemas["audit-plan-v1"]["required"])
```

```text
6
['version', 'run_id', 'project_id', 'source', 'stages']
```

`contract_names()` returns an ordered tuple. `load_schema(name)` returns a fresh dictionary on every call. It raises `ValueError` for an unknown name or a checksum mismatch. The [registry](contracts.lock.json) detects changes to the bundled files. Verify the package source separately.

## Choose a schema

| Contract | Use it for |
| :--- | :--- |
| [`task-v1`](python/src/argus_sdk/schemas/task-v1.schema.json) | A task, its tenant and project, source commit and idempotency key. |
| [`plan-v1`](python/src/argus_sdk/schemas/plan-v1.schema.json) | The single supported synthetic operation, `synthetic-python-unit/v1`. |
| [`receipt-v1`](python/src/argus_sdk/schemas/receipt-v1.schema.json) | A completed execution receipt and its digest. |
| [`outcome-v1`](python/src/argus_sdk/schemas/outcome-v1.schema.json) | An execution state and, for `PASS` or `FAIL`, a receipt. |
| [`audit-plan-v1`](python/src/argus_sdk/schemas/audit-plan-v1.schema.json) | The ordered list of required stages for a specific run and source revision. |
| [`audit-results-v1`](python/src/argus_sdk/schemas/audit-results-v1.schema.json) | Observed stages, check counts, exit codes and references to local evidence. |

### Why a valid results file can still be blocked

The [sample plan](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/examples/audit-finalizer/plan.json) requires four stages. The [incomplete results](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/examples/audit-finalizer/results-incomplete.json) contain three successful observations and satisfy the results schema. Only [`argus audit`](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/docs/REPRODUCE.md) compares the two files, marks the missing E2E stage `NOT_RUN` and returns `BLOCKED` with exit 2.

The SDK loads **JSON Schema Draft 2020-12** documents. Your validator checks document structure. The CLI also checks stage identity, the approved plan digest and the evidence files. It rejects duplicate keys and other ambiguous input that a JSON decoder can hide.

<details>
<summary><strong>Validate an outcome and resolve its receipt reference offline</strong></summary>

This optional example uses [the core test dependencies](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/pkg/evidence/schema-requirements.txt), including `jsonschema` and `referencing`. Install them in the active environment. The validation step then runs offline.

```bash
core=https://raw.githubusercontent.com/Animus-OSC/argus-connection
python -m pip install -r "$core/v0.1.0-rc.1/pkg/evidence/schema-requirements.txt"
```

```python
from argus_sdk import load_schema
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

outcome = load_schema("outcome-v1")
receipt = load_schema("receipt-v1")
registry = Registry().with_resources(
    (schema["$id"], Resource.from_contents(schema))
    for schema in (outcome, receipt)
)
validator = Draft202012Validator(
    outcome, registry=registry, format_checker=FormatChecker()
)
assert validator.is_valid({"state": "BLOCKED"})
assert not validator.is_valid({"state": "PASS"})
assert not validator.is_valid({"state": "PASS", "evidence": {}})
```

`BLOCKED` forbids a receipt. Both `PASS` and `FAIL` require a valid one. Register the schemas by their existing `$id` so the relative `$ref` resolves locally. Historical identifiers such as `argus-open` are stable schema IDs. Keep network retrieval disabled.

</details>

## Compatibility

Version 0.2.0 preserves the original four schemas from [SDK 0.1.0](https://github.com/Animus-OSC/argus-sdk/tree/b88c23f6a60a6b1c27bd662cf31656501df9b9c3) and appends the two audit schemas. Replace fixed four-value unpacking with named lookups. Breaking changes require a new contract name and a migration guide.

The [six schema files](https://github.com/Animus-OSC/argus-connection/tree/08828343efa3d2fa86ef4edb00b591327399b382/schemas) are pinned in the [registry](contracts.lock.json). The [core compatibility check](https://github.com/Animus-OSC/argus-connection/blob/main/docs/SDK-COMPATIBILITY.md) compares them with the files inside the wheel. [Luka SDK](https://github.com/Animus-OSC/luka-sdk) is a separate client. Argus SDK has no network client or MCP server.

## Development

Run the tests from the repository root with Python 3.12.

```bash
PYTHONPATH="$PWD/python/src" python3 -B -m unittest discover -s python/tests -v
```

<details>
<summary><strong>Build the wheel offline and test the installed package</strong></summary>

Start with `venv`, pip and the [pinned build backend](python/pyproject.toml) `setuptools==84.2.1` installed in the build environment. The temporary copy keeps build output outside the checkout.

```bash
(
  set -eu
  root=$PWD
  work=$(mktemp -d)
  cp -R python "$work/src"
  cd "$work"
  SOURCE_DATE_EPOCH=1704067200 python3 -I -m pip wheel --no-cache-dir \
    --no-index --no-build-isolation --no-deps --wheel-dir . ./src
  python3 -m venv env
  py="$work/env/bin/python"
  "$py" -I -m pip install --no-index --no-deps ./animus_argus_sdk-0.2.0-py3-none-any.whl
  "$py" -I -B -m unittest discover -s "$root/python/tests" -v
  "$py" -I -m argus_sdk
)
```

</details>

The package includes the registry, [license](LICENSE) and [notices](NOTICE). The [tests](python/tests/test_contracts.py) compare those files with the repository copies.

---

<p align="center">
  <a href="https://github.com/Animus-OSC/argus-connection">Argus</a> &nbsp;·&nbsp; <strong>Argus SDK</strong> &nbsp;·&nbsp; <a href="https://github.com/Animus-OSC/luka-sdk">Luka SDK</a>
  <br />
  <sub><a href="https://github.com/Animus-OSC">ANIMUS OSC</a> &nbsp;·&nbsp; <a href="https://github.com/Animus-OSC/.github/blob/main/CONTRIBUTING.md">Contributing</a> &nbsp;·&nbsp; <a href="https://github.com/Animus-OSC/.github/blob/main/SECURITY.md">Security</a> &nbsp;·&nbsp; <a href="LICENSE">License · Apache-2.0</a></sub>
</p>
