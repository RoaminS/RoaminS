<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/hero-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/hero-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-wide-dark.svg">
  <img src="assets/hero-wide-light.svg" width="100%" alt="Romain Kocupyr. Formal mathematics, quantum information, verified AI. Animated figure: the 240 roots of E8 in the Coxeter plane, beside the Lean theorem tau8, C.card ≤ 240.">
</picture>

Independent AI developer in Aix-en-Provence, France. I write machine-checked Lean 4 proofs for open problems and systems code. I also build AI products for problems I have run into myself.

**Open to Research Engineer / MTS and applied AI roles, fellowships and research collaborations** · [ORCID](https://orcid.org/0009-0004-3798-8232)

- **13 formalizations on the [Palomar Registry](https://palomar-registry.org/)**: `trust: high`, Lean 4.36.0, 0 `sorry`, 0 custom axioms, verified in a sandbox with `lake comparator` / Bubblewrap (`con-ron` and `nanoda`)
- **[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures)**: 3 merged PRs, two of which settle conjectures listed as open, and 2 under review
  - **Merged**: [#11733](https://github.com/google-deepmind/formal-conjectures/pull/11733) (`open → solved`, Frankl–Wang maximum diversity), [#11915](https://github.com/google-deepmind/formal-conjectures/pull/11915) (`open → disproved`, Davidson's Conjecture 4.3), [#10584](https://github.com/google-deepmind/formal-conjectures/pull/10584) (SGA 3, finite locally free group schemes)
  - **Under review**: [#11042](https://github.com/google-deepmind/formal-conjectures/pull/11042) (Erdős Problem 142), [#10976](https://github.com/google-deepmind/formal-conjectures/pull/10976) (Open Quantum Problem 15)
- **Verified code and language semantics**: Lean 4 proofs for unmodified Rust `adler2` v2.0.1 (MIR via Charon/Aeneas and AArch64 machine code via `asm-verify`) alongside C11, Rust and SSA operational semantics

## Products

### [Arborist AI](https://arborist-ai.fr)

A price for tree work from a few photos. Live at [arborist-ai.fr](https://arborist-ai.fr).

- **The problem**: running my own tree-care company, I saw that a quote usually meant a site visit, even for a simple job.
- **What I built**: the customer sends 1 to 5 photos, with no account needed, and sees an estimate in about two minutes. They can book a slot online from the live Google Calendar, and a climber confirms the price before any work starts.
- **How it works**: a vision model reads the photos under rules drawn from my trade, such as crew size, trunk diameter, site access and when a tree is too damaged to save. It returns a fixed schema, with fallback models if the first is unavailable. Built with React, TypeScript, Express and Gemini.
- **My role**: all of it, from the customer need and the pricing logic to the code, the launch and local SEO.

### [Memory OS AI](https://memory-os-ai.dev)

One local memory shared by your AI assistants. Open source, in alpha: [website](https://memory-os-ai.dev) · [code](https://github.com/RoaminS/Memory-os-ai) · [PyPI](https://pypi.org/project/memory-os-ai/)

- **The problem**: a decision made in Claude Code is unknown to Codex or Cursor, so every handoff starts with explaining the project again.
- **What I built**: a local MCP server they all call. Each session opens with a brief of at most 1,500 tokens: decisions in force, open tasks and the next action.
- **How it works**: dated facts and tasks in SQLite, with a full history of corrections. Two assistants cannot silently overwrite each other's task, and anything that looks like a secret is refused before it is written. The server never calls an LLM.
- **Where it runs**: macOS on Apple Silicon, Ubuntu 24.04 and Windows. One command previews every change, then installs and configures the assistants it finds.

## Research

### Verified code

**[AArch64 machine-code verification of Rust `adler2` v2.0.1](https://github.com/RoaminS/adler2-asm-verify-aarch64-lean4)**<br>
Lean 4.37.0 proof (zero Mathlib) of the 740 B + 20 B scalar AArch64 object compiled from unmodified `oyvindln/adler2` (`rustc 1.98.1` / `LLVM 22.1.8`) using DeepMind's `asm-verify`: Barrett reduction, magic division, `AbiCallOk` memory safety and RFC 1950 equivalence.<br>
<sub>5 theorems · 0 `sorry` · standard axioms only (`code-verification` v0.6.0 / `asm-verify` v0.96.3) · [Zenodo](https://doi.org/10.5281/zenodo.25813904)</sub>

**[Source-level verification of Rust `adler2` v2.0.1 via Aeneas](https://github.com/RoaminS/adler2-aeneas-verified-lean4)**<br>
Lean 4.38.0-rc2 proof directly on Charon + Aeneas extraction of unmodified `oyvindln/adler2` (`#![forbid(unsafe_code)]`, `#![no_std]`): panic- and overflow-freedom, RFC 1950 equivalence, streaming homomorphism and sharpness of `NMAX = 5552`.<br>
<sub>5 theorems · 0 `sorry` · 1,024 debug + release native Rust differential checks · [Zenodo](https://doi.org/10.5281/zenodo.25813923)</sub>

### Combinatorics

**[Maximum diversity of intersecting families, Frankl–Wang conjecture](https://github.com/RoaminS/max-diversity-lean4)**<br>
Unconditional Lean 4 proof for all k ≥ 2 and n > 4k (`open → solved` on `formal-conjectures`, 180 modules, 17.8k lines).<br>
<sub>Palomar [000012](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000012&version=1) · [Paper](https://hexagonmath.org/2612.07135v1) · [Zenodo](https://doi.org/10.5281/zenodo.25596215) · [DeepMind PR #11733](https://github.com/google-deepmind/formal-conjectures/pull/11733) (merged)</sub>

**[Monomial Cayley graphs, Davidson's Conjecture 4.3](https://github.com/RoaminS/monomial-cayley-disproof-lean4)**<br>
Lean 4 disproof: an algebraic non-integer α with |α| = 1 whose monomial Cayley graph is not 3-colorable (`open → disproved` on `formal-conjectures`, 6,404-node certificate).<br>
<sub>Palomar [000121 (Dec 25)](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000121&version=1) · [Paper](https://hexagonmath.org/2612.07903v1) · [Zenodo](https://doi.org/10.5281/zenodo.25637395) · [DeepMind PR #11915](https://github.com/google-deepmind/formal-conjectures/pull/11915) (merged)</sub>

**[Permutation avoidance game, Ulfarsson's Conjecture 2.9](https://github.com/RoaminS/perm-avoidance-game-lean4)**<br>
For every pattern length k ≥ 3, the reverse strategy wins for the second player once n ≥ (k + 1)⁴ + 1. Independent formalization: earlier Lean proofs were given by [kamyururi](https://github.com/OurGoldbachProofs/permutation-avoidance-game) (Goldbach project, 16 December 2026) and S. Brown ([Palomar 000073](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000073&version=1)).<br>
<sub>Palomar [000213](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000213&version=1) · [Zenodo](https://doi.org/10.5281/zenodo.25641410)</sub>

**[Written on the Wall II, Graph Conjecture 392e](https://github.com/RoaminS/wowii-conjecture392e-disproof-lean4)**<br>
Lean 4 disproof with a connected graph on 14 vertices and 20 edges. Not the first counterexample: the WOWII register closed the conjecture with Y. Dobzinski's family, submitted on 28 November and reviewed on 14 December 2026, and earlier Lean disproofs are public.<br>
<sub>Palomar [000237](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000237&version=1) · [Zenodo](https://doi.org/10.5281/zenodo.25641412)</sub>

### Quantum information

**[Separability from spectrum, Open Quantum Problem 15](https://github.com/RoaminS/oqp15-separability-spectrum-lean4)**<br>
14 matrix-level theorems, extended by [universal bounds](https://github.com/RoaminS/oqp15-universal-bounds-lean4) (10 theorems) and [Suite v3](https://github.com/RoaminS/oqp15-suite-v3-lean4) (10 theorems).<br>
<sub>Palomar [000121 (Dec 19)](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000121&version=1), [000028](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000028&version=1), [000322](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000322&version=1) · Papers [v1](https://hexagonmath.org/2612.02322v2), [v2](https://hexagonmath.org/2612.06001) · Zenodo [v1](https://doi.org/10.5281/zenodo.25416336), [v2](https://doi.org/10.5281/zenodo.25519995), [v3](https://doi.org/10.5281/zenodo.25637860)</sub>

**[AME states, Open Quantum Problem 35](https://github.com/RoaminS/oqp35-universal-bounds-lean4)**<br>
10 universal bounds on support, purity and Schmidt rank.<br>
<sub>Palomar [000157](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000157&version=1) · [Zenodo](https://doi.org/10.5281/zenodo.25543693)</sub>

**[BMV lower bound, Open Quantum Problem 40](https://github.com/RoaminS/oqp40-bmv-lower-lean4)**<br>
Power Golden–Thompson inequality and refined BMV infinite slices.<br>
<sub>Palomar [000067](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000067&version=1) · [Zenodo](https://doi.org/10.5281/zenodo.25555482)</sub>

**[Quantum error correction, Grassl bounds](https://github.com/RoaminS/qec-grassl-bounds-lean4)**<br>
1,355 certified upper bounds for binary stabilizer codes, n ≤ 256.<br>
<sub>Palomar [000030](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000030&version=1) · [Paper](https://hexagonmath.org/2612.05431v1) · [Zenodo](https://doi.org/10.5281/zenodo.25249416)</sub>

### Number theory and algebra

**[Erdős Problem 142](https://github.com/RoaminS/erdos142-kelley-meka-lean4)**<br>
A quasi-polynomial bound by iterative re-sifting (γ = 1/7), giving r₃(N) = o(N / log N).<br>
<sub>Palomar [000128](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000128&version=1) · [Paper](https://hexagonmath.org/2612.02580v2) · [Zenodo](https://doi.org/10.5281/zenodo.25477070)</sub>

**[Exponents of finite group schemes, SGA 3](https://github.com/RoaminS/sga3-group-scheme-exponent-lean4)**<br>
Universal killing exponents for finite locally free group schemes.<br>
<sub>Palomar [000040](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000040&version=2) · [Paper](https://hexagonmath.org/2612.05430v1) · [Zenodo](https://doi.org/10.5281/zenodo.25247516)</sub>

### Machine learning

**[PRH-JEPA-Extended](https://github.com/RoaminS/prh-jepa-extended-lean4)**<br>
12 theorems on representation alignment and Stiefel geometry, with a [reproducible PyTorch benchmark](https://github.com/RoaminS/prh-jepa-stiefel-bench).<br>
<sub>Palomar [000238](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000238&version=1) · [Preprint](https://doi.org/10.5281/zenodo.25486988) · [Benchmark DOI](https://doi.org/10.5281/zenodo.25527387) · HAL `hal-05918669v1`</sub>

<details>
<summary><b>More verified repositories</b></summary>

| Area | Repositories |
|---|---|
| Language semantics and systems | [C11 block provenance](https://github.com/RoaminS/c11-provenance-semantics-lean4) · [Rust Tree Borrows](https://github.com/RoaminS/rust-tree-borrows-mir-lean4) · [Wire & crypto primitives](https://github.com/RoaminS/verified-wire-crypto-lean4) · [SSA refinement & RegVM](https://github.com/RoaminS/verified-ssa-refinement-lean4) |
| Quantum | [Magic-state distillation](https://github.com/RoaminS/magic-state-distillation-lean4) · [Qudit codes](https://github.com/RoaminS/qudit-qec-bounds-lean4) · [Bell inequalities](https://github.com/RoaminS/bell-npa-sos-lean4) |
| Combinatorics and codes | [r_k(N) structure](https://github.com/RoaminS/erdos142-rk-bounds-lean4) · [Kissing numbers](https://github.com/RoaminS/spherical-kissing-lean4) · [Linear codes](https://github.com/RoaminS/bklc-grassl-bounds-lean4) · [Constant-weight codes](https://github.com/RoaminS/brouwer-cw-bounds-lean4) · [Terwilliger SDP](https://github.com/RoaminS/brouwer-terwilliger-sdp-lean4) · [Cographs](https://github.com/RoaminS/wowii-conjecture137-cograph-lean4) |
| Learning and statistics | [World-model JEPA](https://github.com/RoaminS/world-model-jepa-lean4) · [Pair-free Stiefel](https://github.com/RoaminS/pairfree-stiefel-lean4) · [KV-cache quantization](https://github.com/RoaminS/kv-quant-attention-lean4) · [Adaptive privacy filters](https://github.com/RoaminS/adaptive-dp-filters-lean4) · [Privacy threshold](https://github.com/RoaminS/dp-filter-threshold-lean4) · [Shift-robust FDR](https://github.com/RoaminS/shiftsafe-fdr-lean4) · [E-values](https://github.com/RoaminS/certified-evalues-ebh-lean4) |
| Medicine and biology | [Adaptive oncology](https://github.com/RoaminS/adaptive-oncology-lean4) · [Insulin control](https://github.com/RoaminS/safe-glycemia-cbf-lean4) · [Radiotherapy](https://github.com/RoaminS/radiotherapy-imrt-duality-lean4) · [Survival prediction](https://github.com/RoaminS/conformal-survival-abstention-lean4) · [Antimicrobial rotation](https://github.com/RoaminS/amr-collateral-cycles-lean4) · [Group testing](https://github.com/RoaminS/group-testing-plate96-lean4) · [DNA barcodes](https://github.com/RoaminS/dna-barcodes-n7-n10-lean4) · [DNA deletion codes](https://github.com/RoaminS/dna-deletion-codes-lean4) |

</details>

## How I work

I work with multiple agents and multiple LLMs. Every proof is checked by Lean.

## Contact

I'm looking for work in AI for mathematics, formal verification, representation learning and quantum error correction, and in applied AI: taking a business need through to a working integration. Open an issue on any repository, or find me through [ORCID](https://orcid.org/0009-0004-3798-8232).

<sub>The banner is computed from the E8 root system by [`tools/make_hero.py`](tools/make_hero.py). Its theorem is proved in [spherical-kissing-lean4](https://github.com/RoaminS/spherical-kissing-lean4).</sub>
