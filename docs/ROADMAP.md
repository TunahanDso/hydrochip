# Research roadmap — decision gates, not delivery promises

P0 reproducible · P1 partial · P2 simulation started. [Experiment boundary](../experiments/P1.md) · [2027 target register](COMPETITIONS.md).

| Window | Lead | Evidence and decision |
|---|---|---|
| Immediately, before 10 Jan | Research | Contact local CASS chapter and verify membership history, mentor and local selection. Skip if ineligible. |
| January | Embedded | P1/P2 placement parity, fault injection, immutable fallback. Start P5 requirement matrix in parallel, replace historical assumptions on release. |
| February to 15 March | Systems | P3 held-out comparisons for 2242 and paper track. Confirm AMD board and eligibility before registration cutoff. Prioritize official TEKNOFEST deadlines if earlier. |
| March to 15 June | Embedded | P4 post-route report and reproducible board demo if feasible. Freeze AMD submission before deadline. Maintain separate competition SoC tests. |
| After measurements | Research | Evaluate negative results and publication restrictions before paper submission. Gate P6 on host-independent verification. |

| Phase | Work | Definition of done |
| --- | --- | --- |
| P0 Foundation | Charter, finite goal discovery, exact replay, baseline and genome experiment | Reproducible tests, report and artifact (first experiment present) |
| P1 Fabric model | Typed graph IR, 2+ granularity, spatial topology, configurable cell/state/routing safety, resource map, reproducible workloads | Valid graphs map to a bounded grid; invalid connections rejected; exhaustive small-domain checks; cost model explicitly calibrated |
| P2 RTL and verification | SystemVerilog tiles, readback/config protocol, shadow regions, reset/rollback, cycle model, formal checks and Verilator/cocotb | Synthesis and simulation match reference; tests include configuration failure, timing, state transfer; no host-driven pretending to be autonomous |
| P3 Learn + reuse | Versioned persistent genomes, operation composition, search budgets, held-out benchmark and ablation | Compare cold/warm/hand-tuned baseline; charge search and configuration; show mixed results if appropriate |
| P4 FPGA | Device selection, mapping and routing, controlled on-chip configuration, metrics, isolated I/O | Real hardware demonstration; post-route timing/utilization; repeated cycle and energy measurements with methodology |
| P5 Competition SoC track | Pin IP version/license, memory/boot/bus/peripherals, hardware AI workload and scoreboard per confirmed annual rules | Required processor and full mandated functions pass official tests; standalone Hydrochip experiment separately reported |
| P6 Architecture autonomy | Fabric-side discovery/decision, RISC-V clock-gated independence, persistent experience, distributed allocation and bounded meta-learning | Autonomous experiment without host providing configs; recovery tests; fair task transfer benchmark |
| P7 ASIC feasibility | PDK/licensing, synthesis, STA, placement/routing, DRC/LVS, verification and power/thermal analysis | Verified signoff checklist and realistic PPA estimates, independent review before any tape-out |
| P8 Product exploration | Hydronom/HydroCard interface, real workloads, reliability, ecosystem and IP decisions | Non-safety-critical prototype verified before operational deployment |

## Competition branch (conditional)
2026 rules used a specified CV32E40P processor and prescribed microcontroller/AI tasks. 2027 rules must be downloaded and checked before freezing requirements. Do not infer eligibility from a RISC-V-compatible replacement or from a generic AI accelerator. Keep the mandated CPU unchanged; if the published rules permit it, map the required AI model to the fabric. Verify full inference against reference vectors, compare speed/resource metrics, implement exact peripherals/boot, and meet report/demo deadlines. If additional adaptive fabric is prohibited or cannot meet the tasks, build a distinct compliant competition variant or do not compete in that category. Track rule version/date, compliance matrix, risks, owners and evidence.

## Work packages, ownership suggestions
- CORE Research: literature review, formal objective/IR, experiment design, reproducibility.
- CORE Embedded: cell/route design, RTL, hardware test, resource/power characterization.
- CORE Systems: goal interface, compatibility and system testing.
- Project lead: architecture decision records, license/IP decision, competition liaison.
Owners are proposed, not assigned to people.

## Immediate next work
1. Freeze goal and genome schemas in versioned IR. Add persisted load/save and hash verification.
2. Expand benchmark beyond two-input functions: full adder (multi-output), 4-bit arithmetic, small dot product. Reject hardcoded solutions in search.
3. Add a spatial tile simulator and distinguish logical depth, routing, fanout, area and configuration costs.
4. Implement RTL for a primitive tile, routing mux, state cell and isolated config registers. CI lint, simulate, synthesize.
5. Build fair baselines and search policies (BFS, cost-aware beam search, evolutionary search); preregister budgets and held-out goals.
6. Add FPGA/Vivado or open tooling only after board and vendor flow are selected, then start compliance matrix for current official competition.
