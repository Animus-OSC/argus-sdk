<p align="center">
  <a href="https://github.com/Animus-OSC"><img src="assets/argus-sdk.webp" width="100%" alt="ANIMUS OSC · Argus SDK — Схемы JSON для Python" /></a>
</p>

<p align="center">
  <a href="#быстрый-старт">Быстрый старт</a> &nbsp;·&nbsp;
  <a href="https://github.com/Animus-OSC/argus-sdk/releases/tag/v0.1.0-rc.1">RC 1</a> &nbsp;·&nbsp;
  <a href="https://github.com/Animus-OSC/argus-connection">CLI</a>
  <br />
  <a href="README.md" lang="en">English</a> &nbsp;·&nbsp;
  <strong>Русский</strong> &nbsp;·&nbsp;
  <a href="README.ka.md" lang="ka">ქართული</a>
</p>

**Argus SDK даёт Python-приложениям доступ к шести JSON-схемам [Argus](https://github.com/Animus-OSC/argus-connection).** По имени схемы можно узнать, какие поля должна записать тестовая система. Передайте схему валидатору, чтобы проверить данные до запуска CLI. Схемы входят в пакет и загружаются без сети и внешних зависимостей.

**Python 3.10+ · SDK 0.2.0 · [Argus 0.1.0 RC 1](https://github.com/Animus-OSC/argus-sdk/releases/tag/v0.1.0-rc.1).** Тег `v0.1.0-rc.1` обозначает предварительный выпуск Argus. У Python-пакета собственная версия.

## Быстрый старт

Откройте Bash в пустом каталоге. Нужны Python, `venv` и pip. При первой установке pip скачает [wheel](https://github.com/Animus-OSC/argus-sdk/releases/download/v0.1.0-rc.1/animus_argus_sdk-0.2.0-py3-none-any.whl) и сверит его SHA-256. Пакет собран локально, без аттестации GitHub Actions.

```bash
python3 -m venv .venv
source .venv/bin/activate
url=https://github.com/Animus-OSC/argus-sdk/releases/download/v0.1.0-rc.1
wheel=animus_argus_sdk-0.2.0-py3-none-any.whl
sha=2bd154955612d888cfde0e0ba2270201bf0fb2b49726f2f80d268715eabbdda8
python -m pip install --no-index --no-deps "$url/$wheel#sha256=$sha"
python -m argus_sdk
```

Команда `python -m argus_sdk` выводит версию и список зарегистрированных имён. Чтобы проверить содержимое всех шести схем, загрузите их в том же окружении.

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

`contract_names()` возвращает упорядоченный кортеж. При каждом вызове `load_schema(name)` возвращает новый словарь. Если имя неизвестно или хеш файла не совпадает, функция вызывает `ValueError`. [Реестр](contracts.lock.json) помогает обнаружить изменения файлов внутри пакета. Происхождение самого пакета проверяйте отдельно.

## Выбор схемы

| Контракт | Назначение |
| :--- | :--- |
| [`task-v1`](python/src/argus_sdk/schemas/task-v1.schema.json) | Задача, идентификаторы клиента и проекта, исходный коммит и ключ идемпотентности. |
| [`plan-v1`](python/src/argus_sdk/schemas/plan-v1.schema.json) | План выполнения единственной поддерживаемой демонстрационной операции `synthetic-python-unit/v1`. |
| [`receipt-v1`](python/src/argus_sdk/schemas/receipt-v1.schema.json) | Квитанция о завершённом выполнении и её хеш. |
| [`outcome-v1`](python/src/argus_sdk/schemas/outcome-v1.schema.json) | Состояние выполнения и обязательная для `PASS` и `FAIL` квитанция. |
| [`audit-plan-v1`](python/src/argus_sdk/schemas/audit-plan-v1.schema.json) | Упорядоченный список обязательных этапов для конкретного запуска и ревизии исходников. |
| [`audit-results-v1`](python/src/argus_sdk/schemas/audit-results-v1.schema.json) | Результаты этапов, число проверок, коды выхода и ссылки на локальные файлы. |

### Почему корректный JSON может дать BLOCKED

В [плане из примера](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/examples/audit-finalizer/plan.json) четыре обязательных этапа. [Файл с неполными результатами](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/examples/audit-finalizer/results-incomplete.json) содержит три успешных этапа и соответствует схеме. Команда [`argus audit`](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/docs/REPRODUCE.md) сравнивает оба файла, помечает пропущенный этап E2E как `NOT_RUN` и возвращает `BLOCKED` с кодом 2.

SDK загружает документы **JSON Schema Draft 2020-12**. Валидатор проверяет структуру данных. CLI дополнительно сверяет идентификаторы этапов, хеш утверждённого плана и подтверждающие файлы. Он отклоняет повторяющиеся ключи и другие неоднозначности, которые могут исчезнуть при обычном разборе JSON.

<details>
<summary><strong>Проверить итог операции и разрешить ссылку на квитанцию без сети</strong></summary>

Для этого примера понадобятся [тестовые зависимости ядра](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/pkg/evidence/schema-requirements.txt), включая `jsonschema` и `referencing`. Установите их в активное окружение. Сама проверка работает без сети.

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

Для `BLOCKED` квитанция запрещена, для `PASS` и `FAIL` она обязательна. Зарегистрируйте схемы по исходным `$id`, чтобы разрешить относительную ссылку `$ref` локально. Исторические имена с `argus-open` остаются действующими идентификаторами. Загрузку схем из сети оставьте отключённой.

</details>

## Совместимость

В версии 0.2.0 сохранены первые четыре схемы из [SDK 0.1.0](https://github.com/Animus-OSC/argus-sdk/tree/b88c23f6a60a6b1c27bd662cf31656501df9b9c3) и добавлены две схемы аудита. Если ваш код распаковывает кортеж ровно в четыре переменные, перейдите на выбор схем по именам. Для несовместимых изменений требуется новое имя контракта и руководство по миграции.

[Реестр](contracts.lock.json) фиксирует хеши [шести исходных схем](https://github.com/Animus-OSC/argus-connection/tree/08828343efa3d2fa86ef4edb00b591327399b382/schemas). [Проверка совместимости ядра](https://github.com/Animus-OSC/argus-connection/blob/main/docs/SDK-COMPATIBILITY.md) сравнивает схемы с содержимым wheel. [Luka SDK](https://github.com/Animus-OSC/luka-sdk) — отдельный клиент. В Argus SDK нет сетевого клиента или MCP-сервера.

## Разработка

Запустите тесты из корня репозитория с Python 3.12.

```bash
PYTHONPATH="$PWD/python/src" python3 -B -m unittest discover -s python/tests -v
```

<details>
<summary><strong>Собрать wheel без сети и протестировать установленный пакет</strong></summary>

Подготовьте `venv`, pip и [заданную версию сборщика](python/pyproject.toml) `setuptools==84.2.1`. Работа с временной копией оставляет исходный каталог чистым.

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

Пакет содержит копии реестра, [лицензии](LICENSE) и [уведомлений](NOTICE). [Тесты](python/tests/test_contracts.py) сравнивают их с файлами в репозитории.

---

<p align="center">
  <a href="https://github.com/Animus-OSC/argus-connection">Argus</a> &nbsp;·&nbsp; <strong>Argus SDK</strong> &nbsp;·&nbsp; <a href="https://github.com/Animus-OSC/luka-sdk">Luka SDK</a>
  <br />
  <sub><a href="https://github.com/Animus-OSC">ANIMUS OSC</a> &nbsp;·&nbsp; <a href="https://github.com/Animus-OSC/.github/blob/main/CONTRIBUTING.md">Как внести вклад</a> &nbsp;·&nbsp; <a href="https://github.com/Animus-OSC/.github/blob/main/SECURITY.md">Безопасность</a> &nbsp;·&nbsp; <a href="LICENSE">Лицензия · Apache-2.0</a></sub>
</p>
