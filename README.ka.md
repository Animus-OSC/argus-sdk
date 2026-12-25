<p align="center">
  <a href="https://github.com/Animus-OSC"><img src="assets/argus-sdk.webp" width="100%" alt="ANIMUS OSC · Argus SDK — JSON-სქემები Python-ისთვის" /></a>
</p>

<p align="center">
  <a href="#სწრაფი-დაწყება">სწრაფი დაწყება</a> &nbsp;·&nbsp;
  <a href="https://github.com/Animus-OSC/argus-sdk/releases/tag/v0.1.0-rc.1">RC 1</a> &nbsp;·&nbsp;
  <a href="https://github.com/Animus-OSC/argus-connection">CLI</a>
  <br />
  <a href="README.md" lang="en">English</a> &nbsp;·&nbsp;
  <a href="README.ru.md" lang="ru">Русский</a> &nbsp;·&nbsp;
  <strong>ქართული</strong>
</p>

**Argus SDK-ის მეშვეობით Python-ის პროგრამებში [Argus-ის](https://github.com/Animus-OSC/argus-connection) ექვსივე JSON-სქემის გამოყენება შეგიძლიათ.** ჩატვირთეთ სქემა სახელით და ნახეთ, რომელი ველები უნდა შეავსოს ტესტირების პროგრამამ. შედეგების CLI-სთვის გადაცემამდე შეგიძლიათ სქემა ვალიდატორსაც მიაწოდოთ. სქემები პაკეტს მოჰყვება. მათ ჩასატვირთად არც ქსელთან კავშირი გჭირდებათ და არც დამატებითი პაკეტები.

**Python 3.10+ · SDK 0.2.0 · [Argus 0.1.0 RC 1](https://github.com/Animus-OSC/argus-sdk/releases/tag/v0.1.0-rc.1).** ტეგი `v0.1.0-rc.1` აღნიშნავს Argus-ის ვერსიას. Python-ის პაკეტს საკუთარი ვერსია აქვს.

## სწრაფი დაწყება

შექმენით ცარიელი საქაღალდე, გახსენით მასში Bash და გაუშვით ქვემოთ მოცემული ბრძანებები. დაგჭირდებათ Python, `venv` და pip. ინსტალაციისას pip ჩამოტვირთავს [wheel ფაილს](https://github.com/Animus-OSC/argus-sdk/releases/download/v0.1.0-rc.1/animus_argus_sdk-0.2.0-py3-none-any.whl) და შეამოწმებს მის SHA-256 საკონტროლო ჯამს. ეს წინასწარი ვერსია ადგილობრივად აიწყო. აწყობის სერვისისგან მისი წარმომავლობის დამადასტურებელი ჩანაწერი არ გვაქვს.

```bash
python3 -m venv .venv
source .venv/bin/activate
url=https://github.com/Animus-OSC/argus-sdk/releases/download/v0.1.0-rc.1
wheel=animus_argus_sdk-0.2.0-py3-none-any.whl
sha=2bd154955612d888cfde0e0ba2270201bf0fb2b49726f2f80d268715eabbdda8
python -m pip install --no-index --no-deps "$url/$wheel#sha256=$sha"
python -m argus_sdk
```

ბრძანება `python -m argus_sdk` ეკრანზე გამოიტანს პაკეტის ვერსიასა და რეგისტრირებული სქემების სახელებს. ექვსივე სქემის ფაილის ბაიტების შესამოწმებლად თითოეული სქემა იმავე გარემოში ჩატვირთეთ.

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

ფუნქცია `contract_names()` აბრუნებს სახელების დალაგებულ კორტეჟს (`tuple`). ფუნქცია `load_schema(name)` ყოველი გამოძახებისას ახალ ლექსიკონს (`dict`) აბრუნებს. თუ სახელი უცნობია ან საკონტროლო ჯამები ერთმანეთს არ ემთხვევა, ფუნქცია `ValueError` გამონაკლისს წარმოქმნის. [რეესტრის](contracts.lock.json) მეშვეობით პაკეტის ფაილებში შეტანილი ცვლილებების აღმოჩენა შეგიძლიათ. თავად პაკეტის წარმომავლობა ცალკე გადაამოწმეთ.

## როგორ შევარჩიოთ სქემა

| კონტრაქტი | რას აღწერს |
| :--- | :--- |
| [`task-v1`](python/src/argus_sdk/schemas/task-v1.schema.json) | დავალებას, `tenant_id` და `project_id` იდენტიფიკატორებს, საწყისი კოდის კომიტსა და იდემპოტენტურობის გასაღებს. |
| [`plan-v1`](python/src/argus_sdk/schemas/plan-v1.schema.json) | ერთადერთ მხარდაჭერილ სინთეზურ ოპერაციას `synthetic-python-unit/v1`. |
| [`receipt-v1`](python/src/argus_sdk/schemas/receipt-v1.schema.json) | დასრულებული ოპერაციის შესრულების დასტურსა და მის საკონტროლო ჯამს. |
| [`outcome-v1`](python/src/argus_sdk/schemas/outcome-v1.schema.json) | ოპერაციის მდგომარეობას და, `PASS` ან `FAIL` სტატუსის შემთხვევაში, შესრულების დასტურსაც. |
| [`audit-plan-v1`](python/src/argus_sdk/schemas/audit-plan-v1.schema.json) | კონკრეტული გაშვებისა და კოდის ვერსიისთვის სავალდებულო ეტაპების ჩამონათვალს განსაზღვრული თანმიმდევრობით. |
| [`audit-results-v1`](python/src/argus_sdk/schemas/audit-results-v1.schema.json) | აღრიცხულ ეტაპებს, შემოწმებების რაოდენობას, გასვლის კოდებსა და შედეგების დამადასტურებელი ადგილობრივი ფაილების მისამართებს. |

### რატომ შეიძლება მივიღოთ `BLOCKED`, თუ შედეგების ფაილი სქემას შეესაბამება

[გეგმის მაგალითში](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/examples/audit-finalizer/plan.json) ოთხი ეტაპია სავალდებულო. [არასრული შედეგების ფაილში](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/examples/audit-finalizer/results-incomplete.json) სამი წარმატებული ეტაპია აღრიცხული და ფაილი შედეგების სქემას შეესაბამება. ამ ორ ფაილს ერთმანეთს მხოლოდ ბრძანება [`argus audit`](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/docs/REPRODUCE.md) ადარებს. ის ანგარიშში გამოტოვებულ E2E ეტაპს `NOT_RUN` სტატუსით მონიშნავს და დააბრუნებს `BLOCKED` სტატუსს. გასვლის კოდია 2.

SDK ტვირთავს **JSON Schema Draft 2020-12** ფორმატის დოკუმენტებს. თქვენი ვალიდატორი ამოწმებს დოკუმენტის სტრუქტურას. CLI დამატებით ამოწმებს ეტაპების იდენტიფიკატორებს, დამტკიცებული გეგმის საკონტროლო ჯამსა და შედეგების დამადასტურებელ ფაილებს. ის უარყოფს განმეორებულ გასაღებებსა და სხვა ორაზროვან მონაცემებს, რომლებიც JSON-ის დეკოდირებისას შეიძლება შეუმჩნეველი დარჩეს.

<details>
<summary><strong>შედეგის შემოწმება და მითითებული დასტურის სქემის მოძიება ქსელთან კავშირის გარეშე</strong></summary>

ამ დამატებითი მაგალითისთვის დაგჭირდებათ [Argus-ის ბირთვის ტესტებისთვის განკუთვნილი პაკეტები](https://github.com/Animus-OSC/argus-connection/blob/v0.1.0-rc.1/pkg/evidence/schema-requirements.txt), მათ შორის `jsonschema` და `referencing`. დააყენეთ ისინი აქტიურ გარემოში. ამის შემდეგ შემოწმების გაშვება ქსელთან კავშირის გარეშეც შეგიძლიათ.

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

თუ სტატუსია `BLOCKED`, შესრულების დასტურის მითითება დაუშვებელია. თუ სტატუსია `PASS` ან `FAIL`, საჭიროა მართებული დასტური. სქემები რეესტრში მათი არსებული `$id` მნიშვნელობებით შეიტანეთ, რათა ვალიდატორმა ფარდობითი `$ref` მითითებით შესაბამისი სქემა ადგილობრივად იპოვოს. სქემების თავდაპირველი იდენტიფიკატორები უცვლელი რჩება მაშინაც, როცა მათში ძველი სახელი `argus-open` გვხვდება. სქემების ქსელიდან ჩამოტვირთვა გამორთული დატოვეთ.

</details>

## თავსებადობა

0.2.0 ვერსიაში შენარჩუნებულია [0.1.0 ვერსიის](https://github.com/Animus-OSC/argus-sdk/tree/b88c23f6a60a6b1c27bd662cf31656501df9b9c3) ოთხივე სქემა. ჩამონათვალის ბოლოს აუდიტის ორი სქემა დაემატა. ოთხ ცვლადზე მნიშვნელობების პირდაპირ განაწილების ნაცვლად სქემები სახელებით მოიძიეთ. თუ ცვლილება თავსებადობას არღვევს, კონტრაქტს ახალი სახელი სჭირდება. ასევე საჭიროა ახალ ვერსიაზე გადასვლის ინსტრუქცია.

[ექვსივე სქემის ფაილის](https://github.com/Animus-OSC/argus-connection/tree/08828343efa3d2fa86ef4edb00b591327399b382/schemas) საკონტროლო ჯამები [რეესტრშია](contracts.lock.json) დაფიქსირებული. [Argus-ის ბირთვის თავსებადობის შემოწმებისას](https://github.com/Animus-OSC/argus-connection/blob/main/docs/SDK-COMPATIBILITY.md) ეს ფაილები wheel პაკეტში მოთავსებულ სქემებს ედრება. [Luka SDK](https://github.com/Animus-OSC/luka-sdk) ცალკე კლიენტია. Argus SDK-ში არც ქსელური კლიენტი შედის და არც MCP სერვერი.

## პროგრამის განვითარება

გაუშვით ტესტები რეპოზიტორიის ძირეული საქაღალდიდან Python 3.12-ის გამოყენებით.

```bash
PYTHONPATH="$PWD/python/src" python3 -B -m unittest discover -s python/tests -v
```

<details>
<summary><strong>wheel პაკეტის აწყობა ქსელთან კავშირის გარეშე და დაყენებული პაკეტის ტესტირება</strong></summary>

აწყობის გარემოში წინასწარ დააყენეთ `venv`, pip და [აწყობის ხელსაწყოს მითითებული ვერსია](python/pyproject.toml) `setuptools==84.2.1`. დროებითი ასლის გამოყენებით აწყობისას შექმნილი ფაილები რეპოზიტორიის სამუშაო საქაღალდის გარეთ დარჩება.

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

პაკეტში შედის რეესტრი, [ლიცენზია](LICENSE) და [საავტორო უფლებების შესახებ ცნობები](NOTICE). [ტესტები](python/tests/test_contracts.py) ამ ფაილებს რეპოზიტორიაში არსებულ ასლებს ადარებს.

---

<p align="center">
  <a href="https://github.com/Animus-OSC/argus-connection">Argus</a> &nbsp;·&nbsp; <strong>Argus SDK</strong> &nbsp;·&nbsp; <a href="https://github.com/Animus-OSC/luka-sdk">Luka SDK</a>
  <br />
  <sub><a href="https://github.com/Animus-OSC">ANIMUS OSC</a> &nbsp;·&nbsp; <a href="https://github.com/Animus-OSC/.github/blob/main/CONTRIBUTING.md">წვლილის შეტანა</a> &nbsp;·&nbsp; <a href="https://github.com/Animus-OSC/.github/blob/main/SECURITY.md">უსაფრთხოება</a> &nbsp;·&nbsp; <a href="LICENSE">ლიცენზია · Apache-2.0</a></sub>
</p>
