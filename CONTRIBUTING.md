# Contributing to Network Traffic Classifier

## Find your first task

Browse [good first issues](https://github.com/moviii/network-traffic-classifier/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) or [help wanted](https://github.com/moviii/network-traffic-classifier/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22). Check existing comments and linked pull requests before starting. If a task is free, describe your approach in a comment so others can coordinate.

### Python and CSV data

Start in `src/columns.py` for field names, `src/classify.py` for CSV input or `outputs/summary.json` for presentation work. Use a disposable checkout for training because it replaces saved outputs.

## Submit a change

1. Fork the project and create a short branch from the current `main`. A small documentation change can be made in the GitHub web editor.
2. Follow the [setup guide](README.md#setup). Keep one user problem per pull request. Avoid unrelated formatting or regenerated files.
3. Check your work using the guidance below. Include the environment and results in your pull request, along with any skipped checks.
4. Open the pull request against `moviii/network-traffic-classifier:main`. Use `Closes #123` only if the change resolves the entire issue. Revise on the same branch when reviewers leave feedback.

## Check your work

From `src/`, run `python classify.py --help` after installation. For a data change, show one valid example and one rejected input. For charts, compare the plotted numbers with the source JSON and include an accessible text summary.

For a documentation change, preview the rendered Markdown, follow relative links and check the instructions from a clean checkout. For a bug fix, describe what failed before the change and how to reproduce the corrected result.

## Privacy and collaboration

Keep raw traffic, identifiable logs and untrusted serialized models out of submissions. Use synthetic rows for validation tests. Do not commit regenerated models or replace the benchmark charts as a side effect.

Tell the maintainer privately about sensitive defects. Avoid public reproduction details for security problems. Keep feedback specific and respectful, give credit for others' work and submit only material you can share under the [MIT license](LICENSE).
