# Qblox DevOps assignment: CI snippets

Illustrative GitLab CI snippets for the build, test and release process of `q_firmware`, `q_low_level` and `q_high_level`. The design and reasoning are in the design document. These files show the key mechanisms, not a complete pipeline.

![Flow](flow-diagram.png)

## What each file shows

| File | Shows |
|---|---|
| `q_firmware/.gitlab-ci.yml` | Full firmware build on MRs only when firmware code changed (`rules: changes`). On a version tag the firmware is built once and uploaded with a SHA256. HIL flashes that exact binary on a lab runner (`tags`, `resource_group`). The release `needs:` HIL. A downstream trigger starts q_low_level. |
| `q_low_level/.gitlab-ci.yml` | Unit tests with mocked hardware (safe for forks). Build once with the version from the tag. HIL against each supported firmware version, only in protected pipelines. Publish to PyPI after HIL. Triggers q_high_level. |
| `q_low_level/supported_firmware.py` | Runtime firmware check with a clear error message. pip cannot resolve firmware, so the package checks it on connect. |
| `q_high_level/.gitlab-ci.yml` | Same four steps, with an end-to-end HIL test. It depends on a version range of q_low_level, not a pin. |

## The four steps (same in every repo)

1. Merge request: fast checks without hardware.
2. Build once on a tag `vX.Y.Z`.
3. HIL test of that exact artifact: the release gate.
4. Release the tested artifact unchanged.

## Assumptions

- Version tags `vX.Y.Z` are protected in each GitLab project, so only maintainers can trigger a release.
- Secrets (`FIRMWARE_READ_TOKEN`, PyPI token) are masked, protected CI/CD variables.
- Lab runners are registered with the tag `hil-rig` and only accept protected jobs.
- `./scripts/*.sh` are placeholders for the real build, flash and health-check commands.
