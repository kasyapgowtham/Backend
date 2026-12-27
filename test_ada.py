import requests

BASE_URL = "http://127.0.0.1:8000"

GENERATE_TESTS = [
    {
        "name": "Text field",
        "prompt": "Build an ADA compliant textbox",
        "must_have": ['type="text"'],
        "must_not_have": ['type="textbox"', "<input", "useState("],
    },
    {
        "name": "Dropdown / Combobox",
        "prompt": "Build an ADA compliant dropdown combobox",
        "must_have": ['type="select"'],
        "must_not_have": ['type="combobox"', "<select"],
    },
    {
        "name": "Date field with error",
        "prompt": "Build an ADA compliant date field with error message",
        "must_have": ['type="date"', "aria-describedby"],
        "must_not_have": ["<input"],
    },
    {
        "name": "SSN field",
        "prompt": "Build an ADA compliant SSN field",
        "must_have": ['type="ssn"'],
        "must_not_have": ["<input"],
    },
    {
        "name": "Textarea",
        "prompt": "Build an ADA compliant textarea",
        "must_have": ['type="textarea"'],
        "must_not_have": ["<textarea"],
    },
    {
        "name": "Tooltip",
        "prompt": "Build an ADA compliant tooltip",
        "must_have": ['type="tooltip"', "ariaLabel"],
        "must_not_have": [],
    },
]

FIX_TESTS = [
    {
        "name": "Fix icon-only delete button",
        "code": '<UX click="{del}" symbol="far fa-trash-alt" type="button"/>',
        "must_have": ["useAriaTag", "fa-trash-alt","click"],
        "must_have_any": ["ariaLabel", "arialabel"],
        "must_not_have": ["<button"],
    },
    {
        "name": "Fix date field missing error association",
        "code": '<UX id="startDt" type="date" labelKey="startDtLbl" model="form.startDt" required errormessages={{ required: "common_mandatory_validation" }} />',
        "must_have": ['type="date"', "aria-describedby"],
        "must_not_have": ["<input"],
    },
]


def evaluate(output: str, test: dict) -> tuple[bool, list[str]]:
    errors = []
    out_lower = output.lower()

    for item in test.get("must_have", []):
        if item.lower() not in out_lower:
            errors.append(f"MISSING: {item}")

    if "must_have_any" in test:
        if not any(item.lower() in out_lower for item in test["must_have_any"]):
            errors.append(f"MISSING ANY OF: {test['must_have_any']}")

    for bad in test.get("must_not_have", []):
        if bad.lower() in out_lower:
            errors.append(f"FORBIDDEN: {bad}")

    return len(errors) == 0, errors


def main():
    passed = 0
    total = len(GENERATE_TESTS) + len(FIX_TESTS)

    print("=== /generate tests ===")
    for t in GENERATE_TESTS:
        resp = requests.post(
            f"{BASE_URL}/generate",
            json={"prompt": t["prompt"], "temperature": 0.1, "max_new_tokens": 900},
            timeout=120,
        )
        resp.raise_for_status()
        ok, errs = evaluate(resp.json()["output"], t)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {t['name']}" + (f" -> {', '.join(errs)}" if errs else ""))
        if ok:
            passed += 1

    print("\n=== /fix tests ===")
    for t in FIX_TESTS:
        resp = requests.post(
            f"{BASE_URL}/fix",
            json={"code": t["code"], "temperature": 0.1, "max_new_tokens": 900},
            timeout=120,
        )
        resp.raise_for_status()
        ok, errs = evaluate(resp.json()["output"], t)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {t['name']}" + (f" -> {', '.join(errs)}" if errs else ""))
        if ok:
            passed += 1

    print(f"\nScore: {passed}/{total} passed")


if __name__ == "__main__":
    main()