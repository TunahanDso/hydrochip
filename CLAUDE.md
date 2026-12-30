# Hydrochip maintainer handoff

Read README, docs/ARCHITECTURE.md, docs/FORMAL_MODEL.md, docs/ROADMAP.md, experiments/P0.md first. User's settled intent: multi-granular physical fabric, declarative goals rather than prescribed algorithms, learned compounds, independent discovery with safety invariants and persistent evidence. RISC-V is a bootstrap/compatibility candidate, not the permanent organizing principle; competition branch must preserve the specific mandated core and all obligations.

Current validated scope: finite two-input Boolean semantic search; host Python, not RTL. Run:
- python -m unittest discover -s tests -v
- python -m sim.demo > /tmp/p0.json && diff -u experiments/results.json /tmp/p0.json
- python -m sim.export (reproduces generated witness Verilog and SVG; not compiled yet)

Do not turn this into a generic AI chatbot, a fixed mode-switching accelerator or a CPU with prewritten solutions. Do not claim autonomous hardware when configurations are selected by a host. Keep experiment inputs as specifications, not algorithm recipes. Maintain explicit evidence levels, compare fair resource budgets, count reconfiguration/learning cost, do not hide failed experiments.

Next iteration: P1 typed graph IR, serializable verified genome store, spatial resource model with bounded routing, a multi-output full-adder truth-table synthesis target; preserve P0 regression. Then implement synthesizable SystemVerilog experimental tile and testbench. Maintain ADRs with evidence; use a branch and test before merge. No third-party source imports or licensing changes until the owner confirms licensing/IP policy. Verify current TEKNOFEST rulebook before claims. Coordinate with other agents/persons working on repos; never overwrite unrelated commits.

Proposed structure: sim/ model; tests/ verification; experiments/ reports and data; docs/ decisions; rtl/ after P2; firmware/ after interface freeze; fpga/ after board selection.
