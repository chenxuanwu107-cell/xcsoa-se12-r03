# XCSOA SE12 — R03 Architecture Designer

[简体中文](README.zh-CN.md) · [Quick start](docs/QUICK_START.md) · [Research status](docs/RESEARCH_STATUS.md) · [License](LICENSE) · [Security](SECURITY.md)

**v0.1.0-rc.1 · RESEARCH_CANDIDATE · NOT_ACTIVE · NOT_PRODUCTION_QUALIFIED**

R03, **Architecture Designer / Software Architecture Research**, is the third position in the XCSOA SE12 system designed by yidewen. It recovers architecture constraints and compares changes under the complete behavior contract, including ownership, concurrency, persistence, recovery and long-term cost. Start with the twelve-module core and load an expert reference only when it can change a decision.

The sixteen expert references are research-derived lenses. Their names identify research sources. The researchers did not jointly develop or endorse this Skill. R03 can work on its own. It can also consume a requirements note from R01 and hand an architecture decision to R02. A Xuanwu installation is unnecessary.

## Use

Read [SKILL.md](skills/r03-architecture/SKILL.md) and keep its relative references with it. Provide the actual user goal, source revision, consumers, hard constraints, permissions and intended decision. A localized change may require zero expert notes. Try the [synthetic examples](skills/r03-architecture/examples.md) or see the [combined handoff](docs/COMBINED_EXAMPLE.md).

## Qualification and license

The [evaluation protocol](docs/RESEARCH_STATUS.md) records the inherited comparison and expert-loading ablations. Real-model behavior, engineering impact and production qualification remain untested. Read the [native acceptance record](NATIVE_ACCEPTANCE_REPORT.md) for the exact local scope.

The proposed R03 scope of XCSOA Individual & Independent Professional Use License v0.1.0 is custom source-available. Upon express adoption and authorized public publication, it permits eligible individual commercial work and ordinary work products under its conditions. Organizational Skill operation, proxy operation and resale require separate permission. Applicable platform and legal rights remain. See the [English license](LICENSE), [Chinese reference translation](legal/LICENSE-CANDIDATE.zh-CN.md) and [scope review](legal/REVIEW.md).

The [file list](FILE_LIST.md), [source ledger](provenance/SOURCE_LEDGER.json) and [release manifest](release-manifest.json) define the candidate's contents. See [R01/R02](https://github.com/chenxuanwu107-cell/xcsoa-se12-r01-r02) for the first two positions.
