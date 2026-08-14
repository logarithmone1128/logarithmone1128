<div align="center">

# LOG

**Agent workflows · developer tools · verifiable open-source fixes**

Building small, reviewable improvements around collaboration infrastructure,
privacy boundaries, and reliable automation.

</div>

## Current focus

- Agent-facing CLIs and collaboration workflows
- Least-privilege permissions and privacy-safe integrations
- Reproducible fixes backed by regression tests and review evidence

## Upstream work

<!-- contributions:start -->
| Project | Change | Evidence | State |
| --- | --- | --- | --- |
| [`larksuite/cli`](https://github.com/larksuite/cli) | Made optional reaction enrichment obey least-privilege scope checks across four IM commands. | [Issue #2352](https://github.com/larksuite/cli/issues/2352) · [PR #2353](https://github.com/larksuite/cli/pull/2353) · focused, package, race, build and vet checks | **Under review** |
| [`larksuite/oapi-sdk-python`](https://github.com/larksuite/oapi-sdk-python) | Prevented credential-bearing WebSocket query values from appearing in lifecycle logs. | [Issue #141](https://github.com/larksuite/oapi-sdk-python/issues/141) · [PR #150](https://github.com/larksuite/oapi-sdk-python/pull/150) · 15 focused and 658 configured tests | **Under review** |
| [`obsidianmd/obsidian-help`](https://github.com/obsidianmd/obsidian-help) | Corrected a contribution-workflow documentation typo. | [PR #1127](https://github.com/obsidianmd/obsidian-help/pull/1127) · diff check | **Under review** |
<!-- contributions:end -->

Open pull requests are shown as **Under review**. A project is described as a
merged contribution only after the upstream repository records the merge.

## How I work

`reproduce → define the boundary → make the smallest complete change → test → upstream review`

The public record is the portfolio: issues, diffs, tests, review discussions,
and accepted changes.

