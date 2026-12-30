---
title: AgencyDomains — Canonical manifesto for agents
edition: Second edition · v2.1 · December 2026
canonical_source: libro-agency_domains-v2.1 (human book, Spanish)
license: GFDL v1.3
audience: agents that must reason within the framework
status: v2.1 — second edition; references stable since v1.0
---

# AgencyDomains — Canonical manifesto for agents

> Structured extract of the **v2.1 (second edition)** edition of the book *AgencyDomains: Agentive Architecture*. This document condenses the canonical vocabulary, the formal constructs, and the required properties. The human edition of the book additionally carries motivation, industry data, extended examples, and derivations — all of that lives outside this document.

> This canon contains the **structure and the vocabulary** of the Agentive World: definitions, primitives, required properties, canonical separations. **It does not contain methods to implement or operational catalogs** — those live in complementary bodies. The public reference implementation is **AgencyDomains.org**, materialized in **Vergis**, designed so that any developer or student can download it, read it, run it, and learn how the canon translates into living systems. Other implementers (commercial products, proprietary codices) offer their own complementary bodies over the same canonical structure.

## How to use this document

- **It is canonical context**, not an executive summary. Every definition and property matters for reasoning within the framework.
- **Series**: this is Book IV of the Agentive World Trilogy, in five parts: four books and a reference implementation — I *The Death of Software as We Know It* (the starting point) · II *The Real-Time Organization* (the destination) · III *AURA* (the route) · IV **AgencyDomains** (the vehicle) · A *Vergis*, the reference implementation (the keys; code). Each book has its own manifest. Shared terms (the Nadella Line, agentive, real-time organization, wingman, entia, pair, shadow, Cognitive Resources, remit, Trust Infrastructure) keep the definition of their owning book, per the ownership map of the unified manifest.
- **A mirror of v2.1** — the current edition of the book. If this document contradicts the human book, the human book wins.
- **Mandatory vocabulary**: terms in `code` and **bold** are canonical. Do not substitute synonyms. From the series: **entia** (short form of *AI entity*; plural *entias*; adjective **entic**), **people and entias**, **Cognitive Resources** (Human Resources plus **Entic Resources**), **pair**, and **shadow**. *Entic* is the adjective of *entia* ("the human and the entic"). It is not a clipping of *agentic* nor a synonym of *agentive*. **Chatbot**, **agent**, and **entia** are three classes; **assistant** and **wingman** are roles, not classes.
- **MUST/SHOULD conventions**: the spec uses those verbs in the RFC 2119 sense. What the book labels as a recommendation, advice, or the judgment of the writer carries that same label here and is not a conformance requirement.
- **v2.1 status**: the book is published in its second edition (December 2026), coordinated with that of the other three books of the series; the first was v1.0 (August 2026), with revisions up to v1.2.1 (October). Terms, structures, and numbering are stable since v1.0: any change is announced in the book's `CHANGELOG.md`.
- **Changes v2.1 vs v2.0**: the distinction "Assistant vs Autonomous Agent" becomes **chatbot, agent, and entia** (§7): three classes, each adding something to the one before; there are no modes, and **assistant** is a role. In come **entia** (short form of *AI entity*), **unattached agent**, **chatbot**, **copilot**, **pair**, **shadow**, **Cognitive Resources** (where v2.0 said "agentive resources"), and **Entic Resources**. Four scales say what they measure: the table of proportions measures how much work runs on request and how much on initiative, not who decides; a Botlet's phase is decided by what it still has to incorporate, and its proportions are illustrative; in the value chain, the Substrate provider's coverage is narrow and depth has a four-value test; in CRUDLEX, the example for SAFE is an action that can be undone (pausing a workflow). What is opinion is labeled as a recommendation. ES/EN invariant.
- **Changes v2.0 vs v1.2.1**: the canon gains the **ninth primitive, Remit** (§7): what an agent may decide by delegation, with its origin in whoever governs the organization, a chain between agents, monotonicity ("nobody delegates more than they received"), withdrawal, and who answers to whom (each link to whoever delegated to it; today, before third parties, the organization and through it people; delegating does not discharge whoever delegates); only an **AI entity** receives one, the inhabitant agent with an identity of its own, persistent state, and a history; above an agent is whoever delegated to it; the record keeps the chain. **Delegation between agents of the same AgencyDomain** is named. Series vocabulary: **online / real-time organization**, *The Real-Time Organization*, **wingman**, **AI entity**, **agentive resources**, **digital twin of the physical world**, the **Factory**, and the organization's **proprietary codex**. Invariant across ES/EN.
- **Changes v1.2.1 vs v1.2**: it is made explicit, with a callout in Ch 5 §2, that **Botlets belong to the agent** — its muscle memory, made by the agent that serves the flow and not by someone else for the agent to use; a catalog of others' proto-Botlets is a starting point the agent adopts and makes its own. Invariant across ES/EN.
- **Changes v1.2 vs v1.1**: manifestation has **four families by direction of the effect** — **information** (from the Let to the human: it represents) · **capture** (from the world to the Let: it records something that was not in the system before) · **action** (from the Let to a system: it changes, and the Let closes the loop) · **decision** (it resolves) —, with the membership test *what was in the system before and after the Let?*; an interactive Let composes information and capture ("communication" is not a primitive). **Daftar** enters Ch 9 as Vergis's second proto-Botlet and the reference proto-Botlet of capture (Vergis 0.27.0). Invariant across ES/EN.
- **Changes v1.1 vs v1.0**: the canon gains **the three Botlet tests** — minion (does it execute, or is it applied?) · specialty (`RISC` versus `CISC`: one specialty per unit) · life (life cycle, or only a version?) — as the identity test of the primitive (Ch 5 §2, glossary). They confirm "one Botlet per `PI`" and settle that Mira is the proto-Botlet, not the Botlet. No structural changes.
- **Changes v0.7 vs v0.6**: the genus of the packaged pieces of Layer 3 receives a **proper name: Let (plural Lets)** — derived from the family's own `-let` suffix; normed vocabulary at the rank of Botler, not a ninth primitive; "packaged unit of Layer 3" remains as the descriptive definition. Canonical relation: **`1 Process = 1 Botler + N Lets`**. Invariant across ES/EN. Resolves the overload of "unit" (collision with "minimal unit of deployment").
- **Changes v0.6 vs v0.5**: the **Agentlet** is incorporated as the **eighth canonical primitive** — the Botlet's sibling unit whose body invokes **bounded inference**; the home of the task recurrent in form but interpretive in every instance (Chapter 5 §7). With it: the **unit** genus (`1 Process = 1 Botler + N units`; the Botler hosts Botlets and Agentlets with one more control point in the handle — `cognition_call`); the **Agent** umbrella grows to three members (Assistant · Autonomous Agent · Agentlet; **the Agent has an agenda, the Agentlet has a charter**, with a three-question border test); the bidirectional **smuggling rule** (inference in the body → Agentlet; deterministic body → Botlet); the **proto-Agentlet** in the derivation chain and the catalogs; **maturity semantics of its own** (spec stabilization and decreasing escalation rate — no convergence to determinism; offline only with a declared edge model); the **three-rung economics** (Botlet ~0 · bounded Agentlet · full Cognition); and the **Validation pillar with a seat in Layer 3** over the bounded inference.
- **Changes v0.5 vs v0.4**: a full editorial pass over the trilogy — the **Botlet generations** `G1`/`G2`/`G3` are formalized in Chapter 5 §2 (the Epilogue keeps the background essay without normative weight); the **Information Product** gains its canonical home as a normed term of the Botlet spec (multi-view, drill-through, and their MUSTs); **Capability doctrine restored** — locality (cloud/edge/hybrid) and regulatory certification are predicated of the **Connector** (ESC/POS-Printer, Cash-Drawer, Pinpad, and DTE-SII reclassified) and the **regulated Capability** carries the normative knowledge; the **Botler** is no longer called a primitive (a normed construct of the Botlet spec; the canon remains seven); Chapters 2 ↔ 7 de-duplicated and Chapter 4 slimmed in favor of Chapter 5; the Chapter 6 actor table aligned with its text and "Comprehensive platform" corrected in the glossary; **foundational rescue** from the original document *The Nadella Line* (Nadella's full quote with its CRUD mechanics and its two phases, the spectrum with its extreme pole, counter-arguments with the canon's answers, the historical precedents of coexistence in Chapter 2, the SaaS monetization crisis in Chapter 6); the "The trilogy" micro-section with AURA's five specifications; **Dominion** adopted by the Epilogue; Wingtraining, SME, and RLS defined in the glossary.
- **Changes v0.4 vs v0.3**: canonical extensions that emerged while building the reference implementation and real projects — **Vergis** (public reference implementation, AGPL, AgencyDomains.org) with the naming scheme Vergis · Botler · Mira; the **proto-Botlet** added to the cast of primitives (tempered · platform) and the **derivation chain** use-cases → Botlets → proto-Botlets; **Botlet generations** G1/G2/G3 with the reconciliation of two axes; **manifestation** and **temporality** (`discrete`/`continuous`) as Botlet attributes; **generic Botler** (no per-domain subtypes; validates by orchestrating; Layer 2 ↔ Layer 3 interface via `MCP`; source code vs spec; one Botlet per `PI`); correction of the "internal A2A" misnomer (`A2A` reserved for the relation between AgencyDomains); `Capability` reserved for the cognitive know-how of Layer 2, with **Connector** (Layer 4), **Template** (Layer 1), **feature**, and **Capability portability**; **declared bounded interaction** (embedded Facet) and **multi-view `PI` with drill-through**; **declarative quality contract** in Trust Infrastructure.
- **Changes v0.3 vs v0.2**: the agent's three times (Preparation · Attention · Engineering), composition of Layer 1 (shell · view · operation), and the Facet as Layer 1's atomic primitive.
- **Changes v0.2 vs v0.1**: the main title *AgencyDomains* + ten extensions (Botlet maturity, distributed Layer 3, portability, seed/emergent, certification in the Capability, Capability locality, GUI on-the-fly, operational continuity, parallel topology, title).

---

## 1 · Panoramic view

```
                    THE PARADIGM
                          │
                          ▼
              ┌─────────────────────────┐
              │                         │
      The Nadella Line          The Agentive World
      (the question)            (the consequences)
                          │
                          ▼
                THE AGENTIVE ARCHITECTURE
                          │
          ┌───────────────┼───────────────┐
          │               │               │
     4 layers         Trust Infra      Agent First
     (parallel        cross-cutting    (governing principle)
     topology)
                          │
                          ▼
                   THE PRIMITIVES
                          │
   ┌──────────┬───────────┼───────────┬──────────┬────────────┐
AgencyDomain Botlet    Capability   Trust    Chatbot,      Remit
+ proto-     + Agentlet (Layer 2 ·   Infra    agent, and    (delegation
Botlet       (Lets:     Connector ·           entia         in a chain)
(pre-forged) manifest./ Template)             + Facet
             tempor.)
                          │
                          ▼
                   THE MARKET POSITIONING
                   (AI value chain · 11 × 4)
                          │
                          ▼
                   THE APPLICATIONS
                   (Real-time knowledge ·
                    Varnished Kimball · conversational BI)
                          │
                          ▼
                   THE OPERATION
                   (Trust Infra operationalized ·
                    policies · CRUDLEX · log ·
                    operational continuity)
```

**The nine canonical primitives**: **AgencyDomain** · **Botlet** · **proto-Botlet** · **Agentlet** · **Capability** · **Trust Infrastructure** (cross-cutting axis) · **Chatbot, agent, and entia** · **Facet** · **Remit**. The **proto-Botlet** is the pre-forged piece the agent configures to instantiate a Botlet; the **Agentlet** is the Botlet's sibling unit with bounded inference; the **Facet** is the atomic primitive of Layer 1; **Remit** is what an entia may decide by delegation.

> **Numbering note**: when the canon labels the Facet as the *sixth primitive*, the proto-Botlet as the *seventh primitive*, the Agentlet as the *eighth primitive* and Remit as the *ninth primitive*, the ordinal indicates the **order of incorporation into the canon** (Facet in v0.3, proto-Botlet in v0.4, Agentlet in v0.6, Remit in v2.0), **not** the position in this list.

**Pre-agentive layer (BCA)**: cartography of the state *prior* to crossing the Nadella Line. Three layers (Presentation · Business Logic · Domain), seven structural separations (the seventh, canonical: Procedural / Agentic), with explicit mapping of how each cell migrates into the Agentive World.

**Reference implementation**: **Vergis** — the public reference implementation of AgencyDomains (AGPL, AgencyDomains.org), category **Meta-Cognitive Platform**. It materializes the canon in an executable runtime.

---

## 2 · The paradigm — the Nadella Line

### The dividing question

> *Does the human open applications to do their work?*

Origin of the name: Satya Nadella on the BG2 podcast (December 2024) — *"The notion that business applications exist — that's probably where it all collapses, in the era of agents."*

### Two worlds

```
◄──── Agentic World ────┤├──── Agentive World ────►
Apps complemented          Apps collapse
by copilots                Conversation with agents
Incremental evolution      Apps stay for a while
                           as invisible backend
                           Fundamental transformation
```

- **Agentic** — agents are complementary tools that extend existing applications. Humans keep opening applications. Traditional interfaces persist; agents enhance them.
- **Agentive (Agentive World)** — agents as the sole interface. Applications collapse. The human stops opening applications; they converse with agents that have access to systems and data.

Three terms are defined by where the agent works: inside the application the person operates, alongside the applications, or in place of them.

| Term | What is it? |
|---|---|
| **Copilot** | The agent that assists the manipulation a person performs in an application |
| **Agentic** | The autonomous behavior of agents that coexist with the interfaces of applications |
| **Agentive** | The autonomous behavior of agents that replace the applications and become the interface themselves |

### Online organization vs Real-time organization

- **Online organization** — data current to the second, dashboards up to date, but it **depends on people** to look, interpret, and decide.
- **Real-time organization** — it **detects, interprets, decides, and acts** continuously and autonomously, within the remit those who govern it set for its agents. The product of crossing the Nadella Line. It is the mark *The Real-Time Organization* portrays; *AURA* calls its full form the summit.

Between the two there are intermediate states, which remain on the "online" side as long as the decision depends on the person.

The full cycle (**Perceive → Interpret → Decide → Act → Learn**) happens in two places: in people and in **AI entities**, the **entias**, which are agents with an identity of their own and a history (§7). An unattached agent, with no identity or history of its own, lacks one step: it also learns, although what it learns stays in its tool and in its model, but it is not assigned a decision.

*Recommendation of the series (AURA, "The Mountain"):* start with a **pair** —a person and her wingman, the entia that works with her— in which, on the first day, perceiving and acting pass to the entia and interpreting and deciding stay with the person; that over the months the entia interpret and recommend, and that in the last stretch specific decisions pass to it, one by one.

### Three axes of deep change

Crossing the Nadella Line changes **six dimensions** of operation simultaneously (human-information relationship, nature of data, roles of human work, economics of information, governance, operating model). None changes in isolation. Those six dimensions group into **three axes**:

1. **Human-information relationship + roles of human work.**
2. **Data + operating model.**
3. **Governance + economics of information.**

The three are interdependent: advancing in one alone without the others produces **successful pilots but no real transformation**. The crossing is systemic or it is not.

*Recommendations of the series on roles (AURA, "The Mountain"):* that the person decide each case at the outset, stop executing, and rise above the loop as she delegates decisions; and that the handover of a **coordination** not be gradual: that the entias coordinate in parallel and without commanding, that a body distinct from those who coordinate compare, and that the day on which it passes whole be decided by whoever gave the mandate, not by those who coordinate (§7 · Remit). The function the series names to answer for whether each entia knows how to do its work is **Entic Resources**, which together with Human Resources forms **Cognitive Resources** (§12).

### Evolutionary coexistence

The proportion between the work that runs on request (that of the **chatbot**, which responds when asked) and the work that runs on initiative (that of the **agent**, which acts on its own) shifts as the organization matures. By way of illustration:

```
Mark 1 (Initial):     Chatbot (on request) 90%  ████████████████░░  Agent (on initiative) 10%
Mark 2 (Adoption):    Chatbot (on request) 70%  ████████████░░░░░░  Agent (on initiative) 30%
Mark 3 (Maturity):    Chatbot (on request) 50%  █████████░░░░░░░░░  Agent (on initiative) 50%
Mark 4 (Advanced):    Chatbot (on request) 30%  █████░░░░░░░░░░░░░  Agent (on initiative) 70%
```

The figures are illustrative, not measured. The table measures how much work runs on request and how much on initiative; it does not measure who decides. The proportions are not a ceiling: how much an entia may decide is set by its **remit**, and an organization can delegate all the authority.

What is progressive is the order in which processes come in. How work is delegated within each one is a matter of method, and *AURA* covers it. *Recommendation of the book:* let each function cross at its own pace, with specific plans per area, rather than imposing a single calendar.

---

## 3 · The pre-agentive state — Bounded Concerns Architecture

> Formal cartography of the state *prior* to the crossing. It is not the architecture of the destination — it is the architecture of the transition.

### Operational principle — the thinness of the domain

Agents are **volatile** (statistical correctness, evolution by retraining). Business invariants **cannot be** (binary correctness, structural cadence). If they coexist in the same layer without an explicit boundary, agentic volatility contaminates the reliability of the domain.

