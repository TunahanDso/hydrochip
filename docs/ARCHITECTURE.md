# Hydrochip architecture charter (v0.1)

## Research question
Can a finite physical computing substrate autonomously discover validated compositions and hardware organizations from declarative goals, retain reusable discoveries and improve future discovery under the same physical budget? The system is not assumed to be conscious or unconstrained. We investigate this rather than asserting novelty or superiority.

## Non-negotiable principles
1. Goals precede methods; the environment provides an executable relation, constraints and context, not a solution circuit.
2. Architecture is a mutable logical state on a bounded physical substrate.
3. Multi-granular discovery: primitive Boolean/state/routing cells; compound gates and functional units; configurable arithmetic/dataflow; independently allocated computation regions; discovery and coordination policies. Not literal moving wires or necessarily stacked silicon.
4. Compounds are first-class learned objects and can be composed again; persist task conditions, proof/test evidence, and costs.
5. Correctness and hardware safety precede performance; no uncontrolled modification of active critical outputs.
6. Explore only when prospective benefit exceeds cost or within designated research budgets.
7. Distributed exploration with bounded allocation and shared goals; no obligation to retain a permanently centralized computation authority.
8. RISC-V provides a bootstrap/compatibility interface rather than defining all internal computation. Preserve a minimal fixed recovery root and hardware invariants; a competition-specific unmodified core is a separate boundary.
9. Transfer experience across tasks/chips only after compatibility and correctness checks.
10. Report failures as findings; no fabricated benchmarking, no claims of completed silicon before measurement.

## Candidate physical fabric
- Fine grain: configurable truth tables or NAND-style primitives, switches, registers, bounded routing and readback. Explore alternative cell primitives before selecting an implementation.
- Medium grain: programmable word widths, operations, locally shared registers/SRAM and routing. Coarse blocks improve efficiency at the cost of fewer possible shapes.
- Coarse grain: composed dataflow graphs, partial reconfiguration regions, scheduling domains. Not a fixed GPU/NPU; a discovered compatible configuration may implement equivalent functionality.
- Physical fixed boundary: power, clocks/reset, configuration storage and arbitration, validated electrical routing rules, isolation, watchdog and known-good recovery. Never permit unsafe shorts, loops or multiple drivers.
- Interfaces: typed ports, clock domains and handshake protocols; formal clock-domain crossing and deadline checks are mandatory when introduced. Start synchronous, later measure hybrid event-driven operation.
- Local memory for active graphs; shared metadata and persistent, versioned genome store. Persistence is a goal, not a silicon feature today.

## Architectural transition
A region receives goal G, finds candidate C, checks resource compatibility, instantiates C in an isolated shadow region, validates it against a reference/specification and measures normalized cost. Only then may it atomically commit at a quiescent boundary, preserving required state and rollback. Independently protect active I/O. The system must not train on live safety-critical control loops.

## Bootstrap and RISC-V
P0 uses host Python solely to test the concept. P1 moves configuration into synthesizable RTL. P2 integrates the CV32E40P-compatible SoC boundary, first as a controller and eventually investigating autonomous fabric-side control. A later demonstrator may gate the core while a validated fabric task progresses independently; boot, reset and recovery remain externally enforceable. Never claim that CV32E40P is altered, or that private opcode experiments are compliant without verifying the applicable spec. Internal learned macro IDs are versioned and not standard RISC-V instructions.

## Genome record (research schema)
{id, version, target relation, input/output types, logical DAG, config mapping, resource requirements, timing/clock contract, verification evidence, workload context, cost vector, dependencies, compatibility fingerprint, provenance}. Canonicalize and hash; immutable versions; no execution of unverified imports. P0 stores a minimal verified two-input truth table and primitive graph in memory/results; hardware mapping and persistent reloading are later gates.

## Safety root versus self-modification
The policy may propose modifications to itself, but cannot remove the immutable authorization, watchdog, electrical and recovery invariants. The controller's self-improvement requires reproducible comparison against a held-out task set, bounded experimentation and independent acceptance checks. No assumption of unbounded intelligence, universal synthesis or guaranteed global optimization.

## Product boundaries
Hydrochip is processor architecture research (CORE Research + CORE Embedded). HydroCard is a board integration initiative; Hydronom is autonomy software. Future integration depends on verified interfaces and timing evidence; no current hardware integration is claimed.
