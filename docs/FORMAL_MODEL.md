# Formal model and methodology

## 1. Finite substrate
Let physical fabric F=(V,E*,P) contain finite cells V, allowed routing edges E*, and physical constraints P. At instant t, configuration C_t=(E_t,f_t,s_t), E_t⊆E*, selects active routes, cell functions and state. The knowledge store K_t contains versioned validated compositions. A goal is G=(D,R,ε,B,T), input domain D, output relation R(x,y), permitted error ε (zero for exact integer/Boolean work), resource budget B and deadline T.

A candidate is admissible only when its outputs satisfy R for all specified inputs (or explicitly qualified statistical tests for approximate tasks), and routing, power, area, timing and isolation constraints are met. A finite held-out test is not a universal proof.

## 2. Optimizer
For admissible candidates minimize a context-dependent Pareto vector:
- expected execution latency L, energy E, occupied resources A,
- reconfiguration cost C_cfg, search/validation cost C_disc,
- reliability margin and deadline risk (hard constraints wherever specified).

Scalar scoring is optional: J = w_L L/L_ref + w_E E/E_ref + w_A A/A_ref + (C_cfg+C_disc)/N_cost, with costs normalized into compatible dimensionless units and N a projected number of future invocations. More precisely, if optimizing time alone, discovery pays off only for N·(L_old−L_new) > T_search+T_verify+T_cfg. For every new goal, reserve a finite exploration budget; stopping is a legitimate outcome.

Policy update: (C_{t+1},K_{t+1},π_{t+1}) = Φ(C_t,K_t,π_t,G_t, measurements), constrained by immutable physical invariants and accepted verification. π is a bounded proposal policy, not assumed to solve all problems.

## 3. First finite experiment
Two binary inputs; four assignments indexed i=a+2b. Each truth table is a four-bit integer. NAND(A,B) = ~(A & B) & 0b1111. The initial state contains only input truth tables. At each step generate all NAND pairs of available values (including repeated inputs); BFS searches sets of reachable truth tables, retaining a witness DAG. Stop when the target mask exists or the budget is exhausted. Semantic deduplication is sound for this limited reachability objective because future transitions depend only on available functions; not sufficient for physical routing/area objectives.

The XOR goal 0b0110 is a requirement, not a supplied network. Exact scalar replay of all four assignments verifies the discovered witness. The learned macro is introduced for a fresh XNOR target 0b1001, and warm versus cold searches are compared. Macro availability is seeded by prior experience, but the target graph is not preselected.

## 4. Evidence and metrics
- Exhaustive match for all specified assignments, explicit invalid-candidate rejection.
- Expanded states, generated transitions, abstract node count, expanded primitive instances.
- Repeat at larger bit widths, on held-out goals and against equally-budgeted non-learning search; include time and memory overhead. For FPGA use measured cycle counts, utilization, timing and device-calibrated power; distinguish estimates from measured energy.
- Compare against fixed CPU reference, externally configured fabric and adaptive fabric at equivalent resource/accuracy budget.
- Catalogue whether a result is model-only, RTL simulation, synthesized, FPGA-demonstrated or silicon-measured. No cross-level performance inference.

## 5. Future hypothesis and falsification
H1: peer-validated reusable graphs reduce search effort on held-out tasks, after accounting for knowledge creation and retrieval.
H2: adaptive fabric achieves a better cost/accuracy tradeoff on workloads with changing requirements, net of reconfiguration and discovery cost.
H3: a bounded on-fabric discovery controller can validate candidates and maintain safe operation independently of an active RISC-V controller.
Reject or narrow any claim when baselines, task diversity, reproducibility or resource costs fail the acceptance gates. P0 supports only a narrow example of H1; it tests no silicon claim.
