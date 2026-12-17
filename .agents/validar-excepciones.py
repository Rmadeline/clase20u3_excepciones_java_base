import json
import re
import sys

def main():
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        data = {}

    inp = data.get("tool_input") or data.get("input") or {}
    path = inp.get("file_path") or inp.get("path") or data.get("file_path") or ""
    code = inp.get("content") or inp.get("new_text") or inp.get("new_string") or ""

    if path.endswith(".java") and code:
        vacio = re.search(r"catch\s*\([^)]*\)\s*\{\s*\}", code)
        generico = re.search(r"catch\s*\(\s*(Throwable|Error)\b[^)]*\)", code)
        if vacio or generico:
            out = {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": "[Hook] Detuve la edicion: no se permite catch vacio ni captura generica Throwable/Error."
                }
            }
            print(json.dumps(out, ensure_ascii=False))
            return

    out = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "allow",
            "permissionDecisionReason": "Edicion valida en Java."
        }
    }
    print(json.dumps(out, ensure_ascii=False))

if __name__ == "__main__":
    main()
