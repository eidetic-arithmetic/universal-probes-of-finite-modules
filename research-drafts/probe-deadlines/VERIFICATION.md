# Verification, 26 December 2026 UTC

Fresh replay under Python 3 with assertions enabled (unchanged source, loaded into memory without writing cache files):
- `checks/probe_checks.py` passed: 268,163 budget cases, 1,070,669 exact incidence identities, 5,086,227 tail inequalities, 125,846 strict examples. Exhaustive and seeded prime-field action libraries included noncommuting operations.
- `checks/balance_probes.py` passed: 382 tuples; 131 needed exchanges after initialization; 617 exchanges, maximum 10. Each checks every previous deadline and the eventual span.
- `checks/branch_profiles.py` passed: 512 probes on dimension nine with incompatible individual maxima; 4,096 probe-pairs on dimension six, 1,152 exceed the naive one-row estimate; dimension 18 window two gives actual rank 16 vs estimate 10; all designated group witnesses and 48 arbitrary tuples per tested family replayed.
- `checks/field_deviations.py` passed: 4,235 literal ordered probe-tuple/vector/horizon incidence checks; F2 versus F4 control; 16,384 literal probe enumeration for a dimension-14 incompatible-maxima example.

Run from the draft directory:
```sh
python3 -B checks/probe_checks.py
python3 -B checks/balance_probes.py
python3 -B checks/branch_profiles.py
python3 -B checks/field_deviations.py
sha256sum -c SHA256SUMS
```

These are finite checks, not independent verification of the general proof. The older polynomial-sensor notes are included as written dependencies, not newly verified results.