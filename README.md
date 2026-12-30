# HYDROCHIP

**Goal-directed, self-reconfiguring computational architecture research**  
YTÜ CORE · Research inception · 30 December 2026

![Hydrochip conceptual architecture](assets/architecture.svg)

A processor that can discover *how* to compute, compose learned operations and reorganize its available hardware according to explicit goals, evidence and physical limits.

**Status:** P1 host discovery and initial P2 RTL simulation. No fabricated chip, FPGA implementation, RISC-V integration, autonomous silicon learning or measured hardware acceleration yet. The goal is an experimental architecture, not a claim to have invented reconfigurable computing.

## Foundations
- Goal specifications instead of prescribed instruction sequences.
- Multi-granular configurable fabric: fine logic, state/routing, configurable arithmetic/dataflow and emergent composite regions.
- Learned hierarchical operation library ("architecture genomes"), with versioned evidence.
- Experiment, verify, compare, retain, reuse; optimize total cost under hard correctness and safety constraints.
- RISC-V start-up/compatibility as a candidate path; keep the research fabric independent. For a competition implementation, preserve the required core unchanged and satisfy the entire current specification.

## [P1 · Two tasks on six slots](experiments/P1.md)

Full and half adders use five and three active slots. CI checks discovery, RTL simulation, rollback and generic synthesis. [2027 competition targets](docs/COMPETITIONS.md).

## Reproduce
Requires Python 3.10+; no packages.
```sh
python -m unittest discover -s tests -v
python -m sim.demo
python -m sim.export
python -m sim.fabric
```
See [measured P0 report](experiments/P0.md), [machine-readable results](experiments/results.json) and [discovery figure](assets/p0-discovery.svg). A generated [NAND netlist](experiments/generated/xor.v) and [witness diagram](assets/p0-xor-netlist.svg) derive directly from the verified search result (not yet compiled in an HDL tool). The simulator searches finite acyclic NAND networks given an exhaustive truth-table goal. It does not receive the solution network. A verified learned XOR macro is then offered for a new XNOR target. Search counts and abstract operation counts are not silicon power, latency or throughput.

## Research documents
- [Manifesto and architecture](docs/ARCHITECTURE.md)
- [Formal model and evaluation](docs/FORMAL_MODEL.md)
- [Roadmap, gates and competition track](docs/ROADMAP.md)
- [Prior art and research questions](docs/REFERENCES.md)
- [Maintainer / Claude handoff](CLAUDE.md)
- [Turkish overview](docs/TR.md)

Repository publication is not an open-source license grant. License and third-party IP policy require owner approval before external redistribution or IP integration.
