<p align="center">
  <img src="./assets/profile-signal.svg" alt="LOG public build ledger" width="100%" />
</p>

<p align="center">
  <strong>Agent workflows · developer tools · verifiable open-source fixes</strong><br />
  Building small, reviewable improvements around collaboration infrastructure,<br />
  privacy boundaries, and reliable automation.
</p>

<p align="center">
  <a href="#current-focus">Focus</a> ·
  <a href="#original-build">Original build</a> ·
  <a href="#upstream-work">Upstream work</a> ·
  <a href="#build-loop">Build loop</a>
</p>

## Current focus

- Agent-facing CLIs and collaboration workflows
- Least-privilege permissions and privacy-safe integrations
- Reproducible fixes backed by regression tests and review evidence

## Original build

### [`mergeledger`](https://github.com/logarithmone1128/mergeledger)

An evidence-first contribution ledger and honest profile renderer. It refreshes
pull-request state from GitHub, blocks unsupported merge claims, scans public
ledgers for identity leakage, and renders profile-ready Markdown cards.

[`v0.1.0`](https://github.com/logarithmone1128/mergeledger/releases/tag/v0.1.0) · `audit · refresh · render` · Python 3.9+ · zero runtime dependencies

## Upstream work

Each entry separates the change, its verification record, and its current
upstream state.

<!-- contributions:start -->
### `01` · [`larksuite/cli`](https://github.com/larksuite/cli)

**Least privilege** · `Go` · **Under review**

Made optional reaction enrichment obey least-privilege scope checks across four IM commands.

Evidence → [Issue #2352](https://github.com/larksuite/cli/issues/2352) · [PR #2353](https://github.com/larksuite/cli/pull/2353) · focused, package, race, build and vet checks

---

### `02` · [`larksuite/oapi-sdk-python`](https://github.com/larksuite/oapi-sdk-python)

**Credential hygiene** · `Python` · **Under review**

Prevented credential-bearing WebSocket query values from appearing in lifecycle logs.

Evidence → [Issue #141](https://github.com/larksuite/oapi-sdk-python/issues/141) · [PR #150](https://github.com/larksuite/oapi-sdk-python/pull/150) · 15 focused and 658 configured tests

---

### `03` · [`obsidianmd/obsidian-help`](https://github.com/obsidianmd/obsidian-help)

**Documentation quality** · `Docs` · **Under review**

Corrected a contribution-workflow documentation typo.

Evidence → [PR #1127](https://github.com/obsidianmd/obsidian-help/pull/1127) · diff check
<!-- contributions:end -->

Open pull requests are shown as **Under review**. A project is described as a
merged contribution only after the upstream repository records the merge.

## Build loop

```text
DISCOVER → REPRODUCE → DEFINE THE BOUNDARY → PATCH → VERIFY → REVIEW
```

The public record is the portfolio: issues, diffs, tests, review discussions,
and accepted changes.
