# Release Guard

A dependency-free Node.js CLI that evaluates a release checklist and returns an exit code suitable for CI/CD pipelines.

## Run
Requires Node.js 20+. From the project directory:

```sh
node guard.mjs release.json
node --test
```

Each JSON array entry has a unique nonempty `id`, a boolean `required`, and a `status` of `pending`, `passed`, or `failed`. Change `code-review` to `passed` in the sample to unblock the release. Optional incomplete checks produce warnings.

## Exit codes
- 0: all required checks passed
- 1: at least one required check is incomplete
- 2: invalid input or file error

## Design
The pure `evaluate` function separates policy from file I/O. Tests exercise validation and release decisions. In CI, run `node guard.mjs release.json` before a deployment step; a nonzero exit code can stop the job.

## Limitations
This tool trusts manually supplied statuses. It does not run tests, query GitHub, verify approvals, or deploy anything. The sample intentionally blocks a release. Extend it by consuming real CI results and adding integration tests.
