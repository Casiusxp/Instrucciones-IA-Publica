#!/usr/bin/env python3
"""Read-only structural validation of the sole eaiw-project-setup/1 JSON block.
Never validates human approval, account identity, privacy, access or connectivity.
"""
import json
import re
import sys
from pathlib import Path

ROLES = {"coordinator", "implementer", "auditor", "integrator"}
SECRET = re.compile(
    r"(?i)(?:-----[A-Z ]*PRIVATE KEY-----|"
    r"\b(?:gh[pousr]_[A-Za-z0-9_]{12,}|github_pat_[A-Za-z0-9_]{12,}|"
    r"sk-[A-Za-z0-9_-]{12,}|AKIA[A-Z0-9]{16}|eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+)\b|"
    r"\b(?:password|passwd|secret|api[_-]?key|access[_-]?token|authorization|cookie|session[_-]?id|x-amz-signature)\s*[:=]\s*\S+|"
    r"https?://[^/\s@]+:[^/\s@]+@)"
)
PLACEHOLDER = re.compile(r"(?i)^(?:\s*|\[.*\]|<.*>|todo|tbd|unknown|placeholder|n/?a)$")

def parse(text):
    blocks = re.findall(r"^\x60{3}json[^\S\n]*\n(.*?)^\x60{3}[^\S\n]*$", text, re.M | re.S)
    if len(blocks) != 1:
        raise ValueError("expected exactly one fenced JSON block")
    def unique(pairs):
        out = {}
        for k, v in pairs:
            if k in out:
                raise ValueError("duplicate JSON key")
            out[k] = v
        return out
    return json.loads(blocks[0], object_pairs_hook=unique)

def validate(obj):
    errors = []
    def objkeys(value, required, optional=()):
        return isinstance(value, dict) and set(required) <= value.keys() <= set(required) | set(optional)
    def label(value):
        return isinstance(value, str) and not PLACEHOLDER.fullmatch(value.strip()) and len(value) <= 1024 and '\n' not in value and '\r' not in value
    def strings(value, allow_empty=False):
        return isinstance(value, list) and (allow_empty or bool(value)) and all(label(v) for v in value)
    def scan(value):
        if isinstance(value, str):
            return bool(SECRET.search(value))
        if isinstance(value, dict):
            return any(scan(k) or scan(v) for k, v in value.items())
        if isinstance(value, list):
            return any(scan(v) for v in value)
        return False
    if scan(obj):
        errors.append("possible secret; remove manually; detection is not exhaustive")
    if not objkeys(obj, {"schema", "mode", "source_of_truth", "owner", "roles", "communication",
                         "permissions", "validation", "reservation_hours", "triggers",
                         "confirmation_reference"}, {"fallbacks"}):
        return errors + ["unexpected or missing top-level fields"]
    if obj["schema"] != "eaiw-project-setup/1":
        errors.append("invalid schema")
    mode = obj["mode"]
    if mode not in ("single-ai", "multi-ai"):
        errors.append("invalid mode")
    for field in ("source_of_truth", "owner", "confirmation_reference"):
        if not label(obj[field]):
            errors.append(f"missing/placeholder {field}")
    roles = obj["roles"]
    if not objkeys(roles, ROLES):
        errors.append("missing or extra roles")
    else:
        for role, value in roles.items():
            if value is None and mode == "single-ai" and role in {"auditor", "integrator"}:
                continue
            if not label(value):
                errors.append(f"invalid role: {role}")
        def norm(value):
            return value.strip().casefold() if label(value) else None
        impl = norm(roles["implementer"])
        if impl and any(norm(roles[r]) == impl for r in ("auditor", "integrator")):
            errors.append("implementer cannot audit or integrate own PR")
        fallbacks = obj.get("fallbacks", {})
        if not isinstance(fallbacks, dict) or not set(fallbacks) <= ROLES:
            errors.append("invalid fallback roles")
        else:
            for role, value in fallbacks.items():
                if not label(value) or norm(value) == norm(roles[role]):
                    errors.append("invalid or duplicate fallback")
                if role in {"auditor", "integrator"} and norm(value) == impl:
                    errors.append("implementer cannot be independent fallback")
                if role == "implementer" and norm(value) in {norm(roles["auditor"]), norm(roles["integrator"]), norm(fallbacks.get("auditor")), norm(fallbacks.get("integrator"))}:
                    errors.append("implementer fallback conflicts with independent roles")
    comm = obj["communication"]
    if not objkeys(comm, {"method", "destination", "enabled", "verification_reference"}):
        errors.append("invalid communication fields")
    else:
        if comm["method"] not in ("manual", "github-issue", "a2a-mailbox") or not label(comm["destination"]) or type(comm["enabled"]) is not bool:
            errors.append("invalid communication configuration")
        if comm["enabled"] is True and not label(comm["verification_reference"]):
            errors.append("enabled communication requires a verification reference")
        if comm["enabled"] is False and comm["verification_reference"] is not None and not label(comm["verification_reference"]):
            errors.append("invalid communication verification reference")
    perm = obj["permissions"]
    if not objkeys(perm, {"spend", "actions", "merge", "publish"}) or perm.get("spend") not in ("none", "explicit-owner-approval") or any(perm.get(k) != "explicit-owner-approval" for k in ("actions","merge","publish")):
        errors.append("permissions must never grant spending or actions")
    v = obj["validation"]
    if not objkeys(v, {"test_environment", "checks", "gates"}) or not label(v.get("test_environment")) or not strings(v.get("checks")) or not strings(v.get("gates")):
        errors.append("missing validation fields")
    if type(obj["reservation_hours"]) is not int or obj["reservation_hours"] <= 0:
        errors.append("reservation_hours must be positive integer")
    if not strings(obj["triggers"], allow_empty=True):
        errors.append("invalid trigger list")
    return errors

def main():
    if len(sys.argv) != 2:
        print("Usage: validate_project_setup.py <coordination.md>")
        return 2
    try:
        p = Path(sys.argv[1])
        if p.stat().st_size > 65536:
            raise ValueError("file exceeds 64 KiB")
        errors = validate(parse(p.read_text(encoding="utf-8")))
    except (OSError, UnicodeError, ValueError, RecursionError):
        print("Invalid or unreadable setup record (details withheld)")
        return 1
    for err in errors:
        print("ERROR", err)
    if not errors:
        print("Structural validation passed; approval, identity, access, privacy and connection are NOT verified.")
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
