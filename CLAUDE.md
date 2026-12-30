# Hydrochip maintainer handoff

Read README, docs/ARCHITECTURE.md, docs/FORMAL_MODEL.md, docs/ROADMAP.md, experiments/P0.md first. User's settled intent: multi-granular physical fabric, declarative goals rather than prescribed algorithms, learned compounds, independent discovery with safety invariants and persistent evidence. RISC-V is a bootstrap/compatibility candidate, not the permanent organizing principle; competition branch must preserve the specific mandated core and all obligations.

Current validated scope: P0 and [P1](experiments/P1.md) host discovery, P2 logical RTL prototype. Run:
- python -m unittest discover -s tests -v
- python -m sim.demo > /tmp/p0.json && diff -u experiments/results.json /tmp/p0.json
- python -m sim.export (reproduces generated witness Verilog and SVG; not compiled yet)

Do not turn this into a generic AI chatbot, a fixed mode-switching accelerator or a CPU with prewritten solutions. Do not claim autonomous hardware when configurations are selected by a host. Keep experiment inputs as specifications, not algorithm recipes. Maintain explicit evidence levels, compare fair resource budgets, count reconfiguration/learning cost, do not hide failed experiments.

Next iteration: match RTL routes to physical placement, test malformed configurations, add readback and a held-out budget comparison. Run python -m sim.fabric and the verification workflow. Track docs/COMPETITIONS.md in parallel. Maintain ADRs with evidence; use a branch and test before merge. No third-party source imports or licensing changes until the owner confirms licensing/IP policy. Verify current TEKNOFEST rulebook before claims. Coordinate with other agents/persons working on repos; never overwrite unrelated commits.

Proposed structure: sim/ model; tests/ verification; experiments/ reports and data; docs/ decisions; rtl/ logical prototype; firmware/ after interface freeze; fpga/ after board selection.
