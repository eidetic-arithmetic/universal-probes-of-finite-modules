# Flexible word slots and extending a probe

**Research draft, Jason Gray and collaborators (assisted by OpenAI Astra, Sol and Luna where attributed in the original manuscripts).** Public archival release: **26 December 2026 UTC**. Exact source snapshot: [14d4cf83792073c86fa94f1c0b28b3d5bb182447](https://github.com/Jason1649/Math/tree/14d4cf83792073c86fa94f1c0b28b3d5bb182447). The original manuscript/source attribution and dates are preserved. The source checkpoints for the new mathematical work are:
- Flexible-slots.md: 2026-12-26T02:20:52Z — [bf4042cb90](https://github.com/Jason1649/Math/commit/bf4042cb90052c321b69251cf1b2de468dca2d96)
- Lifting-slots.md: 2026-12-26T02:20:52Z — [bf4042cb90](https://github.com/Jason1649/Math/commit/bf4042cb90052c321b69251cf1b2de468dca2d96)

## Results and boundaries

[Flexible slots](Flexible-slots.md) and [Adding one probe without moving the others](Lifting-slots.md) continue the earlier [probe-deadline manuscript](../probe-deadlines.pdf). Instead of keeping **all** words of bounded length, require one actual word per deadline slot. Over infinite fields or sufficiently large finite fields the determinant argument yields a balanced independent-reading basis. The extension theorem preserves earlier **probes** while allowing their word choices to change; for the stated field-size and quotient-dimension promises one can lift a new shortest word budget. In particular balanced finite-field budgets are attained through (h\le(q+1)b+2); two probes need no field-size restriction. Exact-date, fixed-probe, and general later-slot statements are different. The universal case outside the stated range is not asserted solved.

## Verification

Both supplied Python finite-field checkers freshly passed from the unchanged source in memory. No new Lean, complete proof audit or PDF rebuild is claimed. See [VERIFICATION.md](VERIFICATION.md), [SHA256SUMS](SHA256SUMS), and [SOURCE-BLOBS.tsv](SOURCE-BLOBS.tsv). All copied mathematical and computational files have exact Git blob identity with the pinned private source. Prior public versions are retained.
