# Persistence Mechanics

An educational site and a collection of standalone Python models for exploring Kate Meyer’s Persistence Mechanics papers and Lean formalization.

## Learning platform

Open [learning-platform/index.html](learning-platform/index.html) in a browser. The site and its search run locally from static files. The source PDFs and lesson media are bundled with the site.

## Python models

The models and their tests live in [learning-platform/tools](learning-platform/tools). The [operation inventory](learning-platform/tools/operation-inventory.md) links the source definitions and implementations. The [deferred work list](learning-platform/tools/deferred-work.md) records open operations, unresolved physical rules, and comparisons.

From the repository root, run the tests with Python 3.11 or later and NumPy installed.

```sh
python -m unittest discover -s learning-platform/tools -p "test_*.py"
```
