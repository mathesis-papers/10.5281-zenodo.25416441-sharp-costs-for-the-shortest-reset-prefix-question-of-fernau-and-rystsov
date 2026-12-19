# Sharp costs for the shortest reset prefix question of Fernau and Rystsov

**Authors:** Haobo Ma, Wenlin Zhang

We answer the shortest reset prefix question of Fernau and Rystsov (arXiv:2611.09136v1, §7, p. 19, fourth bullet) negatively by exhibiting a product whose unique shortest reset begins with neither factor’s shortest reset. Extending their threshold result (Proposition 24, p. 10), we characterize both optimal completion costs jointly over a binary alphabet. For factor thresholds r,s the better order can lose exactly max{0,min(r,s)−1} letters in the worst case. The same costs occur for homing in reduced Mealy machines.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25416442](https://doi.org/10.5281/zenodo.25416442)
- Concept DOI: [https://doi.org/10.5281/zenodo.25416441](https://doi.org/10.5281/zenodo.25416441)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [fernau-rystsov-2026-shortest-reset-prefix](https://mathesis-omega-research.apps.chrono-ai.fun/papers/fernau-rystsov-2026-shortest-reset-prefix?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp costs for the shortest reset prefix question of Fernau and Rystsov. Mathesis, version 2. https://doi.org/10.5281/zenodo.25416442

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3082d5c8b569198f53df01cbda59d1ec76735cf2/D5/S0/Automata/FernauRystsovShortestResetPrefix.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3082d5c8b569198f53df01cbda59d1ec76735cf2/D5/S0/Automata/FernauRystsovShortestResetPrefix.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3082d5c8b569198f53df01cbda59d1ec76735cf2/D5/S0/Automata/FernauRystsovShortestResetPrefix.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3082d5c8b569198f53df01cbda59d1ec76735cf2/D5/S0/Automata/FernauRystsovShortestResetPrefix.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3082d5c8b569198f53df01cbda59d1ec76735cf2/D5/S0/Automata/FernauRystsovShortestResetPrefix.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3082d5c8b569198f53df01cbda59d1ec76735cf2/D5/S0/Automata/FernauRystsovShortestResetPrefix.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
