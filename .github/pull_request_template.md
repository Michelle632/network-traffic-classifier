## Change and motivation

<!-- Describe the user problem, the change and the linked issue. -->

## Verification

From `src/`, run `python classify.py --help` after installation. For a data change, show one valid example and one rejected input. For charts, compare the plotted numbers with the source JSON and include an accessible text summary.

<!-- List what you ran, what passed and what remains untested. -->

## Review checklist

- [ ] I checked the issue's acceptance criteria and described any remaining gaps.
- [ ] I updated the relevant documentation or explained why no update was needed.
- [ ] I checked the diff for sensitive or unrelated files.

Keep raw traffic, identifiable logs and untrusted serialized models out of submissions. Use synthetic rows for validation tests. Do not commit regenerated models or replace the benchmark charts as a side effect.
