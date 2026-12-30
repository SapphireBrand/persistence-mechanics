# Persistence Mechanics

An educational site and a collection of standalone Python models for exploring Kate Meyer’s Persistence Mechanics papers and Lean formalization.

## Python models

[Browse the Python source and tests](learning-platform/tools)

- [WireSchedule](learning-platform/tools/pmk_wire_schedule.py) and [scheduler tests](learning-platform/tools/test_pmk_wire_schedule.py)
- [Tau decay handoffs](learning-platform/tools/pmk_tau_transition.py), [nonstrange tau split](learning-platform/tools/pmk_tau_nonstrange_split.py), and [decay timing tests](learning-platform/tools/test_pmk_weak_decay_timing.py)
- [Operation inventory](learning-platform/tools/operation-inventory.md) and [deferred work](learning-platform/tools/deferred-work.md)

From the repository root, run the tests with Python 3.11 or later and NumPy installed.

```sh
python -m unittest discover -s learning-platform/tools -p "test_*.py"
```

## Learning platform

Open [learning-platform/index.html](learning-platform/index.html) in a browser. The site and its search run locally from static files. The source PDFs and lesson media are bundled with the site.