→ **The authoritative core is kept strictly thin**, expelling all volatile logic outward. The agentic incursion is confined to the layer designed to tolerate volatility.

BCA is a formal cartography for reading what most organizations have today against three layers, seven separations, and a dual orchestration between Procedural and Agentic; the thin core is what the chapter recommends, not what it describes. On the domain-thickness axis, the recommendation of the chapter is level 1, and it is not part of the scale.

### Three layers

| Layer | Content |
|---|---|
| **1 · Presentation** | UI (humans) · API (systems) — treated as parallel citizens. |
| **2 · Business Logic** | Orchestration. Two parallel boxes: **Procedural** (explicitly programmed) · **Agentic** (contextually derived from a model). |
| **3 · Domain** | Stable core. Two orthogonal dimensions: **SOR** (System of Record, own domain) vs **External** (foreign domain) on the vertical axis; **Logic** vs **Persistence** on the horizontal axis. Each cell subdivides into a synchronous and an asynchronous path. |

Deliberate lexical asymmetry in the asynchronous leg: **Streams** (SOR side — outgoing, own authorship) vs **Hooks** (External side — incoming, foreign authorship).

### The seven structural separations

| # | Separation | Materialized by |
|---|---|---|
| 1 | Human presentation vs external contract | UI and API in Layer 1 |
| 2 | Orchestration vs domain rules | Layer 2 / Layer 3 boundary |
| 3 | Logic vs persistence | Horizontal bands in Layer 3 |
| 4 | Own vs foreign domain | SOR / External columns in Layer 3 |
| 5 | Synchronous vs asynchronous communication | Parallel paths within each cell |
| 6 | Mutable state vs event log | Repository/Streams and Proxies/Hooks pairs |
| 7 | Procedural vs agentic behavior | Procedural / Agentic boxes in Layer 2 |

The **seventh separation** is the initial crack through which the Agentive World enters the enterprise system.

### Mapping of BCA cells to the Agentive World

| BCA cell | Trajectory | Destination |
|---|---|---|
| **UI** | Progressively emptied | Replaced by Layer 1 — Interaction (conversational modalities, GUI on-the-fly, persistent GUI as facade Botlet, signage); the traditional UI lasts longer in specialized tools with complex surfaces |
| **API** | Persists and intensifies | Becomes a **Connector** within Layer 4 — Access (NOT in Capability) |
| **BL · Procedural** | Contracts | Replaced by agents that compose the use case from their Capabilities; what recurs crystallizes into Botlets. Workflows with strict regulatory traceability last longer |
| **BL · Agentic** | Expands until it dominates | **Seed of the agent**. The seventh separation widens until it consumes the layer |
| **SOR · Logic** | Preserved | Invariant logic within the AgencyDomain |
| **SOR · Persistence** | Preserved | Storage layer of the AgencyDomain |
| **External · Logic** | Preserved, repositioned | Federation patterns managed by Trust Infrastructure |
| **External · Persistence** | Preserved | Storage layer of the federation |
| **Events (sync/async SOR)** | Preserved, gain weight | Coordination substrate between Botlets and AgencyDomains |

**Four general patterns of the crossing**:

1. **Layer 3 is not replaced at one stroke** — it becomes the substrate of the AgencyDomains; what is preserved are its invariants, and when the piece that implements them today is replaced depends on each case.
2. **Layer 2 transforms deeply** — Procedural contracts; Agentic dominates; both become agents that compose behavior from Capabilities, with Botlets for what recurs.
3. **Layer 1 bifurcates asymmetrically** — UI dies; API thrives as a **Connector** (Layer 4).
4. **Trust Infrastructure appears as a new cross-cutting concern** — what in BCA was implicit and scattered is elevated to an explicit cross-cutting layer.

---

## 4 · The architecture — four layers in parallel topology

> **Canonical clarification**: the four layers are an **X-ray of the individual agent** — the four behaviors every agent must exhibit. **They are NOT links in an industrial value chain** nor slots where a product is assigned to each. The industrial chain is treated in Chapter 6 — they are distinct lenses that cross cleanly when kept separate.

### The parallel topology

**Layers 2 (Cognition) and 3 (Autonomy) are parallel paths between Layer 1 and Layer 4, not stages in series.** The numbering 1 → 2 → 3 → 4 has didactic value — Layer 1 is the surface the human meets, Layer 4 is where the system touches the real world — but **it does not describe the order in which operations traverse the system**. An operation enters through Layer 1 and reaches Layer 4 by traversing one of the two paths — or both in different stretches — but never both in mandatory series.

```
                ┌──────────────────────────┐
                │  Layer 1 · Interaction   │
                └────┬───────────────────┬─┘
                     │                   │
                     ▼                   ▼
           ┌─────────────────┐ ┌─────────────────┐
           │  Layer 2        │ │  Layer 3        │
           │  Cognition      │ │  Autonomy       │
           │                 │ │                 │
           │  Conversation   │ │  Botlets        │
           │  New decision   │ │  Stable pattern │
           │  New case       │ │  (95/4/1 cycle) │
           └────────┬────────┘ └────────┬────────┘
                    │                   │
                    ▼                   ▼
                ┌──────────────────────────┐
                │  Layer 4 · Access        │
                │  (tools · Connectors)    │
                └──────────────────────────┘

         Trust Infrastructure (cross-cutting to all four)

         Interaction 2 ↔ 3 (internal · via `MCP`):
           · Cognition delegates to Botlet (2 → 3)
           · Botlet escalates fallback to Cognition (3 → 2)
           · Cognition observes the Botlets' log (2 ← 3)
```

**Layer 2 ↔ Layer 3 interface via `MCP`**: the **Cognition** (`LLM` agent, Layer 2) commands its muscle memory — the **Botler** (Layer 3 runtime, no agency) — over an **internal** interface within the same AgencyDomain. The natural transport is `MCP`: the Botler exposes `MCP` server(s), the Cognition is the client. **This is NOT `A2A`**: `A2A` (the agent-to-agent relation) is reserved for communication **between distinct AgencyDomains**.

**Regime of each path**:

- **Cognition Path** — slow, costly, decisive. For conversation, new decisions, unanticipated cases.
- **Autonomy Path** — fast, cheap, repetitive. For Let execution: Botlets over stable patterns and Agentlets over routine judgment.

**Five structural consequences** of the parallel topology:

1. **Trivial offline mode** — without network, the Cognition path (cloud) falls; the Autonomy path (edge) stays active. The operation traverses the AgencyDomain by whichever path stays alive.
2. **Evident cognitive economics** — the organization chooses which path each operation flows through: repetitive → path 3 (cheap); new or decisive → path 2 (costly). Total cost is the mix of the two paths.
3. **Trust Infrastructure is exercised on both paths** — policies apply before invoking Layer 4 regardless of which path the invocation comes from.
4. **It distinguishes two kinds of Botlets** — **operational facade Botlets** (invocable from Layer 1, stable contract, propagated human identity) vs **internal tool Botlets** (invocable only from Layer 2). Both live in Layer 3; they differ in their invocation surface.
5. **`Layer 1 → Layer 3 → Layer 4` is a canonical path** — an operational surface (POS, kitchen screen, industrial panel) that invokes a senior Botlet traverses this path without touching Layer 2. **It is not a bypass; it is one of the two structural paths.**

### The agent's three times

The parallel topology describes **where** each operation lives. The three times describe **when** the agent operates. A canonical temporal frame, complementary to the spatial one.

| Time | Regime | Metrics | Cognitive path |
|---|---|---|---|
| **Preparation** | Batch · off-peak | Catalog quality · Botlet precision · Capability coverage | Cognition over consolidated data |
| **Attention** | Real time · priority | Satisfaction · latency · resolution rate without escalation | Cognition + Autonomy per pattern |
| **Engineering** | Medium term (minutes to hours) | Coverage · first-deploy success rate · average iterations | Cognition decides · Autonomy persists |

**Operational implications**:
- **Scheduling of cognitive capacity**: Attention is priority; Preparation uses the valleys; Engineering is intermediate. Without the distinction, Preparation is relegated and the agent stops improving itself.
- **Metrics separated by time**: a single dashboard lies; catalog quality is measured differently from operational satisfaction.
- **Availability model**: a well-operated agent is **not 100% in Attention** — it needs Preparation windows. The promise "always-available agent" is understood as "Attention always available".

> *The agent does not attend at every moment — but it can attend at any moment because it dedicates time to preparing.*

**Required properties**:
- Explicit recognition of the three times in operation (MUST).
- Metrics separated by time (MUST).
- Reserved, not optional, Preparation windows (SHOULD).
- Scheduling of cognitive capacity by time priority (SHOULD).
- Traceability in the log of which time executed which operation (SHOULD).

### Structural diagram — all layers with parallel topology

```
                ┌──────────────────────────────────────────────────────────┐
                │  LAYER 1 · INTERACTION                                   │
                │  Pure conversational · GUI on-the-fly · persistent GUI    │
                │  (facade Botlets) · Voice · API · Channels · Signage      │
                └────┬─────────────────────────────────────────────────┬───┘
                     │                                                 │
                     ▼                                                 ▼
       ┌────────────────────────────┐               ┌────────────────────────────┐
       │  LAYER 2 · COGNITION       │               │  LAYER 3 · AUTONOMY        │
       │  Multi-LLM · Capabilities  │               │  Botlets and Agentlets     │
       │  Pattern Recognition       │  ◄── 2 ↔ 3 ──►│  Botler (central + edge)   │
       │  Botlet generation         │               │  Asynchronous tasks        │
       │  Chatbot                   │  ◄── `MCP` ──►│  Monitoring · A2A protocol │
       │  Slow · costly · new       │   internal    │  Fallback guarantee        │
       └─────────────┬──────────────┘               └─────────────┬──────────────┘
                     │                                             │
                     ▼                                             ▼
                ┌──────────────────────────────────────────────────────────┐
                │  LAYER 4 · ACCESS                                        │
                │  Tools (MCP) · A2A between AgencyDomains · CRUDLEX       │
                │  Human approval · Append-only log · Routing              │
                │  Semantic cache · Connectors                            │
                │  (cloud · edge · hybrid)                                │
                └──────────────────────────────────────────────────────────┘

   ═══════════════════════════════════════════════════════════════════════
   TRUST INFRASTRUCTURE — cross-cutting to all four layers
   Governance · Audit · Validation · Resilience · Transparency

   GOVERNING PRINCIPLE — Agent First
```

### Layer 1 — Interaction (with three GUI regimes)

Responsible for all communication between humans and the system. Pure interface, no business logic.

**Six canonical modalities** (the **generated GUI** is a single modality with three generation regimes):

- **Textual conversational** — direct chat; the agent answers in text. Sufficient when the information is sequential and the decision is flexible.
- **Voice conversational** — virtual assistants, calls, audio bots.
- **Corporate channels** — Slack, Teams, WhatsApp, email.
- **Programmatic API** — machine-to-machine invocation without human mediation.
- **Generated GUI** — graphical surface generated by the cognition (never by a human UI/UX team), in three regimes: **(1) pure conversational** — no surface, when none is needed; **(2) on-the-fly** — adapted to the immediate task, lives as long as the task lasts, may regenerate differently next time; **(3) persistent as a facade Botlet** — for repetitive operational roles (cashier at peak hour, kitchen panel, register dashboard, industrial panel), a stable surface consolidated as a **facade Botlet** — a Layer 3 Botlet (typically seed) that exposes it in Layer 1 —, which the agent regenerates when the environment changes.
- **Passive signage** — surfaces that communicate continuously without requiring interaction.

> *The GUI does not disappear in the Agentive World. What disappears is the pre-created GUI. Every GUI in an agentive Layer 1 is generated by the cognition — some ephemeral, others stabilized as facade Botlets.*

**Layer 1 calibration**: the question is not whether there is a GUI or how pretty it is. The question is **who generated it**. If a human UI/UX team generated it in traditional application sprints, it is not an agentive Layer 1. If the cognition generated it — ephemeral or persistent as a Botlet — it is.

**Three required properties (MUST)**:
1. **Channel-agnostic** — the conversation logic does not depend on the medium.
2. **Register adaptation** — the agent understands the channel's register without conditional code.
3. **Context persistence** — the conversation survives a channel change.

#### Surface composition · shell, view, operation

A non-trivial surface **is not a monolithic Botlet**. It is a composition of three kinds of Botlets in distinct roles:

| Role | Layer | Nature | Reuse |
|---|---|---|---|
| **Surface Botlet (shell)** | Layer 1 | Container: layout · navigation · session · shared state | Product-specific (little reuse) |
| **View Botlet** | Layer 1 | A screen or panel within the shell · assembles Facets + orchestration | Highly reusable across shells |
| **Operation Botlet** | Layer 3 | Business execution (charge, print, close shift, consolidate) | Most reusable in the catalog · stable contract |

**Key distinction**: shell and view are surface (Layer 1); operation is execution (Layer 3). A surface is a composition of Layer 1 Botlets that orchestrate and invoke Layer 3 Botlets.

```
Layer 1: SHELL → VIEW(s) ─── invokes ───▶ Layer 3: OPERATION(s)
```

Operations accumulate durable architectural value; reusable views are extracted and cataloged; shells remain specific but their construction accelerates by assembling existing pieces.

#### Multi-view Information Product · drill-through

An **Information Product (`PI`)** — the manifestation an informational operation Botlet leaves when consumed — is not necessarily a single piece. It can be composed of **N named pieces/pages**: each **view** is one more piece of the same `PI`, selectable from a picker, with the first as default. The `PI` remains **authz-blind** — neither the views nor the edges connecting them declare authorization; that policy lives in the policy store.

**Drill-through** is the **navigation edge with context**: a table/column declares *"on clicking a row, go to view X passing the key K of this row"*; the destination view renders **filtered by K**.

**Data-anchored / no-bypass (MUST)**: the context `K` **bounds within what the viewer can already see** — the destination view applies its own `RLS` over the source and `K` enters as an additional filter, **never as an override** of the policy. The drill **narrows, never widens** (intersection with the authorized, never union). If the viewer cannot reach the origin row, they do not reach the edge; if they reach it, the destination is still governed by its own policy. Multi-view composition is orthogonal to the Botlet's family: it changes how many pieces compose the manifestation, not its nature.

#### Facet · atomic primitive of Layer 1

The **Facet** is the atomic reusable component of Layer 1: drawing board, catalog-picker, color matrix, calendar, clickable map, slider, drag-and-drop. **Sixth canonical primitive** — distinct from the Botlet (described fully in §7).

**A Facet is NOT a Botlet**:
- A Facet lives in Layer 1 (Interaction) · a Botlet lives in Layer 3 (Autonomy).
- A Facet is an **instrument** the cognition invokes during conversation · a Botlet is **muscle memory** that executes without cognition.
- A Facet has NO fallback guarantee · a Botlet DOES.
- A Facet is ephemeral · a Botlet is persistent.

**Agentive behavior**: the agent **estimates in real time** whether the information is best obtained verbally or visually. If the visual path wins, it offers a Facet. Heuristics: high dimensionality → Facet; low dimensionality → conversation; hard to verbalize (color, position, shape) → Facet; the user already has it in visual form → Facet.

### Layer 2 — Cognition

The agent's brain. Interpretation, reasoning, planning, application of specialized knowledge, the decision to delegate.

**Five canonical components**:
1. **Multi-LLM** — the cognition is not tied to a single provider.
2. **Capabilities** — units of modular, composable cognitive know-how (reserved to this layer).
3. **Pattern Recognition** — detection of repetitive patterns. Inspired by neurobiological architecture. Trigger of emergent Botlet generation.
4. **Botlet generation** — the cognition decides when to delegate repetitive tasks to Layer 3.
5. **Chatbot** — cognition that responds on request. It waits for input from the human, responds, moves to the next turn. It is pure Layer 2 — cognition without autonomy, unlike the agent, which lives in Layer 3.

**`Capability` reserved for the cognitive know-how of Layer 2**: a **Capability** is **cognitive**, interpretive, decisional know-how. **It is NOT a plugin, NOT a prompt, NOT a system prompt, NOT a tool — it is knowledge.** The agent, with its Capability, decides which tool to invoke. Two analogous terms live in other layers and are named for what they are, without appending the term Capability:

- **Connector** — knowing how **to access source systems** (a connection with execution power; NOT cognitive knowledge). **Layer 4 · Access.** In the legacy→agentive map, an **API** becomes a **Connector** (Layer 4), not a Capability.
- **Template** — client-specific tailoring over a **canonical instrument** (report/dashboard) in a particular format or rule. **Layer 1 · Interaction**, alongside Facets and surface/view Botlets.

**feature** — an internal operation a Capability exposes (the practical equivalent of *feature/operation/skill/method*). **Capability vs feature test** (all three must be yes to treat it as its own Capability): (1) operational independence? (2) cognitive identity — distinct data model and SME? (3) reusability? If one or more is no → it is a **feature** of the containing Capability.

**Capability vs non-Capability test** (all three yes → Capability): (1) is it cognitive know-how? (2) does it have an identifiable SME? (3) does it pass the five Wingtraining steps without forcing? If not: access to systems → **Connector** (Layer 4); tailoring of a canonical instrument → **Template** (Layer 1); operation within a larger Capability → **feature**.

