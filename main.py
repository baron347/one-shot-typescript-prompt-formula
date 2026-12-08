"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Pure stdlib, no network, no clock, no
randomness: two runs produce byte-identical output.
"""

import hashlib
import os
import sys

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] exactly as [SPEC] says "
    "— nothing beyond it, no extra file, feature, or dependency. "
    "Types: strict mode; explicit types on every export and function boundary; "
    "no `any`, no `as` casts, no `// @ts-ignore`, no non-null `!`; "
    "`unknown` only with narrowing. "
    "Errors: every fallible call returns a typed Result or throws a named error; "
    "handle every branch, never swallow. "
    "Tests: unit tests for every public function, edge case, and failure path. "
    "Gate: `npm run build` and `npm run lint` must pass clean — a failing gate "
    "means not done; fix and rerun until green. "
    "Verify: run the app end-to-end against [ACCEPTANCE] and paste the passing "
    "build, lint, and test output as proof. Ship nothing without that proof. "
    "Variants: [API|CLI|UI] — same rules, only the entry point changes."
)


def main() -> int:
    text = FORMULA
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        print(f"entry.txt would be {len(text)} chars, outside 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt would be whitespace only", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars, {len(encoded)} bytes, "
          f"sha256={hashlib.sha256(encoded).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
