#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"
lake build UniversalProbesOfFiniteModules
lake env leanchecker UniversalProbesOfFiniteModules
audit="$(lake env lean Audit.lean)"
printf '%s\n' "$audit"

# Insist on one audit line per command. Reject sorryAx and any nonstandard axiom.
python3 - "$audit" <<'PY'
import re
import sys
from pathlib import Path

expected = set(re.findall(r"^#print axioms (\S+)$", Path("Audit.lean").read_text(), re.M))
allowed = {"propext", "Classical.choice", "Quot.sound"}
audited = set()
for line in re.sub(r"\n[ \t]+", " ", sys.argv[1]).splitlines():
    proof = re.fullmatch(r"'([^']+)' depends on axioms: \[(.*)\]", line.strip())
    axiom_free = re.fullmatch(r"'([^']+)' does not depend on any axioms", line.strip())
    if proof:
        name, axioms = proof.groups()
        extra = {item.strip() for item in axioms.split(",") if item.strip()} - allowed
        if extra:
            sys.exit(f"{name}: unexpected axioms {sorted(extra)}")
        audited.add(name)
    elif axiom_free:
        audited.add(axiom_free[1])
    else:
        sys.exit(f"Unrecognized audit output: {line}")
if not expected or audited != expected:
    sys.exit(f"Axiom audit mismatch: {sorted(expected ^ audited)}")
print(f"Audited {len(audited)} declarations; standard axioms only.")
PY