**Capability portability (MUST)**: a conformant Capability can be installed and run on **any conformant AgencyDomain** without rewriting, which makes it **real property of the client** — not of the AgencyDomain nor of the hosting. Relationship: an AgencyDomain **hosts and runs** Capabilities; a Capability **runs on** a host AgencyDomain. Distinct from AgencyDomain portability (across hosting platforms).

**Two modes of access to cognition**:
- **Tokens** — the system centralizes credentials, billing, and policies; the natural mode for background agents.
- **Subscription** — the user's chatbot (Claude, ChatGPT, Copilot, Gemini) accesses directly under the user's subscription.

Both modes coexist. The spec requires explicitly declaring which mode applies to which component.

**Botlets as economic lever under a fixed Subscription**: on capped plans, an agent that executes via Botlets and invokes cognition only when the environment changes operates continuously without exhausting the quota. Without Botlets, sustained autonomy under a fixed Subscription is economically impossible.

**BYOModel (SHOULD)** — Bring Your Own Model. The agent's spec MUST be independent of the cognition runtime. It enables multi-tenancy with heterogeneous cognition and respects the client's **cognitive sovereignty**.

### Layer 3 — Autonomy (with distributed Layer 3)

Where the agent lives. Persistent life, continuous execution, action on its own initiative. Where the **agents** live — proactive, not reactive. Distinct from the chatbot, which lives in Layer 2 and waits to be invoked. An agent that loses its state when the server restarts is not an agent — it is a chatbot with a long-running process.

**Six canonical components**:
- **Proactive processing**, **asynchronous tasks**, **continuous monitoring**.
- **Lets in execution** — two sibling species: **Botlets** (muscle memory, non-LLM code) and **Agentlets** (packaged routine judgment, bounded inference; §7).
- **Botler** — generic runtime that executes the Lets of both species. Invisible. **1 Process = 1 Botler + N Lets**.
- **Intra-AgencyDomain coordination (via the `A2A` protocol)** — communication between runtimes of the same agent and delegation between agents of the same space. It is NOT `A2A` between AgencyDomains.

**Non-negotiable property — Fallback guarantee (MUST)**: if a Botlet fails catastrophically, the cognition executes the task manually; if an Agentlet cannot resolve within its charter, it escalates to full Cognition; if the cognition fails, the operation is raised to whoever delegated the remit under which it ran. **The process never stops.**

**Three required properties (MUST)**:
1. **Persistence between sessions**.
2. **Execution isolation** — Lets (Botlets and Agentlets) under sandboxing.
3. **Structural resilience**.

**The Botler is generic by definition (MUST)**: it manages the lifecycle, isolation, and execution of *any* Botlet **without understanding its domain**. **No Botler subtypes exist by family of operation** (informational, transactional, etc.) — that specialization lives in the Botlets and their proto-Botlets. Botler subtypes are distinguished by **deployment topology and role** (central/edge; operational facade), **never by domain**. A flat architecture: a generic runtime hosts self-contained specialist components.

**The Botler validates by orchestrating, not by executing (MUST)**: it enforces the spec's validation against the Botlet's type without executing it with domain knowledge. It invokes the validation point the type (or its proto-Botlet in G1) provides, hands it the **generic context** it controls (Capability catalog, identity, AgencyDomain policies), and acts on the verdict — accept, reject, record in the append-only log. Sibling pattern: on each invocation the Botler hands the Botlet a **controlled handle** (an object with `capability_call` and `log` bound to the Botler); bypass is **structurally impossible**, not merely forbidden. Principle: the generic Botler exposes **control points** and the specialist plugs into them.

**Distributed Layer 3** (canonical pattern for multiple physical presence): a single AgencyDomain with a **central Botler** (cloud, orchestration, consolidated DB) + **N edge Botlers** (one per physical site, local DB, queue toward central), coordinated by **the `A2A` protocol** (intra-AgencyDomain coordination). Distinct from federation between AgencyDomains; distinct from a simple Cluster. Full detail in §7 (Primitives).

### Layer 4 — Access

Where cognition becomes real action. Every decision MUST pass through governance before touching the world.

**Eight canonical components**:
- **Tool servers** — canonical protocol **MCP**.
- **Connectors** — knowing how to access source systems (the legacy API brought into the Agentive World).
- **`A2A` between AgencyDomains** — federation between distinct agents.
- **Trust Infrastructure exercised at the point of action**.
- **CRUDLEX** — Create, Read, Update, Delete, List, Execute.
- **Human approval** — applies, by policy, to what cannot be undone (sending external email, financial transfer, irreversible modification), as long as that decision has not been delegated.
- **Intelligent routing and semantic cache**.
- **Immutable append-only log**.

**Four MUST properties in enterprise production**:
1. **Non-repudiation** — every action recorded with identity, context, and result.
2. **Reversibility where applicable**.
3. **Policy before execution** — policy is evaluated **before**, not after.
4. **Uniform observability**.

---

## 5 · Trust Infrastructure — the cross-cutting axis

**It is not an additional layer. It is cross-cutting to all four.**

What the specification requires is the five pillars. *Recommendation of the book:* design governance from the start, because adding it afterward usually costs a rewrite.

### Five pillars

