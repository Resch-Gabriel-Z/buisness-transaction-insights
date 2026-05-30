# Release Checklist

Before tagging `v1.0.0`:

- [ ] Run `python scripts/generate_example_data.py`
- [ ] Run the CLI example command
- [ ] Run `python -m pytest`
- [ ] Review `reports/example_report.md`
- [ ] Confirm README scope and limitations are accurate
- [ ] Confirm no raw private data is committed
- [ ] Confirm generated files are intentionally tracked or ignored
- [ ] Create git tag `v1.0.0`
