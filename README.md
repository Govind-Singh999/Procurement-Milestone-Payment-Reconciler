# Procurement Milestone Payment Reconciler

**GOVIND AI LABS — Govind Singh Kushwah**

Reconcile fictional milestone payment schedules with actual payment records in integer minor currency units.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Fictional data only. One currency per input, no tax, FX, invoice authentication or actual government data. Negative adjustments are not supported.

## Research Context and Attribution

- [Janu-Chaudhary/chardi-contracts](https://github.com/Janu-Chaudhary/chardi-contracts) — previously reported license metadata: unknown; research reference only.
- [ConorsCode/open-fedspend-data](https://github.com/ConorsCode/open-fedspend-data) — previously reported license metadata: MIT; research reference only.

Independently written with AI assistance; no upstream code, models, data or assets copied or bundled. Original upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

9 local tests passed, including CLI valid and malformed input tests. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