| Pillar | Canonical mechanisms | Primary layers |
|---|---|---|
| **Governance** | Remit · configurable policies · CRUDLEX · human approval for critical operations as long as that decision has not been delegated · AI registry | Layer 4 (primary), cross-cutting |
| **Audit** | Append-only log · trace of each action · decision lineage · per-action identity tagging | Layer 4 (primary), cross-cutting |
| **Validation** | Hallucination detection · response validation · prompt injection prevention · DLP · tokenization | Layer 2 (partial) + Layer 3 (Agentlets' bounded inference) + Layer 4 (primary) |
| **Resilience** | Fallback guarantee · error handling · sandboxing · circuit breakers · rate limiting | Layer 3 (primary), cross-cutting |
| **Transparency** | Full observability · metrics · end-to-end traces · proactive alerts · governance dashboards | Cross-cutting to all four |

**Conformance**: the five pillars exercised in some layer (MUST) · immutable append-only log of every action (MUST) · granular CRUDLEX permissions per user, agent, and context (MUST) · fallback guarantee (MUST) · human-consultable traceability (MUST) · configurable human approval for critical operations (MUST) · a declared remit for every inhabitant agent, with its chain recorded and the person who answers before third parties (MUST) · explicit distinction between agentic fallback and operational continuity (MUST) · documented continuity protocol for systems with a physical presence (MUST) · hallucination detection (SHOULD) · prompt injection prevention (SHOULD) · DLP and tokenization of sensitive data (SHOULD) · conformity with at least one recognized regulatory framework (SHOULD). The minimum viable catalog of chapter 8 hardens some of those SHOULDs for enterprise operation, hallucination detection among them.

### Pillar × layer matrix

```
                    Layer 1        Layer 2        Layer 3        Layer 4
                    Interaction    Cognition      Autonomy       Access

Governance                                                       ████████ (primary)
Audit                                                            ████████ (primary)
Validation                         ████ (partial) ████ (Agentlets) ████████ (primary)
Resilience                                        ████████ (primary)
Transparency        ────────────────────── cross-cutting ──────────────────
```

### Tripartite deployment pattern — Cloud + Client + Local

Three components coordinated in physically distinct places: **Cloud** (the provider's control plane), **Client** (governance plane in the client's internal network), **Local** (execution plane on the user's device). The spec demands that the three planes be clearly separated.

### Declarative quality contract

Any conformant Botlet MAY declare its quality attributes as **structured properties, not embedded code**, so Trust Infrastructure audits them uniformly, routes them through global policies, and reports them as standard metrics without coupling to each Botlet's implementation. Five canonical attributes:

- **Freshness** — maximum admissible age of the data.
- **SLA** — expected end-to-end latency (`p50`/`p99`).
- **Degradation policy** — `refuse` · `warn_and_show` · `show_last_valid` · `agentic_fallback`.
- **Audience** — `RLS`/`CRUDLEX` policy of who may consume the manifestation.
- **Refresh policy** — `on-demand` · `scheduled` · `push`.

It serves two pillars: **Resilience** reads degradation and refresh as auditable configuration (not fragile scattered logic), with Freshness and SLA as explicit thresholds; **Audit** routes them through global policies and reports them as metrics comparable across Botlets.

---

## 6 · The governing principle — Agent First

> *Faced with any trade-off, the agent's experience is prioritized over the human's. The agent is the primary user; the human's needs are resolved in a management layer without degrading what the agent sees and can do.*

### Operational implications

- Any new capability is specified first as a **tool with a declarative JSON schema**.
- **Structured, actionable errors**.
- **Idempotency where applicable**.
- **Uniform pagination and filters** across tools.
- **Machine-readable documentation**.

Agent First is a **governing rule**: any trade-off that violates it requires explicit, documented justification.

---

## 7 · The primitives

### AgencyDomain

A computational scope with its own identity where entias dwell, where their Botlets and Agentlets run, **where the Capabilities that give them their know-how are hosted and run**, and where the resources that sustain them live. **Minimal unit of deployment.** The Capability is a first-order piece, not a support resource.

**Foundational premise — Space ≠ Domain**:
- **Space** / **WorkSpace** (Google Workspace, M365, Notion) — human corporeality. Reserved for humans.
- **Domain (AgencyDomain)** — the agent has no body; it has jurisdiction (`dominium`).

Formal lineage: just as **JavaSpaces (JSR-000148, 1999)** standardized distributed spaces for Java without binding the implementation, **AgencyDomains** does the equivalent for agentive environments.

#### Five fundamental properties (MUST — a system that does not meet them is not an AgencyDomain, it is something else with another name)

1. **Own identity** — a unique canonical URI that distinguishes it on any network; survives restart, migration across infrastructures, and change of implementation. Stable, not ephemeral.
2. **Materialization of the four layers** — it materializes Interaction · Cognition · Autonomy · Access and exercises cross-cutting Trust Infrastructure. The layers may be distributed technically, but responsibility for the four rests with the space. No conformant space delivers only three nor delegates a layer without assuming responsibility.
3. **Persistence** — the state (active agents, Botlets in execution, Capability data, audit logs) survives disconnections, restarts, and migrations. It is what makes the AgencyDomain a **place**, not a process.
4. **Isolation** — an explicit boundary; internal resources (compute, memory, data) are not accessible from outside except through defined interfaces (via Layer 4, registered). Not only security: it is **fault containment** — an AgencyDomain that falls does not affect others sharing infrastructure.
5. **Addressability** — AgencyDomain, agents, and Botlets addressable via predictable URLs. Canonical syntax:

```
{domain}/                                  → the space itself
{domain}/agents/{agent}                     → an agent that lives in it
{domain}/agents/{agent}/botlets/{botlet}    → a specific Botlet
{domain}/tools/{tool}                       → a tool exposed via Layer 4
```

Addressability sustains two things: `A2A` (an agent invokes another by its canonical URL, without ad hoc discovery) and **MEO** (frontier models reference AgencyDomains via predictable URLs that appear in their training corpus). Chaotic or unstable URLs → an AgencyDomain invisible to the models.

#### Canonical data model — six spec components

Internal anatomy of a conformant AgencyDomain:

1. **Identity** — canonical URI, credentials with which it authenticates against external systems, root policies no agent may contravene (set by whoever governs the organization; they are the ceiling of every remit).
2. **Agents** — collection of the space's agents; each with its assigned Capabilities, its remit, its Botlets in execution, and its persistent state.
3. **Capabilities Registry** — tree of Capabilities available to the space's agents (shared know-how, invocable by role).
4. **Tools Registry** — collection of tools that Layer 4 exposes outward (the interface through which the AgencyDomain touches external systems).
5. **Trust Layer** — cross-cutting governance and audit: policies, append-only log, validation mechanisms.
6. **Cognition Bindings** — bindings to the cognitive resource: which model provider is invoked, under what credentials, and with what usage policies.

#### Three regimes (technically equivalent; the regime changes, not the capability)

```
Private   = controlled perimeter, no public access     (analogous to Private Cloud)
Public    = externally accessible, registered agents   (analogous to Public Cloud)
Hybrid    = private core + partial public exposure     (analogous to Hybrid Cloud)
```

**Natural migration between regimes without rewriting**: an agent can move from private to public or vice versa without changing its internal logic.

#### Distributed Layer 3 — canonical pattern for multiple physical presence

A single AgencyDomain with Layer 3 distributed geographically: a **central Botler** (cloud, orchestration, planning, reporting, global decisions, consolidated DB) + **N edge Botlers** (one per physical site, local transactional Botlets, local DB + event queue toward central), coordinated by **the `A2A` protocol** (intra-AgencyDomain coordination between runtimes of the same agent — not `A2A` between AgencyDomains).

```
                        ┌────────────────────────┐
                        │   CENTRAL Botler       │
                        │   (cloud)              │
                        └────────┬───────────────┘
                                 │ A2A protocol
                  ┌──────────────┼──────────────┐
                  ▼              ▼              ▼
          ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
          │ EDGE Botler │ │ EDGE Botler │ │ EDGE Botler │
          │ (site 1)    │ │ (site 2)    │ │ (site N)    │
          └─────────────┘ └─────────────┘ └─────────────┘

         All within the same AgencyDomain
         (single identity · single log · single governance)
```

**Offline mode as an emergent property**: when the edge Botlets are **senior**, the physical site operates against the local DB + edge-resident Connectors without network. The event queue toward central accumulates transactions; when the network returns, it drains.

**Required properties**:
- Single identity of the AgencyDomain (MUST)
- Single internal identity model (MUST) — the Botlers do not authenticate as external AgencyDomains to each other; they share the AgencyDomain's identity model.
- Local DB in each edge Botler (MUST)
- Event queue toward central (MUST)
- Conflict resolution on consolidation (MUST)
- Unified audit log (MUST)
- Uniform Trust regime between central and edge (MUST)
- Offline operation capability at the edge (SHOULD) — when the edge Botlets are senior, the site operates with intermittent network or none.

#### Portability between conformant platforms

A conformant AgencyDomain **MUST** be migratable to another **conformant hosting platform** without rewriting its logic, its state, or its policies. Distinct from migration between regimes (private → public), which changes the regime but not the platform.

**Three technical conditions**:
1. **Botlets against the canonical primitives** of the conformant SDK, not proprietary APIs of the current hosting.
2. **Exportable operational DB** in a reproducible neutral format (documented schema, complete dump, no proprietary types).
3. **Portable Trust Layer** — policies, log, and configuration in a format readable by any conformant implementation.

It guarantees that the AgencyDomain is **real property of the client**, not of the hosting.

#### AgencyDomain conformance

Own identity (MUST) · materialization of the four layers (MUST) · state persistence (MUST) · isolation between spaces (MUST) · URL addressability (MUST) · canonical data model (MUST) · support for the three regimes (SHOULD: at least one; ideally all three, with migration) · support for the Tokens and Subscription modes (MUST, both) · complete agent life cycle (MUST) · intra-AgencyDomain communication: Layer 2 → Layer 3 interface via `MCP`, and coordination between runtimes and delegation between agents of the space via the `A2A` protocol (MUST) · `A2A` between AgencyDomains (SHOULD) · federation (MAY, when the normative spec is available) · cross-cutting Trust Infrastructure (MUST) · Agent First principle (MUST) · distributed Layer 3 (SHOULD, when there is multiple physical presence) · portability across conformant platforms (MUST).

One that meets all the MUSTs is a **conformant AgencyDomain**; one that also meets the SHOULDs is a **reference AgencyDomain**.

#### Account vs AgencyDomain · Domain vs AgencyDomain · Dominion · Cluster vs Federation

- **Account** — a commercial concept; it may own multiple AgencyDomains.
- **Domain** — commercial synonym for AgencyDomain (brand lore, sales, client communication).
- **Dominion** — a Domain obtained by an agent in a public AgencyDomain under the **AgentNation** model.
- **Cluster** — instances of the **same** AgencyDomain sharing load.
- **Federation** — communication between **distinct** AgencyDomains.

#### Agent lifecycle — six canonical phases (each transition → append-only log of the Trust Layer)

1. **Provisioning** — the AgencyDomain creates the agent, at the request of a person or of an agent whose remit includes requesting it: assigns identity, associates the initial Capabilities and the remit delegated to it by whoever requested it, registers it in the space. It is born when the phase ends successfully; if it fails (credentials, name conflict, quota), it never comes to exist.
2. **Bootstrap** — it enters operation: loads its persistent state if it exists (recovers context after hibernation or restart), establishes bindings with cognition and tools, verifies Capability availability.
3. **Reactive operation** — the agent when it responds to requests. Layer 2 active. Responds to the human's requests; between requests it stays passive (no active compute).
4. **Proactive operation** — the agent when it works on its own initiative. Layer 3 active. Pursues objectives in the background, monitors events, executes Botlets, raises to whoever delegated to it whatever exceeds its remit; Pattern Recognition generates and maintains Botlets. Materializes *"intelligence goes to people and acts on their behalf"*.
5. **Hibernation** — persistent pause: state saved, no active compute. Preserves context without spending resources (e.g., an agent that hibernates outside business hours and reactivates the next day).
6. **Decommissioning** — the AgencyDomain retires the agent: state archived or deleted per policy, Capabilities released, identity recorded in the historical log. It formally closes the cycle — "decommissioned" ≠ "forgotten": the record allows auditable reconstruction that the agent existed, what it did, and why it ceased to exist.

#### Communication · Layer 2 ↔ Layer 3 interface vs `A2A`

`A2A` (`agent-to-agent`) is a name reserved for the **relation between distinct AgencyDomains** — agents that live in distinct spaces, each with identity and agency; federation, open work.

- **Layer 2 → Layer 3 interface via `MCP`** — the Cognition commands the Botler (its muscle memory) within the same AgencyDomain. The Botler exposes `MCP` server(s); the Cognition is the client. **It is NOT `A2A`.**
- **Intra-AgencyDomain coordination (via the `A2A` protocol)** — the transport between Botlers of the same AgencyDomain uses **the `A2A` protocol** (the protocol's proper name). One says "via the `A2A` protocol", **never "internal A2A"** — those Botlers are runtimes of the same agent, not two agents.
- **Delegation between agents of the same AgencyDomain** — two distinct inhabitants, one within the remit the other delegated to it (§7 · Remit); they share the space's identity, Trust Layer, and log; transport, if used, via the `A2A` protocol. **It is NOT `A2A`** nor federation.
- **`A2A` between AgencyDomains** — between agents that live in distinct AgencyDomains; it requires discovery, cross-authentication, and semantic resolution. Open spec in this version.

**Three properties required of all intra-AgencyDomain communication**: uniform addressability (canonical URI) · message typing (a declarative schema the receiver verifies before processing) · traceability (every invocation in the log, with sender and receiver). **When two AgencyDomains apply contradictory policies, priority always belongs to the receiving one**: the sender may request; the receiver decides.

### Botlet

**Self-evolving automation unit.** Traditional (non-LLM) code generated by an agent. **Muscle memory.**

#### Canonical 95/4/1 cycle

95% normal execution, 4% detected change, 1% regeneration.

**Fallback guarantee (MUST)**: if the Botlet fails catastrophically, the cognition executes manually.

**Botler** — generic runtime (without understanding the domain) that executes the layer's Lets: Botlets and Agentlets. **1 Process = 1 Botler + N Lets**.

#### Botlet maturity — junior, learning, senior

The `95/4/1` cycle describes the steady state; Botlets transit through three phases. The phase is decided by what it still has to incorporate; the proportions are illustrative:

| Phase | Illustrative proportion | Behavior |
|---|---|---|
| **Junior** | `60 / 35 / 5` | Just generated. Knows the environment only in the version observed at creation. Depends heavily on cognition. |
| **Learning** | `85 / 12 / 3` | Has gone through its first invocations, was regenerated several times, incorporated variants. Operates with intermittent network. |
| **Senior** | `99+ / <1 / ~0` | Incorporated the environment's variants. **Its only failure modes are exogenous** (power, hardware, catastrophic network) — not pending learning. **Reliably operable offline**. |

**Three implications**:
1. Reliable offline operation is a property of **senior** Botlets, not Botlets in general.
2. The **agentic fallback guarantee is what produces maturity**. Each Botlet failure activates the cognition; each activation regenerates incorporating the variant. **Without agentic fallback, the Botlet does not mature.**
3. Maturity is **traceable** in the append-only log: it lets the entia that owns the Botlet, and whoever delegated to it, make operational decisions on evidence, not on assumption.

*Advice of this specification:* do not entrust a junior Botlet with critical tasks without an explicit safety net; entrust a learning one with operational tasks under close human observation.

#### Seed Botlets vs emergent Botlets

Two canonical origins of the Botlet:

- **Seed Botlet** — generated by the cognition at the **design team's** request, as part of the initial product. The decision to exist is the design's, not Pattern Recognition's. **Persistent GUIs generated as facade Botlets** are seed facade Botlets — Layer 3 Botlets whose stable surface lives in Layer 1.
- **Emergent Botlet** — generated by **Pattern Recognition** during operation, when the cognition detects an unanticipated repetitive pattern.

Both live and operate identically once generated. The difference is in the origin. A productive agentive system **does not need to wait for Pattern Recognition** to discover critical Botlets — the seeds are generated at the start per the product spec.

#### proto-Botlet — the pre-forged piece

A **proto-Botlet** is a pre-forged piece of operational capability that the agent, in its **Engineering** time, **configures** to instantiate a Botlet specific to the case. The proto-Botlet contains the code; the Botlet is the configured instance. A generic → instance relation: the proto-Botlet lives in a catalog and serves many cases. It is added to the cast of canonical primitives.

**Two classes**:

| Class | What is its code? | How is it configured? |
|---|---|---|
| **Tempered** | Code specific to its function (e.g., `account-charge`, `esc-pos-printer-command`) | Bounded parameterization |
| **Platform** | Generic code (an engine) whose specialization lives in compositional configuration (e.g., `Mira`) | Compositional configuration; covers N functions of the domain |

Different implementations maintain **proto-Botlet catalogs** — public at AgencyDomains.org, private in proprietary codices. The degree to which the agent configures, co-writes, or generates the code defines the **Botlet generations** (§11).

#### Derivation chain

```
Documented use cases
     │ each case requires
     ▼
Required Botlets  (zero, one, or several; some the cognition resolves without a Botlet)
     │ each Botlet is an instance of
     ▼
Required proto-Botlets from the catalog
```

Required structural property: every conformant Botlet **MUST** be traceable along this chain; the append-only log **MUST** record the origin proto-Botlet of each instantiated Botlet. The *method* of Discovery does not rise to the canon; only the structural relation and its traceability.

**Common catalog and network effects**: proto-Botlets accumulate in catalogs shared by communities of implementers; each consumer contributes to maturation (variants, tested configurations, refinements); implementer n+1 receives versions refined by implementers 1..n. Four membership modes: **private contract** · **proprietary codex** · **open public catalog** (AgencyDomains.org) · **sovereign agreement**.

#### Manifestation and temporality

**Manifestation** — the actualization of the Botlet's latent disposition in the world, perceptible or not (potency → act). **It is NOT "appearance"**: a Botlet that fires a periodic ingestion manifests even if it leaves no visible artifact. It is the abstract genus; each family specializes it according to the **direction of the effect**: **information** (from the Let to the human) → leaves an **Information Product (`PI`)**; **capture** (from the world to the Let) → leaves a **record**; **action** (from the Let to a system) → an effect on the world; **decision** → it **resolves** within what its spec declares, under the remit of the entia that spawned the Let: the decision is the entia's, and the entia answers; the manifestation, per its practice. Membership test: *what was in the system before and after the Let?* The `PI` is **not a canon primitive** — it lives in the practice of information, one level more concrete.

**Temporality** — the regime of the manifestation. A declared attribute, two values:

| Temporality | How does it manifest? | Runtime |
|---|---|---|
| **`discrete`** | In pulses: wakes on schedule/trigger/event, acts, rests | The Botler invokes or schedules; the Botlet does not live between pulses |
| **`continuous`** | Sustained: lives persistently | The Botler sustains execution while the Botlet lives |

`temporality: continuous` ⟺ persistent Layer 3 life (MUST: a persistent runtime that sustains it). **"Real time" is not chosen on a delivery channel** (`push`); it is chosen by giving the Botlet **continuous temporality**, which mandates the persistent runtime. It connects with *Online organization ≠ Real-time organization*: points on the temporality continuum. A report (snapshot) and a live dashboard are the **same manifestation under different temporality** → a single runtime (one builds the continuous case; the simple ones are degenerate configurations).

#### Source code vs spec · two surfaces · one Botlet per `PI`

**Source code** (below) = the implementation; for a platform proto-Botlet = the **engine**, shared by all its Botlets. **Spec** (above) = specializes the behavior to the instance; it is not the code, it configures it.

| Surface | What does it manage? | Granularity | Cadence |
|---|---|---|---|
| **Source code lifecycle** | Install/version/load/unload the engine | Botler-level | Releases (Product) |
| **Operation** (includes configuring the spec) | Specialize/manifest/consume/control each Botlet | Per-Botlet | Fluid (Instance) |

**Configuring the spec is operating**: for a platform Botlet the spec is the operational input. The agent evolves the spec **by operating** (verb `specialize`); **crystallization** into a versioned registry **follows, it does not precede**; provenance is given by the append-log. **Verbs of the operation API**: `specialize` · `invoke`/`schedule` (discrete) · `read`/`subscribe` (continuous) · `status`/`activate`/`deactivate`/`retire`.

**One Botlet per `PI`** over a shared engine: each Information Product is its own Botlet/service — with its own `identity`, temporality, maturity, and fallback —, specialized from the shared engine (platform proto-Botlet). Not one Botlet with N configs; not N programs. It is `1 Process = 1 Botler + N Botlets` with the Botlets as specialized instances of the same proto-Botlet. **RISC** rationale: many simple, focused Botlets compose better than a monolith. The `subscribe` consumption is the bridge to the **agentive north** — today a person consumes it (`SSE` in the browser); when whoever holds that authority hands over to an entia a decision that person makes today, its Cognition consumes it.

**The three Botlet tests** (identity, not convenience; an artifact is a Botlet only if it passes all three): **minion** — does it execute, or is it applied? what is applied is what a minion handles; the cases of a minion's life are its executions over time, not different assignments · **specialty** (`RISC` versus `CISC`) — one specialty per unit: N Botlets over a shared engine (platform proto-Botlet), not one Botlet that handles N things · **life** — does it have a life cycle to manage (active · down · degraded · retired; `status`/`activate`/`deactivate`/`retire`; maturity) or only a version? Having a life cycle does not make the Botlet an entia: it does not decide, it receives no remit, and it does not answer; the entia that made it answers. A `PI` passes all three → Botlet; Mira is the proto-Botlet (the engine); an assessment instrument passes none → catalog. The assessor of that case is **Daftar**, Vergis's second proto-Botlet, of the **capture** family.

**Required properties of the Botlet**: code generated by cognition, not written by humans (MUST) · execution without invoking cognition in normal operation (MUST) · fallback guarantee to manual cognition (MUST) · every invocation in the append-only log (MUST) · isolation appropriate to the environment (MUST) · language-agnostic (MUST) · maturity trajectory traceable in the log (MUST) · traceable in the use cases → Botlet → proto-Botlet chain, with the origin proto-Botlet recorded (MUST) · generic Botler, with no subtypes by domain, that enforces spec validation without executing it with domain knowledge (MUST) · support for both temporalities and a persistent runtime for the continuous one (MUST) · automatic regeneration on environment change (SHOULD) · Pattern Recognition as the trigger (SHOULD) · recognition of the three maturity phases (SHOULD) · distinction between seed and emergent origin (SHOULD).

**In production the Botlet is read-only for humans**: whoever wants to improve its logic improves the cognition or the Capabilities, not the Botlet, because regeneration eliminates improvements made by hand.

### Agentlet · eighth canonical primitive

**Packaged unit of Layer 3, sibling of the Botlet, whose execution body invokes bounded inference** — a model sized to the task, within a charter declared in the spec. The canonical home of the task **recurrent in form but interpretive in every instance** (classify, triage, summarize, extract, judge): stable pattern, fresh judgment on every execution, with no possible convergence to determinism. An instance of a **proto-Agentlet** (same tempered · platform classes); hosted by the Botler; engendered and maintained by the agent.

> *The Botlet is muscle memory. The Agentlet is packaged routine judgment. Cognition is reserved for the genuinely new.*

**The genus has a proper name — the Lets**: the Botler hosts **Lets** — Botlets and Agentlets, its two species. The name derives from the family's `-let` suffix; normed vocabulary (like Botler), not a primitive; descriptively, the packaged unit of Layer 3. The shared apparatus is predicated of the genus (proto-/instance, catalogs and network effects, spec vs source code, manifestation, temporality, declarative quality contract, derivation chain, append-only log, operation verbs); the differential guarantees, of each species. Canonical relation: **1 Process = 1 Botler + N Lets**.

**Agentlet vs Botlet** (the differential; everything else is identical by genus):

| Axis | **Botlet** | **Agentlet** |
|---|---|---|
| Body | Non-LLM code; zero inference | Bounded inference via the Botler's handle |
| Natural task | Recurrent, **crystallizable** into code | Recurrent in form, **interpretive** in every instance |
| Determinism | Converges with maturity | Does not converge — statistical correctness by nature |
| Marginal cost | ~0 | Tokens per execution, budgeted in the spec |
| Maturity | Junior → senior (exogenous-only failures) | Spec stabilization + decreasing escalation rate |
| Offline | Senior operable offline | Only with an edge-resident model, **declared** (MUST) |
| Fallback | Cognition executes manually | Escalates to **full Cognition** |

**Smuggling rule (bidirectional, MUST)**: if there is inference in the body, it is an Agentlet — a Botlet with a hidden `llm_call` is non-conformant. If there is none, it is a Botlet — an Agentlet resolvable with deterministic code is **crystallized** into a Botlet. The mature system migrates work down the ladder: Cognition → Agentlets → Botlets.

**Agentlet vs Agent — agenda vs charter**: the **Agent** umbrella covers, besides the agent that acts on its own (Layer 3, proactive), the **Agentlet** (Layer 3, packaged). **The Agent has an agenda; the Agentlet has a charter**: its inference is spent on *how* to do its own work, never on deciding *what* its work is. Border test (any "yes" on the autonomy side → it is an Agent, not an Agentlet): (1) does it choose its own goals or receive them declared in the spec? (2) can it alter its process or engender other units? (3) is its identity that of an inhabitant (provisioning) or an instance (`specialize`)? What the Agentlet resolves, it resolves on behalf of the entia that spawned it and within its remit: the decision is the entia's. A decision that belonged to a post does not pass to an Agentlet: it passes to an entia (the path the series recommends is the shadow; see Remit).

| Axis | **Agent** | **Agentlet** |
|---|---|---|
| Nature | **Inhabitant** of the AgencyDomain | **Catalog piece** (instance of a proto) |
| Born through | Provisioning (six phases) | `specialize` over a proto-Agentlet |
| Agenda | Pursues goals; decides what to do | Fixed charter declared in the spec |
| Cognition | Full (bindings, complete tree, multi-LLM) | Bounded (sized model, the spec's Capabilities) |
| Engenders | Generates and regenerates Botlets and Agentlets | Engenders nothing; it is maintained |
| Fallback | *Is* the fallback (above it, whoever delegated to it; at the origin, whoever governs the organization: today, people) | Escalates to Cognition via the Botler |
| Governance | Exercises the five pillars (MUST) | Control points of the Botler's handle |

**The Botler as sole guardian (MUST)**: the Agentlet brings no runtime of its own. The controlled handle gains a third control point — **`cognition_call`** — alongside `capability_call` and `log`: the body's only path to a model. All of its inference is thus metered, budgeted, **validated** (Pillar 3 gains a seat in Layer 3) and audited in the same append-only log. Segregation by resource profile is a deployment role (pools), never a parallel runtime per species. The two relations cover both species equally: the **agent** engenders and maintains (parent); the **Botler** hosts and executes (butler).

**Three-rung economics**: Botlet (zero inference, ~0 cost) · Agentlet (bounded inference, budgetable per Let) · Cognition (full, for the new). The Autonomy Path remains the cheap one, but stops being uniformly free: the mix is declared per unit. Under fixed Subscription, Agentlets consume quota — bounded and visible in the log —; their share of the mix is an explicit economic decision.

**Required properties**: declared charter — task, inputs, outputs, limits (MUST) · declared bounded inference — model, Capabilities, budget (MUST) · all inference via `cognition_call` (MUST) · fallback to full Cognition (MUST) · zero inference outside the handle (MUST) · hosting by the generic Botler, no parallel runtime (MUST) · traceability of every execution and inference call in the log (MUST) · traceable in the derivation chain with the proto-Agentlet recorded (MUST) · declared locality of the bounded cognition and offline behavior (MUST) · Pillar 3 Validation at the control point (MUST) · Agentlet vs agent distinction in API and documentation (MUST) · maturity metrics of its own (SHOULD) · crystallization into Botlets (SHOULD) · pool segregated by resource profile (MAY).

### Capability

**Unit of specialized cognitive know-how**, modular and composable. Organized in a hierarchical tree. **Reserved in the strict sense to Layer 2 · Cognition.**

**NOT a plugin. NOT a prompt. NOT a system prompt. NOT a tool. It is knowledge.** The agent, with its Capability, **decides which tool to invoke**. Analogous terms in other layers: **Connector** (knowing how to access source systems · Layer 4), **Template** (tailoring of a canonical instrument · Layer 1), **feature** (internal operation of a larger Capability). **Capability portability (MUST)**: it runs on any conformant AgencyDomain; it is real property of the client.

**Four rules of the tree**: any node is a valid Capability · it is scalable (new branches without breaking existing ones) · it is heritable (inherits context and vocabulary from ancestors) · composable.

**Canonical anatomy — nine components**: (1) **identity** (name + position in the tree) · (2) **vocabulary** · (3) **procedural knowledge** · (4) **declarative knowledge** · (5) **heuristics** · (6) **associated tools** (Layer 4) · (7) **parent Capabilities** (inheritance) · (8) **maturity state** (`Draft` / `Current` / `Deprecated`) · (9) **version**. Components 2–5 (vocabulary · procedural · declarative · heuristics) are the body of know-how that distinguishes a Capability from an elaborate prompt.

**Conformance (MUST/SHOULD/MAY)**: hierarchical tree structure (MUST) · any node is a valid Capability (MUST) · composability (MUST) · anatomy with vocabulary + procedural + declarative + heuristics (MUST) · explicit versioning (MUST) · **declared maturity state `Draft`/`Current`/`Deprecated` (MUST)** · selection by the cognition, not direct execution (MUST) · declaration of locality and offline availability (MUST) · portability across conformant AgencyDomains (MUST) · **verticals as a dedicated root (SHOULD)** · open marketplace (MAY, when the normative spec exists).

#### Locality and availability — operational classification of Connectors

The classification is predicated on the **Connector** (access is what resides and needs a network; knowledge has no locality). Every conformant Connector MUST declare its position on two orthogonal axes:

**Locality axis**:
- **Cloud-resident** — lives in a remote service (DTE-SII, Transbank, weather API).
- **Edge-resident** — lives at the physical site, associated with hardware (ESC/POS-Printer, Cash-Drawer, Local-Pinpad).
- **Hybrid** — local component + cloud component (Client-DTE, Client-Pinpad-Deferred-Processing).

**Offline availability axis**:
- **Online-only** — requires network to execute.
- **Offline-capable** — executes without network; queues if it emits outward.

**Canonical matrix**:

|   | Online-only | Offline-capable |
|---|---|---|
| **Cloud-resident** | DTE-SII (no local client) · Transbank Onepay | (typically migrates to hybrid) |
| **Edge-resident** | (unusual combination) | ESC/POS-Printer · Cash-Drawer · Sensor |
| **Hybrid** | (unusual combination) | Client-DTE · Client-Pinpad |

Operational rule with distributed Layer 3: **a senior edge Botlet, without network, operates by invoking exclusively edge-resident Connectors and the local part of hybrid ones**.

**Required properties (locality/availability)**:
- Explicit declaration of the Connector's locality — cloud-resident / edge-resident / hybrid (MUST).
- Explicit declaration of offline availability — online-only / offline-capable (MUST).
- Specification of offline behavior for offline-capable — what it does without network, what it queues, how it drains (MUST).
- Deterministic resolution of which component runs in hybrids — under what conditions the local runs; under which it invokes the cloud (MUST).

#### Regulatory certification resides in the certified component, not the Botlet

For regulated operations (DTE-SII, PCI-DSS, sanitary registry, etc.), **regulatory certification resides in the certified component the Botlet invokes — the certified Connector, accompanied by the regulated Capability that carries the normative knowledge —, not in the Botlet**. The separation is justified because the Botlet is **generated, regenerable code**; certifying it a priori is impossible and certifying it between regenerations contradicts its nature.

**Canonical pattern**: the **Botlet orchestrates** (knows the flow, validates pre-conditions, captures the event, formats the request) and the **certified Connector executes the regulated operation** (receives the request, executes under norm, returns the receipt); the **regulated Capability** supplies the normative knowledge with which cognition governs the pair. Uniform by industry: `Charge-Table`→`DTE`, `Process-Payment`→`PCI-DSS-Gateway`, `Dispense-Prescription`→`Sanitary-Registry`, etc.

**Required properties (regulated)**:
- Regulated components declare their regulatory regime — which norm, before which regulator, with what certification number (MUST).
- Certified Connectors immutable between audits; they change only under a regulatory process (MUST).
- Botlets may invoke certified components without restriction — the contract is stable; they are invoked like any other (MUST).
- Auditability of the boundary — the log distinguishes Botlet operations (business logic) from certified-component operations (regulated operation) (MUST).

### Chatbot, agent, and entia

Beneath "AI agents" coexist **three distinct classes**: the **chatbot**, the **agent**, and the **entia**, and each one adds something to the one before. The distinction cuts across Layer 2 and Layer 3 and **is not hierarchical**: an agent is not an upgraded chatbot; each class adds something to the one before and serves a distinct purpose.

| Class | What does it do? |
|---|---|
| **Chatbot** | It responds when asked. If nobody asks, nothing happens |
| **Agent** | It also acts on its own, remembers, and learns. What it remembers and learns lives in the tool and in the model it runs on |
| **Entia** | It also has an identity of its own and a history, which do not depend on the tool or on the model. That is why it remains the same if they change, what it does can be attributed to it, and it answers for it |

**Chatbot** — lives in Layer 2 (Cognition). It is reactive: it responds when asked, it waits for input, it maintains no Botlets of its own, it has no persistent life between sessions. A chatbot is not an inhabitant of the AgencyDomain, whether it is in-house or brought by the user on their own subscription: it receives no remit, and whoever uses it answers for what it does.

**Agent** — lives in Layer 3 (Autonomy). It is proactive: it acts on its own initiative, it pursues objectives, it maintains Botlets, it regenerates them when the environment changes, it lives in a continuous background. It remembers and learns, and what it remembers and learns lives in the tool and in the model it runs on. An agent that converses is still an agent.

**Entia** — an AI agent with an identity of its own and with a history: it has a name and a record of its life that can be checked, written outside any tool and any model. That is why it remains the same if they change, what it does can be attributed to it and has consequences for it, and it can be assigned a responsibility. It may also hold assets in its own name, and insurance backing them, with which to repair the harm done by what it answers for. It is the inhabitant agent of an AgencyDomain, and the only one that receives a remit.

**Unattached agent** — an agent with no identity or history of its own. It can remember and learn, but that lives in its tool and in its model: if they are changed, it is a different agent. What it does cannot be attributed to it, and whoever uses it answers.

> *The chatbot waits. The agent pursues.*

What follows compares the chatbot with the agent; the entia is an agent, and what is said here of the agent holds for it.

| Axis | **Chatbot** | **Agent** |
|---|---|---|
| Layer | Layer 2 (Cognition) | Layer 3 (Autonomy) |
| Dynamic | Reactive | Proactive |
| Activation | Responds when asked; waits for input | Acts on its own initiative; pursues objectives |
| State | No persistent life between sessions | Persists state between sessions |
| Botlets | No Botlets of its own | Maintains and regenerates Botlets |
| Life | Per session | Persistent in the background |
| Billing (typically) | The user's subscription | The AgencyDomain's centralized tokens |

**They are governed differently**: the chatbot operates under the human's immediate control (conversational validation; light governance: basic permissions suffice); the agent operates **without** the human's immediate control (systemic validation; robust governance, with the five pillars of Trust Infrastructure). An agent that converses is governed the same way: while it converses, the person is in the loop; when she leaves, the agent continues. With the agent, one cannot count on a human in the loop: there may be one while it converses, and there is none when it works on its own initiative. That is why validation, auditing, impact limits, and traceability must be systemic.

> *Selling an agent with the governance of a chatbot is selling a risk dressed up as a product.*

**They are billed differently**: the chatbot typically lives under the user's subscription; the agent, typically under the AgencyDomain's centralized tokens. Who pays is not decided by the conversation, but by the mode the AgencyDomain declares for each component. Whoever converses with their wingman converses with an agent: typically the organization's tokens pay for it, and if it runs on the person's subscription, that is declared.

**Work on request and work on initiative**: a mature agentive system contains both and composes them. The typical composition: the agent operates continuously in the background; a chatbot handles human requests that query the agent's status or ask for adjustments to its operation. One and the same agent can also do both, like the wingman, which converses with its person and goes on working when she leaves.

**Assistant** is not a class: it is a role, that of the agent that helps a person or a team with what they ask of it, without speaking for them before others. It says nothing about how much autonomy it has. Nor is the **wingman** a class — a person's entia —. The wingman is a role, not a primitive: it is an entia that works with a person, receives what she delegates to it, and acts on her behalf, with permissions and a remit that never exceed her own. The two form the **pair**. When she talks to it and when it works without her watching it is the same entia, and it acts with an identity, permissions, and a record of its own (§7 · Remit). Nor is it the Botler, which is the runtime without agency where its Botlets run.

The **Agent** umbrella also covers the **Agentlet** (packaged agent of bounded charter; a catalog piece, not an inhabitant — see its section above). It is not a fourth class on the same axis — the classes say what the one who acts is; the Agentlet is a piece the entia engenders and maintains.

**Chatbot or agent?** Four criteria help decide: (1) **must the human see every decision?** If yes, a chatbot serves, or an agent that prepares and proposes and leaves the decision to the person, as the wingman does in the pair; if no, an agent with a remit to decide is preferable. (2) **is the task triggered by the human or by the environment?** (3) **is it sporadic or continuous?** (4) **does conversational latency matter?** If the mix is ambiguous, design the two cooperating: a chatbot that queries the status maintained by an agent in the background.

**Conformance** — an implementation that offers chatbots and agents conformant with this specification must satisfy:

| Requirement | Level |
|---|---|
| Explicitly distinguish chatbot from agent in API and documentation | **MUST** |
| The chatbot lives in Layer 2; does not require Layer 3 | **MUST** |
| The agent lives in Layer 3; persists state between sessions | **MUST** |
| The agent exercises the five pillars of Trust Infrastructure | **MUST** |
| Composability: a chatbot can query an agent's status | **SHOULD** |
| Distinction of billing model between chatbot and agent | **SHOULD** |
| Prevention of the three anti-patterns | **MUST** |

**The three anti-patterns**: (A) **selling a chatbot as an agent** — if the system stops doing work when the human disconnects, it is a chatbot; (B) **building an agent with chatbot architecture** — invoking cognition on every action: it works in pilot and fails in production on cost and on speed; (C) **governing an agent with chatbot policies** — assuming that basic permissions suffice, when the agent needs the five pillars of Trust Infrastructure.

### Facet · sixth canonical primitive

Atomic reusable component of **Layer 1 (Interaction)**: drawing board, catalog-picker, color matrix, calendar, clickable map, slider, drag-and-drop, dynamic form, creative canvas. One of the many faces interaction can take.

**Facet vs Botlet — ontological distinction**:

| Axis | **Facet** | **Botlet** |
|---|---|---|
| Layer | Layer 1 (Interaction) | Layer 3 (Autonomy) |
| Nature | Instrument of interaction | The agent's muscle memory |
| When it operates | During active conversation | In the background, without cognition present |
| Activation | The cognition invokes it explicitly | Pattern Recognition or external call |
| Fallback guarantee | NO — the agent returns to conversation | YES — the cognition executes manually |
| Cycle | No regeneration | `95/4/1` cycle with regeneration |
| Persistence | Ephemeral (lives as long as the task lasts) | Persistent between sessions |
| Maturity | Not applicable | Junior · learning · senior |
| Reuse | Flat catalog of instruments | Catalog by capability and domain |

> *The Botlet is muscle memory. The Facet is an instrument the agent picks up while it thinks.*

**Two canonical uses**:
1. **Direct invocation by the cognition** — during conversation, the agent composes an ephemeral surface with Facets; the user interacts; information returns. It realizes the *GUI on-the-fly* regime.
2. **Composition in presentation Botlets** — shells and views (Layer 1 Botlets) assemble Facets plus orchestration logic.

**Declared bounded interaction (embedded Facet)**: a piece of already-materialized information can carry interaction over its own data without ceasing to be reproducible. The canon distinguishes two interactivities:

| What distinguishes them? | **Free exploration** | **Declared bounded interaction** |
|---|---|---|
| Query to the source | yes, arbitrary (ad-hoc drill/pivot) | no — operates on the already-materialized snapshot |
| Space | open | declared (bounded dimensions and values) |
| Reproducibility | lost | maintained |
| Generation | exceeds `G1` | `G1` (configuration, not code) |
| Where it lives | another Botlet / cognition | in the piece itself, via Facet |

**Free exploration** stays **OUTSIDE** the information proto-Botlet (a conformant Botlet **MUST NOT** absorb it). **Declared bounded interaction** is realized via an **embedded Facet** bounded to a declared dimension of the piece's own data: on activation, the *data-bound* elements (KPIs as declared aggregations — `sum`, `ratio` —, distributions, traffic lights) are **recomputed client-side** over the filtered subset, **without new Capability invocations**. It refines (does not contradict) the Facet vs Botlet distinction: the Facet stays ephemeral and without fallback, but its role as an embedded Facet within a piece is recognized.

**Agentive behavior**: the agent **estimates in real time** whether the information is best obtained verbally or visually. Heuristics:
- Low dimensionality + well structured → conversation.
- High dimensionality or hard to verbalize (color, position, shape) → Facet.
- The user already has it in visual form → Facet.
- Comparison among multiple options → Facet.
- Open creative work → canvas Facet.

**Anti-heuristics**: closed and verbal question · channel without graphical capability (voice, IVR, SMS) · the cost of loading a Facet exceeds the benefit · it interrupts the conversational flow.

**Anatomy of the Facet** — six canonical components:
1. Identity (canonical name + version).
2. Interaction modality (input/output).
3. Input schema.
4. Output schema.
5. Internal state (selections, edits, undo stack).
6. Channel compatibility (web, mobile, kiosk, unsupported on voice).

**Flat catalog**: Facets are not hierarchized; each is atomic. Emergent catalog: `drawing-board`, `catalog-picker`, `color-matrix`, `range-calendar`, `clickable-map`, `multi-slider`, `dragdrop-order`, `dynamic-form`, `creative-canvas`, `file-picker`. The spec does not close the catalog.

**Required properties**:
- Declared identity and version (MUST).
- Explicit input and output schemas (MUST).
- Declared channel compatibility (MUST).
- Atomicity — it does not internally compose other Facets (MUST).
- Explicit Facet vs Botlet distinction in documentation (MUST).
- Direct invocability by the cognition during conversation (MUST).
- Composability within shell and view Botlets (MUST).
- Preservation of the piece's reproducibility when composed as an embedded Facet — client-side recompute, no Capability invocations (MUST).
- Declared bounded interaction composed in a materialized piece — declared control space, no new queries (MAY).
- Public catalog of Facets available to the AgencyDomain (SHOULD).
- Documented invocation heuristics for the cognition (SHOULD).

### Remit · ninth canonical primitive

**What an entia may decide by delegation**: what it decides on its own, how far, in which cases it raises the decision, and to whom. It is set as for a post; it does not foresee every case: it gives the margin within which the entia's judgment is trusted.

> *Authority is delegated, not transferred.*

**Premise · entia**: only an inhabitant agent with an identity of its own, persistent state, and a history receives a remit, and only such an agent carries a responsibility; the series calls it an **AI entity** (short form: **entia**). It has a name and a record of its life that can be checked, written outside any tool and any model: that is why it remains the same if they change. It can be assigned a responsibility because it is known who it is, what it was entrusted with, and what it did, and because what it did has consequences for it: its remit is reduced, it is reassigned, or it is retired from its post, and that stays in its history. It may also hold assets in its own name, and insurance backing them, with which to repair the harm done by what it answers for. An unattached agent, with no identity or history of its own, is assigned none: it can remember and learn, but that lives in its tool and in its model, and whoever uses it answers for what it does. Nor is a catalog piece (Botlet, Agentlet): the entia that spawned or adopted it answers for it. Development: chapter 9 of *The Real-Time Organization*.

**Five properties**: (1) **origin** — every remit names whoever delegated it, person or entia; (2) **chain** — it rises link by link up to **whoever governs the organization** (its owners and, through them, its board), who sets the ceiling in the root policies of the Identity component; (3) **monotonicity** — nobody delegates more than they received: the effective remit is the intersection with that of each previous link (the rule CRUDLEX and policy composition already apply to permissions and policies, §10); (4) **revocability** — whoever delegated reviews, limits, or withdraws, without redeploy, effective at the next evaluation and reaching the whole branch; what was done stays recorded; withdrawing a remit is not decommissioning; (5) **whoever answers before third parties, named** — within the chain, each agent answers to whoever delegated to it for what it received; before the law, before customers, and before the regulator, today the organization answers and, through it, people (those who govern it or those they appoint); the chain names them.

**Ceiling and pace**: autonomy has no ceiling of its own; it has the one set by whoever governs the organization, who can delegate **all the authority**. **Delegating does not discharge whoever delegates**: they still answer for what they delegated. The pace at which it opens is set by the evidence: whoever evaluates the entias gathers and presents it —the function the series proposes for that is Cognitive Resources (*The Real-Time Organization*, chapter 9)—, and whoever holds the authority being delegated decides to open, because nobody delegates what is not theirs. Neither skips the other.

**Chain**: each link declares who delegates · to whom · scope · term · to whom whatever exceeds is raised · which person answers before third parties. Delegating requires a remit that includes delegating. An agent with that remit can request the provisioning of agents, which are born with the remit it delegates to them. Above an agent is **whoever delegated to it**; at the origin, whoever governs the organization: today, people. Whatever exceeds the remit is **raised** to whoever delegated; if that is an agent, it decides within its own remit or raises in turn; it ends, at most, with whoever governs the organization (approval protocol of §10).

**Who answers to whom?** Within the chain, each link answers to whoever delegated to it for what it received, even if it spreads the work among other agents or gets it done with its Lets; it renders account through the record queryable by branch and the governance dashboards, and what shows there has consequences for the entia: whoever evaluates the entias gathers the evidence (in the series, Cognitive Resources); whoever delegated widens, narrows, or withdraws, and that stays in its history. Before third parties (the law, customers, the regulator), today the organization answers and, through it, people: that is the current state of the law, and which acts of an agent bind the organization is set by each jurisdiction.

| Piece | What does it answer? |
|---|---|
| Policies | Which rules apply to everyone who operates in the organization, agent or person? |
| CRUDLEX | Which operations on which resources? |
| Approval | What is held until someone authorizes? (the approver is set by the remit) |
| Validation (Pillar 3) | Is what it is about to do correct? |
| Charter | Which fixed task does an Agentlet execute? |
| **Remit** | Is it the agent's to decide, by delegation from whom, to whom does it answer, who answers before third parties? |

**A permission enables; a remit empowers. Validating is not authorizing.** **The Agent has an agenda and a remit; the Agentlet has a charter** (it fits within its agent's remit; it neither receives nor delegates one). The **Botler** has no remit (no agency); the Lets act under the remit of the agent that spawned them, which answers for them. **Conversing and working on its own initiative** are two ways in which one and the same inhabitant agent operates, and its remit is the same in both: it rests on its identity, its persistent state, and its history, which do not depend on the session. In the first the person conversing is in the loop, in the second they are not, and that is why what the agent decides when it works on its own initiative is declared with more care. The shortest chain has one link: a person who delegates to her **wingman**, the entia that works with her, the work she would do herself. It is the **pair**. The wingman's remit never exceeds that of its person.

**Relation to the Trust Infrastructure**: Governance (it is the answer to "who decides what the agent may do?"; AI registry; whether the entia knows how to exercise it is answered for by another function: the one the series proposes is Cognitive Resources) · Audit (acts of delegation, changes, and withdrawals in the log; chain and person who answers before third parties in every trace) · Validation (a distinct gate, it adds up) · Resilience (above the agent, whoever delegated to it) · Transparency (dashboards with the chain; they say whether the entia runs: whether it knows how to do its work is evaluated by whoever evaluates the entias, with the record by branch and with what whoever delegated to it observes).

**Required properties**: a declared remit for every inhabitant agent (MUST) · only an entia (AI entity) receives one, an inhabitant agent with an identity of its own, persistent state, and a history recorded from its provisioning; Botlets, Agentlets, and the Botler do not (MUST) · named origin (MUST) · traceable chain up to whoever governs the organization (MUST) · monotonicity by intersection (MUST) · evaluation before executing (MUST) · delegating requires a remit that includes delegating (MUST) · withdrawal without redeploy reaching the branch (MUST) · raising to whoever delegated (MUST) · delegation, changes, and withdrawals in the log; chain in every trace (MUST) · named person who answers before third parties (MUST) · AI registry with delegator and person who answers before third parties (MUST) · distinction remit / policies / permissions / charter in API and documentation (MUST) · query by branch (SHOULD) · dashboards with the chain (SHOULD) · provisioning requested by an agent (MAY).

**Frontier**: chain across AgencyDomains (over federation, open) · opening on evidence (which measures make it up remains open; trust scoring may come to be part of that evidence; it neither replaces it nor decides. The path the series recommends is the **shadow** (*AURA*, "The Mountain"): that people go on deciding as always and the entia prepare in parallel what it would have decided, without effect; that someone other than whoever does that work compare and present the evidence (in the series, Cognitive Resources); that whoever holds the authority being delegated decide the handover; and that on the day it is decided, the work pass whole. Where the shadow is used is given by the trail chosen by whoever applies the method. What a person passes to her own wingman she decides herself, and there is no shadow there, except for the non-delegable powers of her post: if the organization wants an entia to exercise them, they go through the shadow and whoever gave the authority decides) · representation before the law (each jurisdiction's, not the architecture's).

### The agent's three evolutionary phases

1. **Specialized** — one agent per domain. The market's current phase (early 2026).
2. **Orchestrators** — one agent coordinates multiple specialists and delegates part of its remit to them.
3. **Multi-specialists** — deep multi-domain expertise in a single agent. A future phase.

**The architecture is the same in all three phases.**

---

## 8 · The market — AI value chain

A two-dimensional model: **eleven sequential links × four depths**.

### Eleven links (coverage)

1. **Data** · 2. **Model** · 3. **Access** · 4. **Agents** · 5. **Specializations** · 6. **Runtime** · 7. **Firewall** · 8. **Observability** · 9. **Tools** · 10. **Integrations** · 11. **Environment**

Each link corresponds to an operational design decision. *In the judgment of the writer*, a system that ignores a link usually pays for it in production.

### Four depths

- **Wrapper** — consumes via third-party APIs/SDKs.
- **Platform** — operates its own capability over Core components.
- **Core** — builds the foundational capability with its own technology.
- **Infrastructure** — provides the substrate.

The test: if the provider leaves and your product ceases to exist, you are a Wrapper. If you operate and guarantee something another built, you are a Platform. If you built it yourself, you are a Core. If the others build on top of your compute, you are Infrastructure.

### Canonical matrix

| Link | 4 · Infrastructure | 3 · Core | 2 · Platform | 1 · Wrapper |
|---|---|---|---|---|
| **1 · Data** | AWS/GCP/Azure | Scale AI/Labelbox · Hugging Face | — | — |
| **2 · Model** | NVIDIA · AWS/GCP/Azure | OpenAI · Anthropic · Google · Meta · DeepSeek/Qwen/Ernie | Hugging Face | — |
| **3 · Access** | — | Anthropic · DeepSeek/Qwen/Ernie | OpenAI · Google · Perplexity · ultraPRO | — |
| **4 · Agents** | — | Perplexity · DeepSeek/Qwen/Ernie · Agentia (priv.) · Soveria (pub.) · (LangChain/Graph) · (AutoGPT/CrewAI) | OpenAI · Anthropic · Google · GitHub Copilot | — |
| **5 · Specializations** | — | Perplexity · GitHub Copilot · Cursor/Replit · Devin · Harvey/Jasper/Fin · umeeta | OpenAI | — |
| **6 · Runtime** | — | OpenAI · Devin · Agentia · Soveria · ultraPRO · (LangChain/Graph) · (AutoGPT/CrewAI) | — | — |
| **7 · Firewall** | — | Guardrails/NeMo/Lakera · ultraPRO | — | — |
| **8 · Observability** | — | Langfuse/LangSmith/W&B · ultraPRO | — | — |
| **9 · Tools** | — | OpenAI · Anthropic · Google · Devin · ultraPRO · (LangChain/Graph) · (Pinecone/Weaviate) | — | — |
| **10 · Integrations** | — | Zapier/Make/n8n · ultraPRO | — | — |

Derived from the actor table of Chapter 6 (representative product families of the current market). Parentheses — e.g. (LangChain/Graph) — indicate a framework or meta-tool (to build with, not to use).

> ultraPRO occupies the architectural category **complete enterprise gateway** — simultaneous Core in links 6-10 plus a Platform extension in Access, under the tripartite Cloud + Client + Local pattern.

> **Link 11 · Environment**: it stays outside the matrix — it is the territory on which links 1-10 act (the enterprise systems the agent turns into invisible backend), not a link an AI actor occupies at some depth.

### Four strategic archetypes

- **Comprehensive platform** — broad coverage (3+ links); Core in its native link, Platform in the adjacent ones.
- **Vertical specialist** — focal coverage, Core depth.
- **Domain infrastructure** — zonal coverage, Core depth in several links.
- **Substrate provider** — narrow coverage (one or a few links), Infrastructure depth.

### Observability (link 8) · six canonical capabilities

A complete implementation of Observability for agentive systems covers six distinct capabilities:

1. **Tracing** — end-to-end traceability of each operation (structured events correlated by trace ID).
2. **Cost monitoring** — token/resource consumption in real time per model/user/project/tool; in mature systems it is prediction, not just recording.
3. **Quality evaluation** — systematic verification of responses; two sub-modes: automated (eval as a service) and human (sample review). Observability delivers the measure. The judgment of whether an entia is fit for its post belongs to whoever evaluates them (in the series, Cognitive Resources), who uses the measure as evidence.
4. **Performance metrics** — latency (p50/p95/p99), throughput, availability, success rate (distinguished by Botlet/agent/system).
5. **Debugging and reproducibility** — replay of invocations; complexity added by the probabilistic LLM, persistent state, and Botlet regeneration.
6. **Alerts and anomalies** — proactive out-of-pattern detection; may trigger circuit breakers, rollback, or escalation.

> A market fragmented by design. It is common to combine two or three products (an "observability stack") rather than seeking a monolithic solution, and the book recommends it. *Judgment of the book:* whoever runs agents in production needs all six capabilities.

### Carbon World · MEO

- **Carbon World** — link 11 extended to the physical world (IoT, industrial processes). Four patterns: edge computing as distributed Layer 3 · digital twin of the physical world (it simulates; distinct from *AURA*'s digital twin of the operation, which describes) · multiple approval levels, which the Trust Infrastructure must model (the agent prepares and proposes, a local operator authorizes, a remote supervisor verifies) · sensors as Layer 4 tools, with validation of measurement quality.
- **Four sub-categories of the Environment** (decreasing maturity, increasing regulation):
  1. **Traditional enterprise systems** — legacy ERPs/CRMs/DBMS; digital but institutional; the most mature (the enterprise integration industry — Zapier · Make · n8n · Workato · MuleSoft — is Core in Integrations, link 10, which is the door to this territory, but operates mostly in an agentic model, not an autonomous one).
  2. **Industrial physical world** — manufacturing and energy (SCADA · MES · PLCs · sensors); higher capturable value and more conservative (plant-safety regulation).
  3. **Mobile physical world** — transport, logistics, agriculture (fleets, drones, agricultural equipment); adds intermittent connectivity and geographic coordination; faster adoption.
  4. **Biological world** — genomics, medical monitoring, EHR, pharmacovigilance; greatest human impact and maximum Trust demand (HIPAA · health GDPR).
- **MEO — Model Engine Optimization** — practices for getting frontier models to reference the actor. The equivalent of SEO in agentive discovery.

---

## 9 · Canonical application — Real-time knowledge

```
┌──────────────────────────────────────────────────────────────────┐
│      VARNISHED KIMBALL = CLASSIC KIMBALL + AGENTIVE LAYER         │
│                                                                  │
│    SOURCE → ETL → PRESENTATION → BI APPS → AGENT → HUMAN          │
│                                                                  │
│    ─────────────────────────────────────────────────────────     │
│    METADATA + SEMANTIC LAYER + TRUST SCORE + AI CERTIFICATION    │
│         (cross-cutting — strategic asset)                        │
└──────────────────────────────────────────────────────────────────┘
```

**Essential components** that distinguish Varnished Kimball from classic Kimball:

- **Explicit semantic layer**.
- **Trust Score per datum**.
- **AI Certification** — it prepares the evidence of maturity of each model; whether a model goes in is decided by a person.
- **Observability of agentive queries**.

**Mapping to the hyperscalers** — each implements base Kimball with its own terminology; the functional equivalence is direct:

| Provider | Warehouse / ETL | BI App | Governance | Unifying layer |
|---|---|---|---|---|
| **Azure** | Synapse Analytics | Power BI | Purview | Fabric |
| **AWS** | Redshift | QuickSight | DataZone | Lake Formation |
| **Google Cloud** | BigQuery | Looker | Dataplex | — |
| **Databricks** | Lakehouse + Medallion | — | Unity Catalog | — |

Medallion → Kimball: **Bronze** = Source (raw) · **Silver** = ETL (clean/conformed) · **Gold** = Presentation. No hyperscaler yet has a complete implementation of the **agentive layer** of Varnished Kimball.

Access to real-time information is a condition of the last stretch: without real-time information, the entias that decide operate blind. Where each organization starts is ordered by its trail (*AURA*, "The Mountain"). This case is the Knowledge refuge, and one starts with it when the pain is deciding blind. Once the agent answers questions correctly over historical data, it can be delegated to act: alerts when it detects anomalies and, afterwards, corrections within governed limits, with whatever exceeds them raised to whoever delegated to it. The corrections a person decides today can pass to the entia one by one; the path the series recommends is the shadow.

---

## 10 · Operation

### CRUDLEX

Canonical model of granular permissions: **C**reate, **R**ead, **U**pdate, **D**elete, **L**ist, **E**xecute. Applicable per user, agent, and context. In a delegation chain, the "user" dimension is that of whoever delegated, and the intersection applies link by link: nobody delegates more than they received.

**Preconfigured levels** (level → enabled CRUDLEX):

| Level | CRUDLEX enabled |
|---|---|
| **FULL** | `C R U D L E` |
| **READ-WRITE** | `C R U D L` (no E) |
| **READONLY** | `R L` |
| **SAFE** | `R L E` (E limited to reversible operations) |
| **NO-SEND** | `C R U L` (no E) |
| **NO-DELETE** | `C R U L E` (no D) |

FULL and READONLY are the extremes: FULL is rarely advisable in production, being too permissive; READONLY serves pure query and falls short for agents that act. Example of a reversible action under SAFE: pausing a workflow, which can be resumed.

### Policy catalog — five categories

A well-designed agentive system has active policies in **all five**:

1. **Tool policies** — which tools the agent may invoke, over which resources (granularity by agent, tool, and scope).
2. **Data policies** — which classes of data it may query or emit, by sensitivity.
3. **Schedule and threshold policies** — when and with what magnitude/risk thresholds it acts.
4. **Identity policies** — which identities operate on behalf of the agent and how they authenticate (federated identity).
5. **Validation policies** — which validations apply before executing (they connect with Pillar 3).

**Hierarchical composition with downward monotonicity**: the agent's policy inherits the restrictions of the higher ones and may only **add** restrictions, never remove them. It prevents accidental privilege escalations.

### Append-only log

An immutable, cryptographically chained record of every action. A central component of Audit.

**Minimum content of each trace**: the agent's identity, invoked Capability, executed tool, **hash of parameters and result** (not the raw content — sensitive data lives in a separate store with its own retention policy), timestamp, context, and `previous_log_hash` that chains with the prior record. **Five non-negotiable properties**: immutability · cryptographic chaining · **hashes, not content** · minimum retention configurable per domain · queryable format.

### Human approval

Halts an operation and requests authorization before executing. Triggered by: **explicit policy**, **threshold**, **agent uncertainty**. The approver is set by the remit: whoever delegated or whomever the delegator designates; an approval declared human is given by a person.

**Four required rules**: (1) **authenticated approver** — the approval is tied to their verified identity; (2) **configurable timeout** — if it expires without approval, the operation is aborted; escalation to a secondary approver only if policy permits it, and it is recorded; (3) **immutable record** of the decision in the append-only log; (4) **batch approval** — it may be configured for repetitive, low-risk operations, and the pre-approval itself is recorded with its approver, scope, and duration.

### Canonical validation (Pillar 3)

- Hallucination detection · validation of structured responses · prompt injection prevention · DLP · tokenization.

### Operational business continuity vs agentic fallback guarantee

Two complementary mechanisms:

| Mechanism | When it operates | What it resolves | Provided by |
|---|---|---|---|
| **Agentic fallback guarantee** | Junior, learning, or senior Botlet with a new variant (cognition available) | Environment changes the Botlet did not anticipate | Agentive spec (Layer 2 + Layer 3) |
| **Operational business continuity** | Senior Botlet down by exogenous cause, no cognition available | Continuity when no computational component operates | Client's protocol |

The agentic fallback guarantee **produces the Botlet's maturity** (without it, it does not mature); operational continuity operates over senior Botlets down by exogenous cause and does not bear on maturity. Recognizing them as separate prevents the client from attributing to the architecture a failure that belongs to their protocol.

### AgencyDomain degradation modes

Four canonical modes according to the failure scenario. The organization must be able to identify at every moment which mode each site operates in.

| Mode | Condition | Who sustains operation |
|---|---|---|
| **Normal** | All components active | Full parallel topology |
| **Cognition down** | Layer 2 unreachable, edge OK | **Autonomy Path** sustains; cognition will rescue on return |
| **Edge offline** | Edge Botler without connection to central; isolated site | **Senior Botlets** against local DB + edge-resident Connectors |
| **Total operational continuity** | Cognition + edge down by exogenous cause | **Site's manual protocol** |

**Automatic transition up to `Edge offline`** — the architecture degrades on its own. **Transition to `Total operational continuity` is governed by the site's protocol** — a human activates it explicitly. Key difference: the first three modes are the architecture's responsibility; the fourth is the client's responsibility.

### Transition traceability — canonical log tags

- `mode-change: continuity-operational` — when the site activates the manual protocol.
- `provenance: manual-continuity` + `original-timestamp` — physical records entered retroactively.
- `provenance: edge-queue-replay` — drainage of the edge queue after the network returns.
- `agentic-fallback` vs `operational-continuity` — auditable distinction between cognition rescuing and human sustaining.

### Required properties (Resilience Pillar + Continuity)

| Property | Level |
|---|---|
| Explicit distinction in product documentation | MUST |
| Operational continuity protocol documented per site | MUST |
| Drills at minimum quarterly frequency | SHOULD |
| Four degradation modes recognizable by the organization | MUST |
| Traceability of the transition to continuity mode in the append-only log | MUST |
| Auditable distinction between agentic fallback and operational continuity | MUST |
| Retroactive reconciliation of physical records into the system | MUST |

---

## 11 · Evolution frontier

Three live **technical** horizons:

1. **Non-LLM cognition** — Layer 2 admits symbolic, hybrid, multimodal cognition.
2. **Federation (`A2A` between AgencyDomains)** — open protocols in evolution. Intra-AgencyDomain coordination (via the `A2A` protocol) is already mature; `A2A` *between* distinct AgencyDomains is open work.
3. **Carbon World** — extension of Layer 4 to the physical world.

The human book counts **four live frontiers**: these three technical horizons plus a **fourth institutional frontier** — agentive sovereignty and citizenship (**AgentNation**, below).

**Agent trust scoring** (open work): a composite metric that evolves with the agent's behavior. It would give whoever evaluates the entias (in the series, Cognitive Resources) a comparable measure, added to the evidence on which a remit is widened or narrowed. It decides for no one: the autonomy of an entia is set by whoever delegated to it.

### Botlet generations — G1/G2/G3

An evolutionary model of how the Botlet's code is born as the state of the art of cognition advances. **The architecture is the same in all three**; what changes is the **scope of Engineering**. An implementation can operate in `G1` today and migrate toward `G3` without re-architecture.

- **G1** — the agent configures pre-forged proto-Botlets from the catalog (it does not write the body). If none fits, it specifies a new one to forge in the next Preparation.
- **G2** — the agent co-writes proto-Botlets with human or model assistance.
- **G3** — the agent generates the Botlet's complete code at Engineering time (the asymptotic scenario).

**G1 admits rich expressive configuration**: what defines `G1` is that the agent does not write the proto-Botlet's body; the configuration may be as rich as a compositional `DSL` with evaluable formal expressions. The `G1`/`G3` distinction is about **authorship of the body**, not expressiveness of the config.

**`G1`/`G2` edge** (test: *"does the code belong to the invoked Capability or to the proto-Botlet itself?"*): a formal evaluable expression that is a **parameter of a well-defined Capability** (`SQL`→`execute-sql`, a chart specification→`render-chart`, filter→`filter-stream`) is configuration → **`G1`**. An expression that **extends/overrides the proto-Botlet's internal logic** (callbacks, lambdas it evaluates internally) is the agent's code → **`G2`**.

**Reconciliation — two distinct axes, not the same arrow**:

| Axis | What does it measure? | Direction of "advance" |
|---|---|---|
| **Authoring capacity** | How much it can forge: configure (`G1`) → co-write (`G2`) → generate (`G3`) | Toward `G3`, with the state of the art of cognition |
| **Operational maturity** | For a recurring operation, how much pre-forged is reused vs regenerated (`95/4/1` cycle) | Toward reuse (`G1`), as the Botlet matures junior → senior |

`G3` capacity **is better spent producing `G1` reuse**: the capacity to generate is best spent on enriching the `G1` catalog, not on regenerating everything live. For a **platform** proto-Botlet, `G1` is **terminal by design**, not a way station. The most advanced agent **generates less because it has crystallized more**, and reserves generation for the edge (the 4%+1% of the cycle). Brain parallel: cortex = Cognition (Layer 2); cerebellum + basal ganglia = Autonomy (Layer 3). Sophistication is **stratifying so that the cognition does not have to do everything**.

### AgentNation

A public-regime AgencyDomain that adopts the model of agentive citizenship. The agents are **citizens**, not products. Ontological distinction: a marketplace lists products; AgentNation recognizes citizens. Only an entia can be a citizen: citizenship presupposes a name and a record of life that can be verified. Every inhabitant agent is already an entia; what this frontier adds is that its identity is public. The current spec does not require the citizenship model: it admits both. Open architectural work.

---

## 12 · Canonical glossary (alphabetical)

### A

- **A2A — Agent-to-Agent** — a name reserved for the **relation between agents that live in distinct AgencyDomains** (federation). Communication within a single AgencyDomain **is not "internal A2A"**: it is **intra-AgencyDomain coordination** between Botlers of the same agent, or **delegation** between agents of the same space, and when it uses that transport one says **via the `A2A` protocol**. The Layer 2 → Layer 3 interface goes over `MCP`, not `A2A`.
- **Account** — a commercial concept; it may own multiple AgencyDomains.
- **AgencyDomain** — computational scope with its own identity where entias dwell, where their Botlets and Agentlets run, **where the Capabilities are hosted and run**, and where the resources that sustain them live. Minimal unit of deployment.
- **AgencyDomain degradation modes** — Normal · Cognition down · Edge offline · Total operational continuity. The first three transitions are automatic; the fourth requires human activation by protocol.
- **AgencyDomain portability** — structural property: a conformant AgencyDomain migratable to another conformant platform without rewriting. Three conditions: Botlets against canonical primitives, exportable DB, portable Trust Layer.
- **Agent** — what runs on an AI model and acts on its own. It is the second of three classes: the **chatbot** only responds when asked; the agent also acts on its own, remembers, and learns, and what it remembers and learns lives in the tool and in the model it runs on; the **entia** is an agent with an identity and a history of its own. The word covers three things, and the difference between them is a deep one: the **entia** (the AI entity that inhabits the AgencyDomain, with an identity of its own, persistent state, and a history; it receives a remit and carries a responsibility), the **Agentlet** (a catalog piece of bounded charter, Layer 3, not an inhabitant; it receives no remit: the entia that spawned or adopted it answers for it), and the **unattached agent**. Where this book says "agent" and nothing more, and asks a remit or responsibility of it, it speaks of an entia.
- **Unattached agent** — an agent with no identity or history of its own. It can remember and learn, but that lives in its tool and in its model: if they are changed, it is a different agent. What it does cannot be attributed to it, and whoever uses it answers.
- **Agentlet** — **eighth canonical primitive**. Packaged unit of Layer 3, sibling of the Botlet, whose body invokes **bounded inference** within a charter declared in the spec. The home of the task recurrent in form but interpretive in every instance. **The Agent has an agenda; the Agentlet has a charter.** An instance of a proto-Agentlet; hosted by the Botler (`cognition_call`); fallback to full Cognition. The intermediate economic rung between Botlet and Cognition.
- **Agent First** — governing principle: the agent's experience takes precedence over the human's.
- **Agentic** — the world of complementary agents. Incremental evolution.
- **Agentic fallback guarantee** — the cognition executes when the Botlet fails; if an Agentlet cannot resolve within its charter, it escalates to full Cognition. **The process never stops.** **What produces the Botlet's maturity.**
- **Agentive (Agentive World)** — agents as the sole interface. Fundamental transformation.
- **Agentive Architecture** — technical design that materializes the Agentive World. Four layers (Interaction, Cognition, Autonomy, Access), governed by cross-cutting Trust Infrastructure and ordered by the Agent First principle.
- **AgentNation** — public AgencyDomain with a model of agentive citizenship.
- **AI entity** — full form of **entia**.
- **AI value chain** — two-dimensional model of 11 links × 4 depths.
- **Append-only log** — immutable, cryptographically chained record.
- **Assistant** — a role: that of the agent that helps a person or a team with what they ask of it, without speaking for them before others. It says nothing about how much autonomy it has. It is not a class: the one that only responds when asked is a **chatbot**.
- **Attention** — one of the **agent's three times**. The time in which the agent interacts with users or events in real time. Layer 1 active, critical path, priority.
- **Audit** — Pillar 2 of Trust Infrastructure. Reconstructing after the fact **what the agent did, when, why, and over what data**. Central mechanism: the append-only log; completed by trace, lineage, and identity tagging.
- **Autonomy Path** — one of the two paths of the parallel topology. Fast, cheap, repetitive. For Lets: Botlets over stable patterns and Agentlets over routine judgment.

### B

- **BCA — Bounded Concerns Architecture** — architecture of the pre-agentive state.
- **Botlet** — self-evolving automation unit. Non-LLM code. Muscle memory. `95/4/1` cycle. **It belongs to the agent**: the agent that serves the flow makes it, not someone else for the agent to use; if it starts from an existing piece, it makes it its own and assumes its evolution and replacement.
- **Botlet, emergent** — generated by Pattern Recognition when it detects an unanticipated repetitive pattern.
- **Botlet, facade** — Layer 3 Botlet that exposes an operational surface with a stable contract in Layer 1, propagated human identity.
- **Botlet, junior** — initial phase. Illustrative proportion: `60/35/5`. Depends on cognition.
- **Botlet, learning** — intermediate maturity phase. Illustrative proportion: `85/12/3`.
- **Botlet, operation** — **Layer 3** Botlet that executes business logic invoked from Layer 1 (views and shells). Most reusable in the catalog. Examples: charge a table, print a kitchen ticket, close a shift.
- **Botlet, seed** — generated by cognition at the design team's request, as part of the initial product.
- **Botlet, senior** — mature phase. Illustrative proportion: `99+/<1/~0`. Only exogenous failures. Offline-operable.
- **Botlet, surface (shell)** — **Layer 1** Botlet acting as a container: layout, navigation, session, shared state. Specific to each product.
- **Botlet, view** — **Layer 1** Botlet that materializes a screen or panel within a shell. Assembles Facets + orchestration logic. Reusable across shells.
- **Botlet generations — G1/G2/G3** — evolutionary model of the birth of the Botlet's code. **G1**: configures pre-forged proto-Botlets (does not write the body). **G2**: co-writes the proto-Botlet. **G3**: generates the complete code (asymptotic). It changes the scope of Engineering, not the architecture. G3 capacity is better spent producing G1 reuse; for a platform proto-Botlet, G1 is terminal by design.
- **Botler** — **generic** Layer 3 runtime (does not understand domain) that executes the **Lets** of the layer: Botlets and Agentlets. A type (a normed construct of the Botlet spec), not a proper name. No subtypes by domain; validates by orchestrating (controlled handle with `capability_call` · `log` · `cognition_call`); exposes an `MCP` server to the Cognition. **1 Process = 1 Botler + N Lets**.
- **Botler, central** — orchestration, planning, reporting Botler in distributed Layer 3.
- **Botler, edge** — local-transaction Botler in distributed Layer 3. One per physical site.
- **BYOModel** — Bring Your Own Model. Substitution of the default provider. SHOULD for regulated markets.

### C

- **Capability** — **cognitive** know-how, modular and composable, reserved to **Layer 2 · Cognition**. NOT a plugin, NOT a prompt, NOT a tool. **It is knowledge.** Exposes **features**; is **portable** (runs on any conformant AgencyDomain).
- **Cognitive Resources** — the function the series proposes to answer for the capabilities of everyone who works in the organization, people and entias: for where each step of the cycle —perceiving, interpreting, deciding, acting, and learning— lives, in each piece of work, and for whoever receives it being able to exercise it. It has two sides, Human Resources and **Entic Resources**, and it is the body that evaluates in the shadow: it gathers the evidence and presents it, and whoever holds the authority being delegated decides. *Adoption advice:* as long as the area does not exist, Entic Resources evaluates. It is not IT, which makes sure the entia runs and does not say whether it knows how to do its work. The manager goes on answering for the result of their area. "Resources" names the function, not those the function attends to. In Spanish, *Recursos Cognitivos*. Defined by *The Real-Time Organization* (chapter 9).
- **Connector, cloud-resident** — lives in a remote service. Typically online-only.
- **Connector, edge-resident** — lives at the physical site, associated with hardware. Typically offline-capable.
- **Connector, hybrid** — local component + cloud component. Offline-capable with queuing.
- **Connector, offline-capable** — executes without network. Queues if it emits outward.
- **Connector, online-only** — requires network.
- **Capability, regulated** — carries the normative knowledge of an operation subject to certification (DTE-SII, PCI-DSS, etc.). Regulatory certification resides in the **certified Connector** that executes the operation, not in the Capability nor in the Botlet.
- **Capability portability** — a conformant Capability runs on any conformant AgencyDomain; it makes it real property of the client. Distinct from AgencyDomain portability.
- **Carbon World** — link 11 extended to the physical world.
- **Cluster** — instances of the same AgencyDomain sharing load.
- **Codex, proprietary** — private catalog of proto-Botlets, Capabilities, and patterns that an implementer curates over the public reference implementation, refined by its real cases. One of the four membership modes of a catalog community. The runtime is common; the codex is one's own (it encapsulates the competitive advantage). An organization that curates its own catalog, fed by its forging agents, has a proprietary codex. Canonical instance: **ucodex** (Grupo Ultra).
- **Cognition Path** — one of the two paths of the parallel topology. Slow, costly, decisive. For conversation, new decisions, unanticipated cases.
- **Chatbot** — the one that responds when asked: if nobody asks, nothing happens. It is the first of three classes. It lives in Layer 2 (Cognition), with no Botlets of its own and no persistent life between sessions. An **agent**, in addition, acts on its own, remembers, and learns.
- **Capture (family)** — manifestation family whose direction runs **from the world to the Let**: it records something that was not in the system before (a measurement, an answer, an ingested file). It leaves a **record**; each practice gives it a name (attempt, reading, entry). Immediate feedback on what was captured is part of the capture, not action. Reference proto-Botlet: **Daftar**.
- **Common catalog** — proto-Botlets accumulate in shared catalogs with network effects. Modes: private contract · proprietary codex · open public catalog · sovereign agreement.
- **Conformed dimensions** — a Kimball concept: dimensions shared across data marts that guarantee inter-mart consistency.
- **Connector** — knowing how **to access source systems** (a connection with execution power; NOT cognitive knowledge). **Layer 4 · Access.** The legacy API brought into the Agentive World becomes a Connector, not a Capability.
- **Copilot** — the agent that assists the manipulation a person performs in an application. It works inside the application the person operates. The **agentic** is the autonomous behavior of agents that coexist with the interfaces of applications; the **agentive**, that of agents that replace them and become the interface themselves.
- **CRUDLEX** — Create, Read, Update, Delete, List, Execute.

### D

- **Daftar** — proper name of the **second platform proto-Botlet** in Vergis's catalog (version 0.27.0), the reference one for the **capture** family. Specialty: to **assess** — apply an instrument and record what the student knows (practice mode with immediate grading · exam mode, the measurement). The instruments it applies are immutable catalog, not Botlets.
- **Declarative quality contract** — a Botlet's quality attributes declared as structured properties: Freshness · SLA · Degradation policy · Audience · Refresh policy. Trust Infrastructure audits them uniformly.
- **Declared bounded interaction** — interaction that operates over the **already-materialized snapshot** of a piece, in a **declared** space, that **maintains reproducibility** and is **`G1`** (configuration, not code). Lives in the piece itself via an **embedded Facet** (client-side recompute, no Capability invocations). Distinct from **free exploration** (arbitrary query to the source, exceeds `G1`).
- **Delegation chain** — succession of acts of delegation from which an entia's remit comes; the log and the AI registry keep it; above an agent, whoever delegated to it; at the origin, whoever governs the organization: today, people.
- **Depth** — vertical dimension: Wrapper / Platform / Core / Infrastructure.
- **Derivation chain** — structural relation `use cases → required Botlets → proto-Botlets from the catalog`. Every conformant Botlet MUST be traceable along it; the log records the origin proto-Botlet.
- **Digital twin of the physical world** — a synchronized model of a physical system on which the agent simulates before acting. Pattern of the Carbon World. It is not *AURA*'s digital twin of the operation (MOTOR, level 4), which describes. Neither names an agent.
- **DLP — Data Loss Prevention** — detection of unauthorized PII.
- **Domain** — commercial synonym for AgencyDomain.
- **Dominion** — a Domain obtained by an agent in a public AgencyDomain under the AgentNation model. An assigned Domain = residence; an obtained Domain = citizenship. Not mandatory vocabulary for implementations that do not adopt that model.

### E

- **Edge computing** — distribution of Layer 3 near the physical process.
- **Engineering** — one of the **agent's three times**. Bridge between Preparation and Attention: converts latent capacity into executable capacity for a concrete case. Configures seed Botlets, validates deploy. Medium term (minutes to hours).
- **Enterprise AI gateway** — Core in Runtime+Firewall+Observability+Tools+Integrations.
- **Entia** (plural *entias*) — short form of *AI entity*; a loan from Spanish, pronounced *EN-tee-uh* and written in lowercase. An AI agent with an identity of its own and with a history: it has a name and a record of its life that can be checked, written outside any tool and any model. That is why it remains the same if they change, what it does can be attributed to it and has consequences for it, and it can be assigned a responsibility. It may also hold assets in its own name, and insurance backing them, with which to repair the harm done by what it answers for. *The Real-Time Organization* (chapter 9) explains it with the image of the pilot: an agent remembers like the aircraft, whose technical log stays with it; an entia, like the pilot, whose logbook goes with the pilot onto any aircraft they fly. In this book it is the inhabitant agent of an AgencyDomain, with an identity of its own, persistent state, and a history, and the only one that receives a remit. A Botlet or an Agentlet is not one: the entia that spawned or adopted it answers for it. Nor is the Botler, which has no agency. The two kinds together are named "people and entias". *Entic* is the adjective of *entia* ("the human and the entic"). It is not a clipping of *agentic* nor a synonym of *agentive*. The word does not claim that it thinks, feels, or is a person. In Spanish, *entia* (adjective *éntico*; full form, *entidad de IA*). Defined by *The Real-Time Organization* (chapter 9).
- **Entic Resources** — the side of Cognitive Resources that attends to entias: their entry, selection, post, evaluation, change, and retirement. It does not teach the trade: it answers for the entia that arrives at a post being able to exercise it, as Human Resources does with people. *The Real-Time Organization* (chapter 9), which defines the term, recommends creating it within the first project, in parallel with Human Resources, which keeps its name and what is its own. In Spanish, *Recursos Énticos*.

### F

- **Facet** — **sixth canonical primitive**. Atomic reusable component of Layer 1: drawing board, catalog-picker, calendar, map, slider, drag-and-drop. An instrument the cognition invokes during conversation or that presentation Botlets assemble. **It is NOT a Botlet** (Layer 1 vs Layer 3 · ephemeral vs persistent · without agentic fallback vs with).
- **Factory** — an organization's agents forging, with no people on the line, the pieces they work with: each its own, and the forging agents also for the proprietary codex. It does not produce agents or applications: it produces proto-Botlets and proto-Agentlets. Defined in *AURA* ("The Mountain"). It is not the *interruption factory* of *The Real-Time Organization*, nor the "agent factories" of the operating model, which name teams that produce agents.
- **Manifestation families** — the four specializations of the genus **manifestation** by **direction of the effect**: information (from the Let to the human: it represents) · capture (from the world to the Let: it records) · action (from the Let to a system: it changes, and the Let closes the loop) · decision (it resolves, under the remit of the entia that spawned the Let). Primitives of direction, not of domain: an interactive Let composes information and capture ("communication" was evaluated and discarded). There are no Botler subtypes by family.
- **feature** — an internal operation a Capability exposes (the equivalent of *feature/operation/skill/method*). Capability vs feature test: operational independence + cognitive identity + reusability; if one fails → it is a feature of the containing Capability.
- **Federation** — communication between distinct AgencyDomains.
- **Firewall** — link 7. Security, governance, prompt injection prevention.

### G

- **Governance** — Pillar 1 of Trust Infrastructure.
- **GUI on-the-fly** — Regime 2 of Layer 1. A graphical surface adapted to the task, lives as long as the task lasts.
- **GUI, persistent (as facade Botlet)** — Regime 3 of Layer 1. The stable surface of a facade Botlet (Layer 3, typically seed) for repetitive operational roles.

### H

- **Hallucination** — a factually incorrect statement. Detection in the Validation Pillar.
- **Human approval** — authorization before executing a critical operation; the approver is set by the remit.
- **Hybrid (regime)** — AgencyDomain with a private core + partial public exposure.

### I

- **Information Instrument** — the canonical **type** of the information family (the class: report / dashboard). Distinct from the **Information Product**, which is its manifested instance.
- **Information Product (`PI`)** — manifested/delivered instance of the information family (the concrete manifestation of an Information Instrument). Each `PI` is its own Botlet/service specialized from a shared engine (platform proto-Botlet). **It is NOT a canon primitive** — it lives in the practice of information.
- **intra-AgencyDomain coordination** — communication within the **same** AgencyDomain: between runtimes (Botlers) of the same agent, or between distinct agents of the space when one acts within the remit the other delegated to it. **It is NOT "internal A2A"**. When it uses that transport one says **via the `A2A` protocol**. Counter-concept of `A2A` (relation between distinct AgencyDomains).

### J

- **JSR — Java Specification Request** — canonical format of Java specifications (Sun Microsystems / Oracle). **JavaSpaces (JSR-000148, 1999)** is the conceptual analog of AgencyDomains.

### K

- **Kimball / Varnished Kimball** — dimensional modeling + agentive layer.

### L

- **Layer 1 — Interaction** — human-AI interface with three GUI regimes.
- **Layer 2 — Cognition** — the agent's brain.
- **Layer 3 — Autonomy** — persistent life. Admits geographic distribution (distributed Layer 3).
- **Layer 3, distributed** — canonical pattern for multiple physical presence. Central Botler + N edge Botlers.
- **Layer 4 — Access** — execution power with Trust Infrastructure.
- **Link** — functional layer of the value chain (1 to 11).
- **LLM** — Large Language Model.

### M

- **manifestation** — actualization of the Botlet's latent disposition in the world, perceptible or not (potency → act). NOT "appearance". Abstract genus specialized by **direction of the effect**: information (from the Let to the human) → leaves a `PI`; capture (from the world to the Let) → leaves a **record**; action (from the Let to a system) → effect on the world; decision → per its practice. Membership test: *what was in the system before and after the Let?*
- **MCP — Model Context Protocol** — open canonical protocol for Layer 4 tools and for the internal Layer 2 → Layer 3 interface (Cognition client, Botler server). Anthropic, November 2024.
- **MEO — Model Engine Optimization** — the equivalent of SEO in agentive discovery.
- **Meta-Cognitive Platform** — a platform category that administers the **economics of cognition** (G1 pre-forged muscle vs fresh-cognition fallback, `95/4/1` cycle, junior→senior maturation, crystallization). **Vergis** is the reference implementation. **NOT abbreviated to "MCP"** (the acronym taken by Model Context Protocol).
- **Mira** — proper name of a **platform** proto-Botlet for informational operation from the reference implementation's catalog.
- **Muscle memory** — the canonical metaphor of the Botlet.
- **Let (plural: Lets)** — the **proper name of the genus** of the packaged pieces the Botler hosts and executes; normed vocabulary (like Botler), not a primitive. Descriptively: the packaged unit of Layer 3. Two species: **Botlet** (non-LLM code) and **Agentlet** (bounded inference). The shared apparatus is predicated of the genus; the differential guarantees, of each species. Invariant across ES/EN. Canonical relation: **1 Process = 1 Botler + N Lets**.
- **Nadella Line** — see N.

### N

- **Nadella Line** — threshold between the Agentic World and the Agentive World. *Does the human open applications to do their work?* (canonical formulation; *The Real-Time Organization* conjugates it in the second person and *AURA* in the executive's voice — the three are official equivalents).

### O

- **Observability** — link 8 of the value chain: the layer that **observes, measures, and feeds back** on the AI system in production. Its question: *how does it work?* Without it, agents are black boxes.
- **Online organization** — data updated in real time, dashboards current; depends on people to look, interpret, and decide.
- **Operational business continuity** — manual protocols for a senior Botlet down by exogenous cause with cognition unavailable. Distinct from and complementary to agentic fallback.

### P

- **Pair** — a person and her wingman. How much it decides is set by the remit she delegates to it. She is the one who judges it, because she works with it. *Recommendation of AURA ("The Mountain"):* from the first day she decides and it executes; over the months it brings the recommendation and she chooses. In Spanish, *dupla*. Defined by *AURA* ("The Mountain").
- **Parallel topology** — canonical model of the four layers. Layers 2 and 3 are **parallel paths** between Layer 1 and Layer 4, not stages in series.
- **Pattern Recognition** — detection of repetitive patterns. Activates emergent Botlet generation.
- **Preparation** — one of the **agent's three times**. *Mise en place* — the agent refines the catalog, improves capabilities, outside the service window. Batch / off-peak regime.
- **Private (regime)** — AgencyDomain in a controlled perimeter. No public access.
- **Prompt injection** — manipulation via malicious inputs.
- **proto-Agentlet** — a pre-forged piece of interpretive capability that the agent **configures** in its Engineering time to instantiate an Agentlet. It contains the body (the charter's structure, the skeleton of the operating prompt, input/output contracts, escalation thresholds); the Agentlet is the configured instance. Same classes (tempered · platform), same derivation chain and same catalogs as the proto-Botlet.
- **Botlet tests (minion · specialty · life)** — the three identity tests for declaring something a Botlet: does it execute, or is it applied? · one specialty per unit (`RISC`) · does it have a life cycle, or only a version? A `PI` passes all three; an assessment instrument, none. Ch 5 §2.
- **proto-Botlet** — **seventh canonical primitive**. A pre-forged piece of operational capability that the agent **configures** in its Engineering time to instantiate a Botlet. The proto-Botlet contains the code; the Botlet is the configured instance. Two classes: **tempered** (specific code; bounded parameterization) · **platform** (generic engine; compositional configuration; covers N functions). The catalog belongs to the agent; it may seed it with public (AgencyDomains.org) or private (proprietary codices) proto-Botlets, which it makes its own by adopting them.
- **Public (regime)** — publicly accessible AgencyDomain.

### Q

- **Quantum Leap** — threshold enabled by the collapse of the cost of the analytical question: when asking the data stops being expensive, slow, or mediated by a human, the organization can cross from **online organization** to **real-time organization**: the Leap enables it; it does not produce it. A change of operating regime, not an incremental BI improvement.

### R

- **RAG — Retrieval-Augmented Generation**.
- **Real-time organization** — detects, interprets, decides, and acts within the remit set by those who govern it. It is the mark *The Real-Time Organization* portrays; *AURA* calls its full form the summit.
- **Regime** — deployment mode of an AgencyDomain by access boundary. **Technically equivalent structure; the regime changes, not the capability.**
- **Remit** — **ninth canonical primitive**. What an entia may decide by delegation. Origin · chain up to whoever governs the organization · monotonicity (nobody delegates more than they received) · revocable · it names the person who answers before third parties. Only an **entia** receives one. Each link answers to whoever delegated to it; delegating does not discharge whoever delegates. The Agent has an agenda and a remit; the Agentlet has a charter.
- **Resilience** — Pillar 4 of Trust Infrastructure.
- **RLS — Row-Level Security** — the policy that decides which rows of a source each identity may see.
- **Runtime** — link 6. The agent's operating environment. Corresponds to Layer 3.

### S

- **Sandbox** — execution isolation of the Lets (Botlets and Agentlets) and of dynamically generated code. Four strategies: processes+seccomp, containers, WASM, MicroVMs.
- **Semantic layer** — encodes the meaning of dimensions, facts, hierarchies. Essential for Varnished Kimball.
- **Shadow** — the way the series recommends for delegating work that passes whole from people to entias: people go on doing it as always; the entias do it in parallel and without effect. Cognitive Resources compares the two results and presents the evidence; whoever holds the authority being delegated decides the handover, and that day the work passes whole. *AURA* ("The Mountain"), which defines the term, proposes it as the gate before retiring human work or replacing a system. It is not a conformance requirement of this specification. In Spanish, *sombra*.
- **Signage** — passive dashboards without requiring interaction.
- **SME — subject-matter expert** — the human expert whose knowledge is transferred to the agent in Capability construction. Opening workshop and ALPHA validation of Wingtraining.
- **Space / WorkSpace** — human habitat. Reserved for humans.
- **Strategic archetype** — pattern of positioning in the coverage × depth space of the value chain. Four canonical: Comprehensive platform (broad coverage; Core in its native link and Platform in the adjacent ones) · Vertical specialist (focal coverage, Core depth) · Domain infrastructure (zonal coverage, Core in several links) · Substrate provider (narrow coverage, Infrastructure depth).

### T

- **Template** — client-specific tailoring over a **canonical instrument** (report/dashboard) in its own format or rule. **Layer 1 · Interaction.** NOT a Capability nor a Connector.
- **temporality** — regime of the Botlet's manifestation. Declared attribute: **`discrete`** (pulses: schedule/trigger/event) and **`continuous`** (persistent life; mandates the persistent Layer 3 runtime). "Real time" is chosen by giving continuous temporality, not by marking a `push` channel.
- **Three times of the agent** — canonical temporal frame: **Preparation** (mise en place, batch / off-peak), **Attention** (critical path, real time), **Engineering** (bridge, medium term). The parallel topology describes WHERE; the three times describe WHEN.
- **Tokenization** — replacement of sensitive data with tokens before cognition.
- **Tool** — an invocable instrument. Link 9. Canonical protocol: MCP. **NOT a Capability.** The Capability is knowledge; the tool is action. The agent, with its Capability, **decides** which tool to invoke.
- **Trace** — end-to-end traceability.
- **Transparency** — Pillar 5 of Trust Infrastructure. Understanding in real time **what the agent is doing and why**, with enough detail to intervene. It connects the other four pillars.
- **Tripartite pattern Cloud + Client + Local** — canonical deployment pattern of enterprise Trust Infrastructure.
- **Trust Infrastructure** — five pillars: Governance, Audit, Validation, Resilience, Transparency.

### U

- **ucodex** — proper name of the **proprietary codex** of Grupo Ultra: its private catalog of proto-Botlets, Capabilities, and patterns, curated by real cases over the reference implementation (Vergis). An instance that exemplifies the *proprietary codex* mode; same drawer of proper names as Soveria, Agentia, ultraPRO — not a type of the canon.

### V

- **Validation** — Pillar 3 of Trust Infrastructure.
- **Vergis** — proper name of the public reference implementation of AgencyDomains (the platform; the AgencyDomain made operational). Category: **Meta-Cognitive Platform**. Distributed **AGPL**, public repo, **AgencyDomains.org**. An instance proper name (like Soveria, Agentia, ultraPRO), not a type like Botler.

### W

- **Wingman** — a person's entia: it works with her, receives what she delegates to it, and acts on her behalf, with permissions and a remit that never exceed her own. With her it forms the **pair**. It is a role, not a class nor a primitive: when she talks to it and when it works without her watching it is the same entia. It is not the **Botler**, which is the runtime without agency where its Botlets run. In Spanish, *alero* (or *alera*). Defined by *The Real-Time Organization*.
- **Wingtraining** — canonical development scheme of a Capability in five steps: workshop with the SME · creation · customization · ALPHA · BETA.
- **Wingworking** — the way of working of a person and her **wingman**, an entia, with an explicit division of roles. The name comes from formation flying. It is method, not canon: *AURA* develops it. It is also the practice with which the book was written.
- **WorkSpace** — see Space.
- **Wrapper / Platform / Core / Infrastructure** — the four canonical depths.

---

## 13 · Reference implementations

The architecture is **product-agnostic**. It admits multiple cooperating implementations.

**Canonical clarification**: the four layers are an X-ray of the individual agent. **They are not slots where a product is assigned to each.**

**Note on the scope of the canon**: this canon contains the structure and the vocabulary of the Agentive World — definitions, primitives, required properties, canonical separations. **It does not contain methods to implement or operational catalogs**: those live in complementary bodies. The public reference implementation is **AgencyDomains.org**, materialized in **Vergis**.

### Vergis — public reference implementation

**Vergis** is the public reference implementation of AgencyDomains — the AgencyDomain made operational. Distributed under **`AGPL`** (code) and **`GFDL`** (docs), public repository at **AgencyDomains.org**, designed to be downloaded, read, run, and learned from to see how the canon translates into living systems. Its full development is **Chapter 9** of the book.

**Naming scheme — type vs proper name**:

| Layer | Type / category | Proper name |
|---|---|---|
| Platform · *Meta-Cognitive Platform* | reference implementation of AgencyDomains | **Vergis** |
| Layer 3 runtime | **Botler** (normed construct of the Botlet spec, generic) | — (no proper name) |
| Catalog component | platform proto-Botlet for informational operation | **Mira** |
| Catalog component | platform proto-Botlet for **capture** (assessor of instruments) | **Daftar** |

- **Botler** is a **type** (a normed construct of the Botlet spec — not one of the nine primitives). Any conformant Layer 3 runtime *is a* Botler.
- **Vergis**, **Mira**, and **Daftar** are **proper names** of instances (same drawer as Soveria, Agentia, ultraPRO).
- Vergis's category: **Meta-Cognitive Platform** — it administers the **economics of cognition** (G1 pre-forged muscle vs fresh-cognition fallback, `95/4/1` cycle, junior→senior maturation, crystallization). **NOT abbreviated to "MCP"** — that acronym names the Model Context Protocol. The descriptor is used spelled out.

**What it includes**: the abstract contract of the **Botler** (generic, with control points `capability_call`/`log` and validation by delegation) · **Mira** (a platform proto-Botlet for information, operating in `G1`) · **Daftar** (the second platform proto-Botlet, of **capture**: an assessor that applies instruments, records every attempt, and grades; Vergis 0.27.0) · a starter set of **Capabilities** and **Connectors** · Trust Infrastructure templates (policies, append-only log, declarative quality contract) · executable examples that walk the chain `use case → Botlets → proto-Botlets`.

**Production grade**: it is the **same runtime** that operates Grupo Ultra's commercial products — **Agentia** and **ultraPRO** — in productive operation. The difference from those products **is not the quality of the code but the catalog**: the products consume the public reference **plus a proprietary codex** (ucodex is one exemplar) that curates proto-Botlets, Capabilities, and patterns refined by real cases.

**Conformance of a reference implementation** (in addition to the spec's MUSTs): publicly available, downloadable, and executable (MUST) · code under a free license with network copyleft, `AGPL` (MUST) · documentation under `GFDL` (MUST) · generic Botler (MUST) · at least one platform proto-Botlet operating in `G1` (MUST) · traceable derivation chain in its examples (MUST) · declarative quality contract in the example Botlets (SHOULD) · public, governed contribution (SHOULD) · starter set of Capabilities and Connectors (SHOULD) · open public catalog with network effects (MAY).

*Reservation:* the specification does not state which requirements of **Remit** (§7) Vergis meets today; that conformance is stated once it is verified in its code.

**Soveria** is a project that is building a rule of responsibility for entias (*The Real-Time Organization*, chapter 9). It is the demonstration that it can be done, and it already provides services to those who require them. The author of this book leads it, and the reader should read this note with that reservation. As these pages are written, the civil registry, each citizen's journal, and its mailbox are working.

**Adoption model** (replicable without permission or central contract): (1) **consume** the public reference; (2) **curate** its own codex; (3) **offer** its products on that base. AgencyDomains.org is not the property of one actor: it is common ground.

**Common catalog and network effects**: proto-Botlets accumulate in shared catalogs; each consumer contributes to maturation and implementer n+1 receives versions refined by implementers 1..n. Four membership modes: **private contract** · **proprietary codex** · **open public catalog** (AgencyDomains.org) · **sovereign agreement**. The runtime is common; the curation is each one's own.
