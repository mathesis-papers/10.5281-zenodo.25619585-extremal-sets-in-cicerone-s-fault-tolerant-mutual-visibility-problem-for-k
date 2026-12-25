# Extremal sets in Cicerone's fault-tolerant mutual-visibility problem for K(k+4,2)

**Authors:** Haobo Ma, Wenlin Zhang

For the mutual part of Cicerone's Problem 1 (arXiv:2612.20000v1, p. 26), we show by counting omitted pairs that the maximum size of a k-fault-tolerant mutual-visibility set in K(k+4,2) is binom(k+4,2)-k-7 for every integer k >= 60. Every maximum set omits all pairs through one point and four disjoint pairs among the other points. The key step forces a universal vertex in the graph of omitted pairs.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25619586](https://doi.org/10.5281/zenodo.25619586)
- Concept DOI: [https://doi.org/10.5281/zenodo.25619585](https://doi.org/10.5281/zenodo.25619585)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [cicerone-2026-kneser-plus-four-mutual](https://mathesis-omega-research.apps.chrono-ai.fun/papers/cicerone-2026-kneser-plus-four-mutual?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Extremal sets in Cicerone's fault-tolerant mutual-visibility problem for K(k+4,2). Mathesis, version 1. https://doi.org/10.5281/zenodo.25619586

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c2486bed77d3cf411c743e0a4b0cb3eb5abad0d3/D5/S3/Combinatorics/Graph/Kneser/FaultVisibilityFour.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
