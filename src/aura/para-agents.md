---
title: AURA — Canonical manifesto for agents
edition: Second edition · v2.1 · December 2026
canonical_source: libro-aura-v2.1 (human book, English edition)
license: GFDL v1.3
audience: agents that must diagnose organizational capability and reason within the AURA framework
status: v2.1 — second edition; stable references
---

# AURA — Canonical manifesto for agents

> Structured extract of the **v2.1 (second edition)** edition of the book *AURA: Agentive Path*. This document condenses the canonical vocabulary, the two diagnostic models (IRIS and MOTOR), the two field specifications (Data Canon and Wingmap), the decision framework (Use Cases), and the itinerary (The Mountain). The human edition of the book additionally contains motivation, industry data, the full arguments of the paper-chapters, extended examples, and the illustrative portfolio of one hundred cases — all of that stays out of here.

> AURA **diagnoses, sequences, and recommends a method**. It does not recommend products, investments, or timelines: that belongs to the consulting these models inform. This manifesto makes it possible to *locate* an organization on its two capability axes, and to reason about its next step and about the order of those that follow; the method, which is the author's recommendation, says how to climb.

## How to use this document

- **This is canonical context**, not an executive summary. Every definition, stage, level, and diagnostic question matters for reasoning within the framework.
- **Mirror of v2.1** — the current edition of the book. If this document contradicts the human book, the human book wins. This manifesto mirrors the English edition of the human book, which is published alongside the Spanish one.
- **The Diagnostic Instrument** (Annex A of the book) condenses the seventeen diagnostic questions of IRIS and MOTOR into applicable form, with the rule for placing yourself (your position is the last question answered "yes" with evidence before the first one that is not; see §5) and the reading of the coordinate pair. It is published to be used, paid consulting work included, with attribution.
- **Binding vocabulary**: terms in `code` and **bold** are canonical. Do not substitute synonyms. In particular: **agentive** ≠ **agentic** (see §2) — the distinction is one of thesis, not of style. The destination is called the **real-time organization**, and its counterpart the **online organization**; "real-time enterprise" and "online enterprise" are not used. An **entia** is an AI entity: an agent with an identity of its own and a history, to which a responsibility can be assigned; in this book, the agent that is entrusted with something is an entia. It is always written in lowercase; its plural is **entias** and its adjective, **entic**. The two kinds together are **people and entias**. The function that answers for the capabilities of all of them is **Cognitive Resources**, with two sides: **Human Resources** and **Entic Resources**. A person's entia is their **wingman**, not their "digital twin" or their "copilot"; nor is it equated with assistant, which is a role. What an entia may decide is its **remit**. IRIS and MOTOR are **capability models**: their stages and levels are capability levels. **Digital twin** names only models of things — an operation, an organization, a market —, never an agent.
- **MUST/SHOULD conventions** in the RFC 2119 sense, used sparingly: AURA diagnoses, sequences, and recommends a method; its few imperatives are structural (the accumulation by which the position is read, blocking pre-conditions, ROI honesty, authority is delegated and not transferred). The itinerary, the method, the Sweet Spot, and the author's other judgments are labeled as recommendation or opinion, never as MUST.
- **v2.1 status**: the book is published as a second edition at agencydomains.org. Terms, structures, and numbering are stable: any change is announced in the book's `CHANGELOG.md`.
- **Series**: this is Book III of the Agentive World Trilogy, in five parts: four books and a reference implementation — I *The Death of Software as We Know It* (the starting point) · II *The Real-Time Organization* (the destination) · III **AURA** (the route) · IV *AgencyDomains* (the vehicle) · A *Vergis*, the reference implementation (the keys; code). Each book has its own manifest. Shared terms (the Nadella Line, agentive, real-time organization, wingman, remit, Trust Infrastructure) keep the definition of their owning book, per the ownership map of the unified manifest.

---

## 1 · Panoramic view

```
                                   AURA
                 Agentive Unified Reference Architecture
                                     │
        ┌──────────────────┬─────────┴────────┬───────────────────┐
        ▼                  ▼                  ▼                   ▼
   PART I ·           PART II ·          PART III ·          PART IV ·
   KNOWING            DOING              THE PORTFOLIO       THE ITINERARY
        │                  │                  │                   │
   IRIS (model,       MOTOR (model,      Use Cases           The Mountain
   10 stages)         7 levels)          (framework:         (itinerary:
        │                  │             UC/VS ·             5 refuges ·
   Data Canon         Wingmap            3 dimensions ·      5 trails ·
   (data              (process           Citizen/City/DUAL)  1 summit)
   governance)        discovery)

   The four questions:
   where am I?              IRIS + MOTOR           (the diagnostic pair)
   on what ground?          Data Canon + Wingmap   (the terrain)
   what do I do first?      Use Cases              (the first step)
   which way do I climb?    The Mountain           (the order of the rest)
```

**The convergence** — four concepts unify in AURA:

- **Organizational Intelligence** is the capability being measured — the *what*. (IRIS measures this axis: KNOWING.)
- **Organizational Automation** is the capability to execute — the *who*. (MOTOR measures this axis: DOING.)
- **Real-Time Organization** is the organizational outcome of both capabilities at maturity — the *what for*.
- **Agentive AI** is the enabling mechanism — the *how*.

**Vision statement:** the transition runs from the **online organization** — where people use tools to access and understand data — to the **real-time organization** — where people design and govern intelligent systems that autonomously detect, interpret, decide, and act on business information. AURA diagnoses that transition along two axes and sequences it in an itinerary, The Mountain, that leads to the full real-time organization. AURA diagnoses, sequences, and recommends a method; it does not recommend products, investments, or timelines.

---

## 2 · The paradigm — founding concepts

### Agentic vs agentive

- **Agentic**: agents complement existing applications. Employees still open Excel, Salesforce, Power BI — with copilots. Interfaces persist. **Incremental evolution.**
- **Agentive**: agents replace traditional interfaces. Employees stop opening applications and interact with agents that execute on their behalf. Applications survive for a while as invisible backend, until they too are replaced; the interface has collapsed. **Fundamental transformation.**

**The Nadella Line** — the boundary between the two worlds, formulated as a dividing question: *do your employees still open applications to do their work?* Yes → agentic world. No → agentive world.

**The agentive percentage** — operational crossing indicator: the fraction of tasks an employee can delegate entirely to an agent without opening an application. Bands: 0–20% agentic world · 20–50% approaching · 50–80% crossing · 80–100% agentive world. It complements IRIS/MOTOR (internal capabilities) by measuring **position** with respect to the transition; measured per function, not as a single average.

### The Data Value Pyramid

Four ascending layers: **DATA** (raw records in systems) → **INFORMATION** (data with context and structure) → **KNOWLEDGE** (analysis, patterns, understanding) → **ACTION** (governed autonomous execution). The industry invested decades in the two lower layers; the information→knowledge leap is painfully slow and the knowledge→action leap practically nonexistent — not because of the technology but because **there are humans in the middle**.

### Online organization vs real-time organization

- **Online organization**: it *accesses* — up-to-date data, current dashboards — but depends on a human looking, interpreting, and deciding.
- **Real-time organization**: it *reacts* — detects, interprets, decides, and acts continuously and autonomously. It begins at IRIS Stage 5, with access without intermediaries; autonomous reaction begins at Stage 7, and it is full at Stage 10; the full one is the summit of The Mountain (§9).

### The Quantum Leap

The collapse of the cost of an analytical question **from weeks to seconds**. It dissolves the rationing of questions: analytical capacity becomes elastic, iteration replaces specification, the questions that were never asked get asked. It is the enabling condition for everything else and the boundary between foundations and the real-time organization (in IRIS: the 4→5 leap).

### The continuous-intelligence cycle

The classic cycle (Descriptive → Diagnostic → Predictive → Prescriptive → human decides) is linear and human-dependent. The new cycle is continuous, agent-executed, and human-governed:

```
Perceive → Interpret → Decide → Act → Learn ─┐
   ▲                                         │
   └─────────────────────────────────────────┘
```

The critical change: the step from recommendation to action no longer waits for a human — an agent executes, monitors the outcome, and adjusts, within governed limits.

The complete cycle happens in two places: in people and in **entias**, which have an identity of their own and a history that do not depend on the tool or on the model they run on. In this book, the agent that is entrusted with something is an entia. An unattached agent also perceives, interprets, acts, and learns, but what it learns stays in its tool and in its model; what it does cannot be attributed to it, and that is why it is not assigned a decision. In the method that *The Mountain* proposes, on the first day perceiving and acting pass to the entia, and interpreting and deciding stay with the person; over the months, it interprets and recommends; on the last stretch, specific decisions pass to it, one by one.

### Three axes of deep change

1. **From consuming information to governing agents** — people move from consuming dashboards to designing rules and supervising autonomous systems.
2. **From architecture for humans to architecture for agents** — semantic layers where agents reason, knowledge graphs, real-time flows; data quality = actionability, not just cleanliness.
3. **From access governance to autonomy governance** — the question stops being "who can see which data" and becomes "what can an agent do, under what conditions, with what traceability."

### Evolutionary coexistence

AURA's fundamental principle: **each stage/level does not invalidate the previous one — it subsumes it.** The data warehouse does not die at one stroke: it integrates as a source agents consume, and it is replaced too. The online organization does not disappear: it becomes the foundation of the real-time organization. While it lasts, the transformation is a hybrid model where the proportion changes, not a demolition at one stroke.

---

## 3 · IRIS — the KNOWING axis

**IRIS (Organizational Intelligence Capability Model)** measures an organization's trajectory from fragmented data to a self-managed intelligence ecosystem, in **10 stages** grouped into **5 levels**. It is a **diagnostic** model: it assesses which stage the organization is in and what that means; it does not prescribe what to implement.

### The 10 stages

| # | Stage | One sentence | Diagnostic question |
|---|---|---|---|
| 1 | **Fragmented** | Scattered, disconnected data | *If I ask two people from different areas for the same indicator, will I get the same number?* |
| 2 | **Systematized** | Orderly capture in defined systems | *Is there a defined system for capturing the business's key transactions, with consistent recording rules?* |
| 3 | **Centralized** | Central repository with classic BI | *Is there a centralized data warehouse with dashboards that business users consult regularly?* |
| 4 | **Modeled** | Semantic layer and governed definitions | *Do the business's key metrics have a single, governed definition shared by the whole organization?* |
| 5 | **Accessible** | Free access on demand · start of the real-time organization | *Can a manager get an analytical answer that was not pre-built into a dashboard, in minutes instead of weeks?* |
| 6 | **Contextual** | Contextual, adaptive information | *Can the system cross sources and enrich an answer with relevant context the user did not explicitly request?* |
| 7 | **Proactive** | Information seeks out the user | *Do business owners receive relevant information before asking for it, with enough context to act?* |
| 8 | **Bidirectional** | Governed autonomous action | *Are there agents executing operational actions autonomously with traceability, within rules that humans define and supervise?* |
| 9 | **Coordinated** | Cross-domain coordination | *Do agents from different business areas communicate with each other to coordinate actions with consistent information?* |
| 10 | **Orchestrated** | Self-managed ecosystem · full real-time organization | *Does the information ecosystem evolve autonomously — identifying gaps, improving models, and optimizing flows — with human supervision only at the strategic level?* |

**Stage 8, who gives the authority.** The authority with which the agent acts was given to it by the organization. What a person's wingman decides because that person handed it over does not count for this stage.

### The 5 levels and the mapping to the Pyramid

| Level | Stages | Pyramid layer | Trajectory |
|---|---|---|---|
| **I · Foundational** | 1–2 | DATA | Foundations (online organization) |
| **II · Structured** | 3–4 | INFORMATION | Foundations (online organization) |
| **III · Dynamic** | 5–6 | KNOWLEDGE | Real-time organization |
| **IV · Active** | 7–8 | ACTION | Real-time organization |
| **V · Intelligent** | 9–10 | ACTION | Real-time organization |

**The Quantum Leap is the 4→5 leap** — the boundary between foundations and the real-time organization. The level boundaries are the leaps 2→3, 4→5, 6→7, and 8→9. The three leaps of greatest magnitude (Medium-High) are 4→5 (democratization of access), 7→8 (autonomous action), and 9→10 (self-management of the ecosystem).

### The 6 assessment dimensions

Data & Architecture · Analytical Capabilities · People & Culture · Governance · Operating Model · Business Value. An organization can be at different stages depending on the dimension.

**How is it communicated?** The 5 levels serve the executive conversation; the 10 stages, tactical diagnosis and progress tracking. The first strategic diagnosis is which side of the Quantum Leap the organization is on.

### Rules of use (MUST)

- **The overall stage is set by the lowest dimension** — it is the real bottleneck.
- **Accumulation**: each stage includes the foundations of the previous ones. The position is the last stage that is met without gaps; loose capabilities from higher up are recorded as exposure.

### The author's recommendation (not a rule of the scale)

**The author's recommendation, which is not part of the scale:** do not attempt a stage without the foundations of the previous ones. Attempting to reach Stage 7 without having resolved Stage 4 (semantic layer) will result in agents that produce unreliable results.

### How is a "yes" checked? (notes from Annex A)

**A "yes" demands evidence, not intention.** If it cannot be shown working today, it is a no.

- **Stage 1.** Answer it thinking of the **official** business indicators: to leave Stage 1 it is enough that those agree; a full "yes", with any indicator and any pair of areas, anticipates Stage 4. The two numbers are requested with the same cutoff date. If they cannot be requested that way, that is noted and it does not count as a "yes". If they differ with the same date, the reason is noted, if anyone knows it.
- **Stage 3.** The "yes" is shown with two dates from an official dashboard: that of the most recent data it carries, and that of the last time it was opened by someone from the business, not from the team that built it. The first is read against how often that dashboard says it is updated. That the load finished without error does not prove that new data arrived.
- **Stage 4.** The evidence is three official metrics. For each one, show the written definition, the name of whoever answers for it, and a calculation that someone who did not define it made with the real data and that arrives at the same number that is published. An approved definition that nobody has yet been able to calculate does not count as evidence.
- **Stage 5.** The "yes" also requires that **two managers asking the same question get the same answer**, and that the answer be correct: arriving fast and being the same for both does not prove it. The evidence that it is correct is a few real business questions whose answer was already known, reviewed by someone other than whoever built the system. Note how many came out right, halfway, wrong, or unanswered. Without those two conditions, what exists is a copilot over ungoverned data, not stage 5.
- **Stage 6.** The evidence is **two concrete cases** of answers that brought context nobody asked for, not the vendor's declared capability.
- **Stage 7.** The evidence is a real alert **with its why** ("X went down because Y, and that affects Z"), not the automatic email a dashboard sends when a threshold is crossed.

---

## 4 · MOTOR — the DOING axis

**MOTOR (Organizational Automation Capability Model)** measures the degree of process automation in **7 levels**. Its fundamental question: **who executes the work in your organization — humans, assisted humans, or autonomous agents?** It is diagnostic: it does not recommend products, investments, or timelines.

### The 7 levels

| # | Level | Who executes? | Diagnostic question |
|---|---|---|---|
| 1 | **Invisible** (Shadow AI) | Humans (AI is hidden risk) | *Do you know how many AI tools are used in the organization, who uses them, and what data is shared with them?* |
| 2 | **Trusted** | Humans with a governed copilot | *Do you have official AI tools with governance, audit trails, and sensitive-data protection in place?* |
| 3 | **Collaborator** | Humans delegate and decide; agents execute | *Do employees delegate complete tasks to AI agents — defining the goal and receiving the result — instead of just asking for point assistance?* |
| 4 | **Analyst** | Agents 24/7; human only on exceptions (>95% autonomy) | *Do you have agents operating 24/7, coordinated with each other, consulting a digital model of the system, with human intervention only on exceptions?* |
| 5 | **Specialist** | Agents with proprietary prediction (moat) | *Do you have specialist agents able to predict events and simulate scenarios using proprietary data the competition cannot replicate?* |
| 6 | **Manager** | Agents manage teams, budgets, and resources | *Do you have agents with authority to assign work, manage budgets, or make management decisions backed by a digital model of the whole organization?* |
| 7 | **Authority** | Agents in strategic leadership, inter-organizational networks | *Do you have agents participating in strategic decisions with a digital model of the full ecosystem — competition, market, regulation — and long-horizon simulation of futures?* |

### Transition map (diagnostic signals, not prescriptions)

| Transition | Name | Nature of the change |
|---|---|---|
| 1→2 | **Trust Infrastructure** | From risk to governance |
| 2→3 | **Wingworking** | From assistance to delegation |
| 3→4 | **Agentic Infrastructure** + Descriptive DT | From delegation to autonomy |
| 4→5 | **Agent Marketplace** + Predictive DT | From generic to specialized |
| 5→6 | **Autonomous Organization** + Organizational DT | From capabilities to authority |
| 6→7 | **Social Agentic** + Ecosystem DT | From intra-org to ecosystem |

### Digital Twins as a diagnostic dimension

| Level | Type of Digital Twin | Answers |
|---|---|---|
| 1–3 | None exists | — |
| 4 | **Descriptive** (infrastructure/operations, real time) | what do I have? what is happening? — no prediction or simulation |
| 5 | **Predictive/Prescriptive** (technical domain; requires 5–10 years of proprietary data) | what is going to happen? what happens if I do X? |
| 6 | **Organizational** (people + finance + operations + interdependencies) | what impact does this decision have across the whole organization? |
| 7 | **Ecosystem** (org + competition + market + regulation) | what strategic opportunities exist? |

### Critical differentiators between adjacent levels

- **2 vs 3**: at Level 2 the AI assists *within* the human's task; at Level 3 it executes *the complete task* end-to-end (the human defines and validates).
- **3 vs 4**: the level is recognized by who decides, and not by the shape of the flow. Level 3: **a person decides**, case by case or with a flow they set, or their own wingman in what they handed it; no digital model. Level 4: **the agents decide**, with authority the organization gave them; they operate 24/7, coordinated and with a Descriptive Digital Twin.
- **4 vs 5**: Level 4 *reacts* to the current state (rules + analysis, no simulation); Level 5 *predicts and prepares* before the event (scenario simulation). Build vs Rent signal: what matters is having the predictive capability operating, not how it was obtained.
- **5 vs 6**: Level 5 is a technical-domain DT with proprietary capabilities; Level 6 is a DT of the WHOLE organization plus **organizational authority** (agents manage people and budgets).
- **6 vs 7**: Level 6 optimizes the existing organization (intra-org, 6–24 month horizon); Level 7 proposes changing the game (inter-org, 5–10 year horizon, M&A, new markets).

### Quick assessment (8 questions)

1. Complete inventory of AI tools? No → L1 · Yes with governance → L2+
2. Formal AI-usage policies with enforcement? No → L1 · Yes → L2+
3. Trust Infrastructure (tokenization, audit trails)? No → L1 · Yes → L2+
4. Do they delegate complete end-to-end tasks to agents? If so, who decides? No delegation → L2 · A person decides, or their own wingman in what they handed it → L3 · The agents decide, with authority given by the organization → L4+
5. Real-time Descriptive Digital Twin? No → L3 or lower · Yes → L4+
6. 24/7 agents with multi-agent coordination? No → L3 or lower · Yes → L4+
7. Specialist agents with prediction/simulation? No → L4 or lower · Yes with Predictive DT → L5+
8. Organizational or Ecosystem DT? No → L5 or lower · Organizational → L6 · Ecosystem → L7

### How is a "yes" checked in MOTOR? (notes from Annex A)

- **Levels 1 and 2.** A "yes" at Level 2 presupposes the "yes" at Level 1. The pair "no to 1, yes to 2" is not an island: the 1→2 transition is half crossed, and the diagnosis is Level 1.
- **Level 2.** *Audit trails*: an auditable record of who used which tool, for what, and with what data.
- **Level 4.** The "yes" requires all four conditions of the question: 24/7, coordination, digital model, and humans only on exceptions. If one is missing, the level is the previous one.
- **Level 5.** The evidence is the prediction in operation (the event anticipated, the simulation used to decide) and the years of proprietary data feeding it. The advantage over competitors is not exhibited, it is inferred.

### Rules of use (MUST)

- **Accumulation**: each level includes the foundations of the previous ones. The position is the last level that is met without gaps; loose capabilities from higher up are recorded as exposure. An organization that shows Level 4 capabilities without Level 2 governance is at Level 1. Accumulation says how the position is read, not what the ceiling is, and no high ceiling exempts anyone from the foundations of the levels below it.
- **The overall level is set by the lowest dimension** (same bottleneck rules as IRIS; dimensions: Infrastructure & Agents · Operational Autonomy · People & Culture · Governance · Digital Twins · Business Value).
- **Authority is delegated, not transferred** (MUST): the authority of Levels 6 and 7 is delegated, within a **remit** set by whoever governs the organization (its owners and, through them, its board); all of it can be delegated; whoever delegates it can review and withdraw it, and goes on answering for what they delegated; an entia can delegate to another, and nobody delegates more than they received. Narrowing an entia's remit does not make the organization drop a level. Each link **answers** to whoever delegated to it, even if it divides the work. An agent can be assigned a responsibility when it is an **AI entity**, an **entia**: it has an identity of its own and a history, written outside any tool and any model. An unattached agent has no identity or history of its own: it can remember and learn, but that lives in its tool and in its model, what it does cannot be attributed to it, and whoever uses it answers for it. Before the law and before third parties the organization answers today and, through it, people; which acts of an entia bind it is set by each country. The ceiling is set, by decision, by whoever governs the organization. How much each entia decides today is always below that ceiling, and it can be closed at any time.

### The author's recommendation and opinion (not rules of the scale)

**Opening the dial with evidence.** The pace is set by evidence. *The Mountain* recommends using it to open how much each entia decides, and proposes how to gather it (the shadow, §9).

**The author's recommendation, which is not part of the scale:** do not attempt a level without the foundations of the previous ones. An organization that tries to operate at Level 4 without having resolved Level 2 governance generates risk, not value.

**Sweet Spot, the author's opinion.** In the author's judgment, Level 4 (Analyst) is the one with the best balance among return, risk, and investment, and will be the market's new baseline by 2030; MOTOR does not measure it. The book's market-distribution estimates are referential and are the author's opinion: MOTOR does not measure them.

---

## 5 · The diagnostic pair

IRIS and MOTOR are **orthogonal**: an organization can be high on one and low on the other. The four quadrants:

- **Knows everything, does it manually** (high IRIS, low MOTOR): impeccable dashboards, bottlenecked decisions.
- **Doesn't know, but automates blindly** (high MOTOR, low IRIS): speed without direction — the risk quadrant.
- **Doesn't know, doesn't do**: the starting point.
- **Knows everything and executes on its own**: the destination — the real-time organization, governed by people: they set their entias' remit. Each entia answers to whoever delegated to it, and before third parties the organization answers today and, through it, people.

### How is the position taken? (Annex A)

- **The two axes are answered separately.** They are not averaged.
- **Each axis is walked in order, from its first question.** The first one is read the other way around: Stage 1 and Level 1 describe a state one leaves, and a firm "no" to question 1 is the diagnosis.
- **From question 2 on, every "yes" with evidence advances the position.** The first "no", "more or less", "in some areas" or "we're working on it" marks the border, and that is where the diagnosis lies.
- **Any "yes" after the border is an island, not a stage.** It is recorded as exposure and does not change the position.
- **If answers differ by area or by dimension, the lowest one rules.**
- **Three things are recorded:** the coordinate pair, the question where each axis stopped, and the islands.

**A complete AURA diagnosis has three components:** IRIS position + MOTOR position + Citizen/City/DUAL priority mix for the roadmap (§8). The pain that chooses the trail of The Mountain (§9) is not a component of the diagnosis: whoever leads names it, after the diagnosis.

**A recommendation, apart from the result.** We recommend not putting agents to work before having governance: an identity of their own, permissions, and a record. The data does not need to be put in order first, unless the trail starts with it.

---

## 6 · Data Canon — data governance (field specification of KNOWING)

**Thesis.** Data Mesh prescribed decentralizing data ownership by domain. Two forces erode that prescription, and a corporate-governance argument joins them: (1) the three failure modes Dehghani attributed to centralized architectures are **limits of human cognitive scale**, and the agentive era raises them by an order of magnitude; (2) **semantics is not invented: it is adopted** — mature industries externalized it into standards (SID/TM Forum, BIAN, ACORD, IFRS/IAS 41, GS1); where a standard exists, there is nothing local to distribute; (3) distributed ownership puts the definer of each figure in charge of how that figure is reported — an **agency risk** (Jensen & Meckling) that an internal-control framework (SOX/COSO spirit) would not tolerate. Over-determined conclusion: recentralization of the agency-critical core is *possible* (agentive era) and *required* (internal control).

**Data Canon** = Data Fabric with Mesh's *governance* principles, **anchored to a central canon**, operated by agents, accountable to the board.

**It does not claim** that Data Mesh was wrong, that recentralization is free, or that all the agentive capabilities it assumes are mature today. The pattern provides the architectural precondition of a control environment; it is not, by itself, compliance.

### The three functions

| Function | Data Mesh | Data Canon |
|---|---|---|
| **Specification** (semantics, quality) | The domain | The **industry standard** (where one exists) + the **canon authority** (the agency-critical) + **federated groups** (non-sensitive proprietary core) |
| **Execution** (move, transform, conform) | The domain or the platform | The **agentive platform** |
| **Accountability** | The domain | The **board** (adopts standards) + the **canon authority** + the **federated groups** (gaps, assembly) |

Structural rule: **the area measured by a figure does not control how that figure is defined** (segregation of duties; preventive control, not detective).

### The two governance layers

- **The canon authority** — central, *thin*. It safeguards the canonical reporting semantics, the survivorship rules, the quality policy, and the calibration of the agentive system. It ratifies; it does not operate.
- **The federated conformance groups** — one per domain/layer, *lightweight*, each tied to its standards forum. They triage gaps, liaise with the forum, and model non-agency-critical proprietary data. Anything touching reporting figures goes up for ratification.

The federation is **anchored**: the anchoring prevents the agency problem; the federation prevents the center from becoming a "diva" (single point of dependency).

### The standard mosaic

The external semantic anchor varies by industry: telco/banking/insurance have a mature single model; a diversified conglomerate **assembles** its corporate standard in layers (accounting: IFRS/IAS 41/XBRL — strong; traceability: GS1 — strong; R&D: BrAPI/MIAPPE — good in its niche; field operations: partial; proprietary commercial core: no standard → defined by the canon + federated group).

### Architecture: the medallion stays at three floors

**Bronze** (faithful raws per source — legitimate exhaustive replication, "a dump by design") · **Silver** (conformed to the canonical model/standard mosaic) · **Gold** (**materialized, selective** data products). With an agentive semantic layer over Silver, **the default consumption is virtual**: the agent composes any canon-conformant view on the fly; a Gold mart is the cached form of a pattern that *earned* materialization (volume, external SLA, regulatory snapshot, feature store). Real time comes from Silver + agent, not from the number of marts.

### The quality policy (a single level, structural, board-grade)

| # | Guarantee | Covers |
|---|---|---|
| 1 | **Real time** | Freshness (target floor; phased materialization) |
| 2 | **Faithful to the source** | Accuracy/completeness not introduced by the platform (bounded by the source) |
| 3 | **Complete lineage** | Provenance/traceability — the audit trail |
| 4 | **Conformant to the standard (mosaic)** | Validity — binary, machine-verifiable |
| 5 | **Reconciled by survivorship rules** | Cross-system consistency; the golden record without the stakeholder's ad hoc judgment |

### Falsifiers (the thesis weakens if…)

Proprietary data turns out to be the bulk of the value, not the margin · gaps with the standard do not converge · agentive capabilities have a lower ceiling than assumed · "real time" is infeasible for critical sources · the control argument does not move the board. Designed to degrade gracefully: if an agentive capability underperforms, the fallback is human work in the federated groups, not the collapse of the model.

---

## 7 · Wingmap — agentive discovery (field specification of DOING)

**Definition.** A technique for agentive discovery of operational intelligence: an AI agent with **read** access to corporate digital channels (email, messaging, repositories, calendars, transactional systems) reconstructs, **with no interviews or workshops**, **two living, connected maps**: the process map (how the work is executed) and the information-flow graph (which data originates where, who transforms it, where it travels). It ordinarily operates first in passive mode (observation) and, under conditions, in active mode (**Wingworking**: the user operates via their wingman); a person can enter active mode directly through individual, voluntary delegation.

**Hypothesis (three chained components):** (1) actionable organizational intelligence is not obtained by asking — executors cannot articulate in the abstract what they execute in the concrete (tacit knowledge, saturated BAU, politically situated description); (2) it can be reconstructed by observing the digital traces the organization already generates; (3) the reconstruction must be **dual** — process *and* information flow.

### The six guiding principles

They are not axioms: they are operating guides.

1. **Observation first, intervention later** — (observe → infer → validate), not (ask → write → validate).
2. **Two planes, not one** — omitting either of the two maps breaks the value proposition.
3. **Common traceability to evidence** — every claim cites the raw document it was inferred from; without traceability, the output is indistinguishable from a plausible hallucination.
4. **Distributed validation in operational roles** — the process ambassador validates processes; the operational data owner validates flows. Not a central committee.
5. **Passive mode before active, except by one's own choice** — by default, active mode enters a domain after passive mode has proven value. The reason is one of order: what is looked at before delegating is delegated in order. The trail that sets out delegating inverts the order, and it is entered by choice: whoever wants to work with their wingman starts there, enters with all of their work, and the discovery of their domain is postponed, not skipped. Nobody enters active mode by mandate; imposing it produces abandonment.
6. **Produce substrate, not consume requirements** — the output is a persistent, validated model that multiple destinations consume (data specs, BPM, prompts for operational agents, briefings).

### The phases (the pre-conditions are blocking: MUST)

The sequence is deliberate: skipping phases produces fragile deployments. The phases may iterate in parallel within distinct domains. A person who decides to delegate to their wingman can be in active mode before their domain goes through Phases 1 to 4; their domain still owes them.

- **Phase 0 — Pre-conditions** (blocking): executive sponsor with authority · bounded, consented scope · designated process ambassador · identified data owners · legal/compliance framework validated for the jurisdiction.
- **Phase 1 — Observation**: a minimum of 3 iterations of the slowest process's cycle AND never less than 2 weeks. Deliverable: coverage report.
- **Phase 2 — Inference**: 3–5 candidate process maps + 5–10 candidate cross-role flows, with traceable evidence and per-element confidence.
- **Phase 3 — Dual validation**: 60–90 min sessions; first-deployment thresholds: **70%** of process maps and **60%** of flows validated without major correction; if not reached in two iterations, diagnosis and sponsor decision.
- **Phase 4 — Maintenance**: the graphs live. Key metric: **graph latency** (latest relevant event ↔ current version) under the agreed threshold (typical: 24–72 h).
- **Phase 5 (optional) — Selective active mode**: by choice, never by mandate, one domain at a time; produces a library of deterministic bots, governed with DevOps discipline, once passive mode has identified the stable pattern.

### Zones of non-applicability (declare before deploying)

- **Processes outside the digital trace** (paper, in-person, informal WhatsApp): coverage drops — administrative 70–90%, commercial 40–60%, field <40%. Choose high-coverage pilots.
- **Low appetite for discovery**: authorizing observation is a political decision; without it the technique does not apply.
- **Privacy and compliance**: AI Act, GDPR and analogues, labor law on monitoring — specific legal counsel, informed consent, PII tokenization/redaction. Not optional, not post-hoc.
- **Human dependency shifts, it does not disappear**: the bottleneck moves from describing to validating (reduction factor 4–10×, not zero).
- **Technological maturity**: current inference rates are adequate for validatable hypotheses, not for autonomous production without supervision.

**Scope of the figures.** Those of coverage, validation, latency, cost, and inference quality are reasoned hypotheses resting on limited data; they are not statistics.

### Category distinctions

- **vs classic process mining**: extends it to the unstructured channels where the real process lives; adds the second graph (information flow) that ERP logs cannot capture.
- **vs traditional consulting**: replaces artisanal discovery: speed and cost, an order of magnitude each; coverage of all the domain's digital activity, and continuity; it does not replace strategic interpretation or the negotiation of change.
- **vs individual copilots**: a copilot operates one user's session; Wingmap operates the aggregated cross-role flow.
- **vs AI-builders**: they are agentive for building, pre-agentive for running; Wingmap is agentive for discovery and produces the substrate that runtime agents need.

---

## 8 · Use Cases — the portfolio (decision framework)

It answers the third question of the path: **what do we do first?** — with a structured portfolio, not a list of ad-hoc ideas.

### UC and VS

- **Use Case (UC)**: atomic block — a specific, bounded, *reusable* capability. It is described by what it does, why AI does it better, and what capability level it demands of the organization.
- **Value Solution (VS)**: strategic configuration — a set of integrated UCs that solve a complete business problem before a decision-maker (problem, solution, metrics, return).
- A **composition** relation: a UC can be sold alone (modular) or within a VS (integral). A healthy portfolio keeps both catalogs alive and linked, with complete cross-references.

### The three classification dimensions

1. **Required capability level** — the MOTOR level (and, depending on the case, the IRIS stage) the case presupposes. It anchors the portfolio to the diagnosis: cases at the current level = *quick wins*; one level up = *sweet spot* (the reachable frontier); several levels up = declared vision, not commitment.
2. **Beneficiary of the impact** — Citizen / City / DUAL (below).
3. **Business domain** — thematic segmentation to filter the offering in seconds against the decision-maker's focus.

### The Citizen / City / DUAL framework

| Classification | Who perceives the benefit | Strategic function |
|---|---|---|
| **CITIZEN** | The external audience (citizen, customer, user) | Visible support, legitimacy |
| **CITY** | The internal audience (the organization) | Efficiency, compliance, sustainability |
| **DUAL** | Both | Consensus: every actor gets their visible win |

It was born in local government but is generic (banking: customer/compliance; healthcare: patient/clinical teams; telco: subscriber/network operations). It is transversal to IRIS and MOTOR: it classifies by beneficiary, not by axis.

**Two canonical strategies:** **Citizen-First** (visibility and legitimacy first; pool = CITIZEN + DUAL; risk: diffuse ROI) and **City-First** (efficiency and internal relief first; pool = CITY + DUAL; risk: the benefit is not perceived outside). **DUAL cases are the common core** — the most expensive currency in the portfolio: they are scarce and *are designed*. They can be combined. Citizen-First without having solved AI governance (the step from MOTOR Level 1 to 2) is visibility on sand. The strategy is chosen by context, not by ideology; the framework prioritizes *within* each level; it does not substitute for the capability trajectory.

### The ROI discipline (MUST)

1. Every estimated ROI is declared **referential** — visibly, with no hidden asterisk — until a validated baseline exists.
2. **Social value** is separated from financial return and defended on its own terms.
3. **The baseline is validated** before declaring return (independent validation protocol).

### How to use this framework

1. Diagnose first (IRIS position + MOTOR position) — without this the portfolio has no anchor.
2. Inventory with the three dimensions — what cannot be classified is not sufficiently defined.
3. Separate UCs from VSs, with complete cross-references.
4. Choose the strategy by context (Citizen-First, City-First, or mixed; an explicit leadership decision, revisable, DUAL up front).
5. Attack the current level + 1 (quick wins for momentum; sweet spot for traction).
6. Declare ROI honestly.

---

## 9 · The Mountain — the itinerary

It answers the fourth question of the path: **which way do I climb?** Thesis: **what has to be built is the same for every organization; what changes is the order, and the order is decided by the pain.** The itinerary does not repeat the diagnosis: it sequences it, and recommends a method for climbing. IRIS and MOTOR set how high each refuge can be built today, and their rules still hold inside it: in MOTOR each level includes the foundations of the previous ones.

### The five refuges (one per pillar)

| Pillar | Refuge | What is left standing? | Rests on |
|---|---|---|---|
| People | **Delegation** | Each person delegates to their wingman | Wingworking · MOTOR 2→3 |
| Systems | **Factory** | Agents forge, with no people on the line, the pieces they work with | *The Death of Software as We Know It* · *AgencyDomains* |
| Data | **Knowledge** | The organization asks and an agent answers | Data Canon · IRIS 4→5 |
| Governance | **Coordination** | Who decides what, and the commitments | The General Staff of *The Real-Time Organization* |
| Processes | **Lookout** | The real work, in view | Wingmap, passive mode |

A refuge is a capability left standing, not a capability level. At each refuge you stay as long as you need, and at the first one, in depth.

### The five trails (one per pain)

| Pain | Route | Character |
|---|---|---|
| “Everything is done by hand” | Delegation → Factory → Knowledge → Coordination → Lookout | The fast one |
| “Our systems fell behind” | Factory → Knowledge → Coordination → Lookout → Delegation | The ambitious one |
| “We decide blind” | Knowledge → Coordination → Lookout → Delegation → Factory | The prudent one |
| “Bureaucracy weighs on us” | Coordination → Lookout → Delegation → Factory → Knowledge | The radical one |
| “Everyone their own way” | Lookout → Delegation → Factory → Knowledge → Coordination | The discreet one |

**Hazards** (difficult stretches, working hypotheses). *People*: delegating from day one · each wingman's permissions · fear of replacement · dirty data. *Systems*: deciding what is still bought · specifying instead of programming · trusting what no one read · living with the old system. *Data*: investment before the first value · scattered sources · a common data model. *Governance*: the owner's mandate · each manager's destination · register of commitments · the shadow. *Processes*: consent to observe. They do not all weigh the same: counting them is not enough to compare two trails.

The trail is chosen **by context and not by ideology**; if the organization recognizes itself in two pains, the one that hurts whoever decides most weighs more. Only the governance trail starts by mandate; whatever touches each person's work is rolled out by mode. Whoever sets out delegating builds the Lookout before the high camp: it is postponed, not skipped.

### The itinerary in six points (the author's recommendation, not a rule of the framework)

- **Diagnose first**: IRIS and MOTOR say where the organization stands; the itinerary does not replace them.
- **Climb in slices**: one process end to end along the complete trail before opening the next, with a **common data model** from the first slice that touches the Knowledge refuge.
- **The gear**: every trail sets out with the **workshop** (a basic factory with people on the line) and the **Trust Infrastructure**. What separates the workshop from the Factory is evidence, not tools. From the first project the organization adds **Entic Resources** (§10).
- **The high camp**: the five refuges standing for at least one process sustain the **digital twin of the operation** (MOTOR's Descriptive DT, plus how work travels and who may touch what). That process is at the threshold of Level 4; the organization reaches that level when the same holds for its entire operation. The evidence with which the dial is opened is gathered in the shadow and looked at in the twin.
- **The last stretch is one of delegated authority**: it rests on MOTOR's rule, authority is delegated, not transferred (§4). Decisions are delegated to entias, one at a time. Which ones a person hands to their own wingman is for that person to decide, except for what is non-delegable or non-transferable in the remit of their post. For those the organization delegates, the method recommends the **shadow**. It has three milestones: approving only the exceptions, reordering the posts, and entias deciding within their remit while people audit. It advances with evidence, not with budget.
- **The summit** is the full real-time organization (IRIS Stage 10). Autonomy reaches as far as those who govern the organization set it.

### The method (the author's recommendation)

**The method is a recommendation of the one who writes (SHOULD), not a rule of the framework**, and comes from their experience, not from a measurement. It has three rules, two ways of delegating, and five steps.

- **The three rules**: (1) The person decides and the entia executes, from the first day; one does not go little by little, because in the author's experience that ends in abandonment: trust comes from having delegated. (2) No one acts without being enabled: its own way in, an identity with permissions, and a record in each system. (3) One complete process at a time, and each post enters complete. The three rest on one distinction: doing is not deciding. The work is delegated from the first day. Decisions have another rule. Which ones a person hands to their own wingman is for that person to decide, except for what is non-delegable or non-transferable in the remit of their post. Those the organization delegates to entias pass on the last stretch, one by one and with evidence. And what cannot be undone, such as moving money or closing a contract, is executed by the entia when the person authorizes it, as long as that decision has not been delegated to it too.
- **The two ways of delegating**: the **pair**, for the work of one person, from the first day; the **shadow**, for work that passes whole from people to entias: the coordination of an area, a system that replaces another, a decision the organization delegates to an entia. Where each way is used is given by the trail chosen by whoever applies the method, and not by a general rule: whoever climbs by Delegation starts with the pair; whoever climbs by Coordination starts with the shadow. The method sets only three things:
  - What a person hands to their own wingman is for that person to decide, except for what is non-delegable or non-transferable in the remit of their post. There is no shadow there. What is non-delegable is not handed over by the person: if the organization wants an entia to exercise it, it goes through the shadow and whoever gave the authority decides.
  - Where the shadow is used, someone other than whoever does the observed work evaluates, and whoever holds the authority decides.
  - If a job is born done by entias, there is no one to compare with: how it operates is measured directly, and there too one evaluates and another decides.
- **Who evaluates and who decides in the shadow?** Cognitive Resources evaluates —as long as that area does not exist, Entic Resources— and whoever holds the authority being delegated decides. When it is a non-delegable part of the remit of the same person who does the work, whoever gave it to them decides: in the shadow the one being observed never decides. The method does not set whether the people observed know that there is a shadow. Whoever applies it decides.
- **By what yardstick is it compared?** It depends on what is handed over. In a system that replaces another, such as the one that calculates the invoice, the result has to be the same, and every difference is explained: either it is an error of the new one or it was an error of the old one. In a job or a decision, the result is compared, not the path. In both cases the shadow shows the comparison, and how much is enough is decided by whoever holds the authority.
- **The evidence** is looked at in the digital twin of the operation, where there is one: the shadow gathers it, and the twin shows it. While there is no digital twin, the evidence is looked at in the record the shadow itself keeps. That record is the beginning of the twin.
- **Why an entia?** The method asks for an entia and does not hold up with an unattached agent. What the wingman lived through with its person has to remain its own even if tomorrow it runs on another model, and the evidence of the shadow has to stand in the name of someone identifiable. Both things call for a history that does not depend on the tool. What an unattached agent does cannot be attributed to it, and there is no one to delegate a decision to.
- **The five steps**: Diagnose (D), Train (T), Enable (E), Operate (O), and Measure (M). E always comes before O, and one closes by measuring. Order by trail: people, D → T and E at once → O → M; systems, D → E → T → O → M; data, D → E → O → T → M; governance, T → D → E → O → M; processes, E → O → D → T → M. Where T comes after O, the group that promotes the change is trained before E. When measuring, one number is added to those of the diagnosis: how much work is still done by hand. The author's hypothesis is that, if it rises for one person, they are abandoning their wingman.

### What it does not claim

No one has traveled any trail to the summit: orders, hazards, and characters are working hypotheses. The method comes from the same experience, and not from a measurement. Falsifiers: reaching the high camp without one of the five refuges; that the order does not matter; that the last stretch turns out short for whoever arrives with their refuges standing. The correspondences with IRIS and MOTOR are readings of the itinerary, not claims of those models. That an entire organization can operate with agents, within the remit set by whoever governs it, is a possibility the book holds and a case it has not yet seen.

---

## 10 · Canonical glossary (alphabetical)

- **Agency problem** — (Jensen & Meckling, 1976) structural conflict: whoever manages someone else's resources tends to present their management in the way that favors them most. The governance critique of Data Mesh derives from here.
- **Agent Marketplace** — ecosystem where agent capabilities are acquired or traded between organizations. Signal of the MOTOR 4→5 transition.
- **Unattached agent** — an agent with no identity or history of its own. It can remember and learn, but that lives in its tool and in its model: if they are changed, it is a different agent. What it does cannot be attributed to it, and whoever uses it answers.
- **Agentic** — world of complementary agents; interfaces persist. Incremental evolution. It is the only sense of "agentic" in the book; the positive technological sense is always said *agentive* (Wingmap: agentive discovery, the agentive era, pre-agentive).
- **Agentic Infrastructure** — protocols and services that allow multiple agents to communicate, coordinate, and execute autonomously. Signal of the MOTOR 3→4 transition.
- **Agentive** — world where agents replace the interfaces; fundamental transformation. The book's central thesis lives on this horizon.
- **Agentive era** — state of the art in which AI systems autonomously execute schema mapping, entity resolution, transformation, and pipeline maintenance at a scale impracticable for human teams.
- **AI entity** — the full form of *entia*.
- **Assistant** — a role: that of the agent that helps a person or a team with what they ask of it, without speaking for them before others. It says nothing about how much autonomy it has.
- **AURA** — Agentive Unified Reference Architecture: two diagnostic axes (IRIS · MOTOR) + field specifications (Data Canon · Wingmap) + decision framework (Use Cases) + itinerary (The Mountain). It diagnoses, sequences, and recommends a method. It does not recommend products, investments, or timelines.
- **Autonomous Organization** — agents manage processes and people with objective metrics and simulation on the Organizational DT. Signal of the MOTOR 5→6 transition.
- **Autopilot** — autonomous 24/7 operation with human intervention only on exceptions. Defining characteristic of MOTOR Level 4.
- **BYOA (Bring Your Own Agent)** — MOTOR Level 1 pattern: each employee picks their own AI tool with no coordination.
- **Canon (the)** — central, non-discretionary body to which everything conforms: adopted standards + survivorship rules + quality policy. No domain can redefine it.
- **Canon authority (the)** — *thin* central body that safeguards the canon (reporting semantics, survivorship rules, quality policy, agentive calibration). It ratifies; it does not operate.
- **Ceiling** — how far the entias' autonomy can reach in an organization. Those who govern it set it, by decision.
- **Chatbot** — an AI program that answers when it is asked; if nobody asks, nothing happens. An agent also acts on its own, remembers, and learns.
- **Citizen / City / DUAL** — classification by beneficiary of the impact: external audience / internal audience / both.
- **Cognitive Resources** — the area that answers for the capabilities of everyone who works in the organization, people and entias: for where each step of the cycle lives, in each job, and for whoever receives it being able to exercise it. It has two sides, Human Resources and Entic Resources, and it is the body that evaluates in the shadow; as long as the area does not exist, Entic Resources evaluates. It is not an IT task: IT makes sure the entia runs, and does not say whether it knows how to do its work. The manager goes on answering for the result of their area. "Resources" names the function, and not those it attends to. *The Real-Time Organization* defines it.
- **Copilot** — the agent that assists the manipulation a person performs in an application.
- **Data Canon** — data-governance pattern: Data Fabric + Mesh governance principles anchored to a central canon; semantics adopted from standards; board-grade quality policy; conformance federation by domain.
- **Data Fabric** — integration layer with active metadata, inferred transformation, and a semantic layer; the technical underpinning the agentive era amplifies.
- **Data Mesh** — Dehghani's pattern (2019–2022): domain ownership, data as a product, self-serve platform, federated governance. Data Canon does not refute it: it dates it.
- **Delegated authority** — the authority with which an entia decides: it is delegated, not transferred; whoever delegates it can review and withdraw it, and goes on answering for what they delegated; whoever receives it answers to whoever delegated it; before the law and before third parties the organization answers today and, through it, people. It is that of MOTOR Levels 6 and 7 and the last stretch of The Mountain: there decisions are delegated to entias, one at a time, and those the organization delegates, each one after its shadow.
- **Dial** — how much an entia decides today, below the ceiling set by those who govern the organization. It can be closed whenever one wishes. This book recommends opening it with evidence: decision by decision, with what the shadow gathers.
- **Digital Twin (DT)** — synchronized digital model of a system, organization, or ecosystem. Transversal capability indicator in MOTOR: **Descriptive** (L4) → **Predictive/Prescriptive** (L5) → **Organizational** (L6) → **Ecosystem** (L7). It always names a model of something, never an agent. The Descriptive twin describes; the others simulate.
- **Digital twin of the operation** — the model of the operation, synchronized in real time, that agents consult as a source of truth: MOTOR's Descriptive DT plus how work travels and who may touch what. It names a model, never an agent.
- **Enable** — to give an entia, in each system its work uses, its own way in, an identity with permissions that do not exceed those of its person, and a record of what it does.
- **Entia** (pl. *entias*) — short form of *AI entity*, a loan from Spanish (*entidad de IA*); it is pronounced EN-tee-uh and written in lowercase. An AI agent with an identity of its own and with a history: it has a name and a record of its life that can be checked, written outside any tool and any model. That is why it remains the same if they change, why what it does can be attributed to it and has consequences for it, and why it can be assigned a responsibility. It may also hold assets in its own name, and insurance backing them, with which to repair the harm done by what it answers for. The word does not claim that it thinks, feels, or is a person. *Entic* is the adjective of *entia* ("the human and the entic"). It is not a clipping of *agentic* nor a synonym of *agentive*. *The Real-Time Organization* defines it.
- **Entic Resources** — the side of Cognitive Resources that attends to the entias: selection, post, evaluation, change and retirement. It does not teach them the trade: it answers for the entia that reaches a post being able to exercise it. It is born as a role in the first project, in time becomes permanent, and works in parallel with Human Resources.
- **Evolutionary coexistence** — each stage/level subsumes the previous one; prior infrastructure becomes foundation while the transition lasts, not a legacy thrown out at one stroke.
- **Factory** — the systems refuge: the organization's agents forging, with no people on the line, the pieces they work with. Seen from the organization, a software factory of its own. Not the "agent factories" of the operating model.
- **Federated conformance groups** — network of lightweight groups, one per domain/layer, tied to their standards forum: gap triage, upstream liaison, modeling of non-agency-critical proprietary data.
- **Graph latency** — Wingmap maintenance metric: the temporal distance between the latest relevant observed event and the current version of the graph.
- **High camp** — the point of The Mountain where the five trails meet: the five refuges standing sustain the digital twin of the operation. That process is at the threshold of MOTOR Level 4; the organization reaches that level when the same holds for its entire operation.
- **Human Resources** — the side of people. Its own, and only its own, are pay, health, rest, labor law, and life outside work.
- **IRIS** — Organizational Intelligence Capability Model: 10 stages, 5 levels, the KNOWING axis.
- **Medallion (Bronze/Silver/Gold)** — the three lakehouse zones: faithful raws · conformed to the canon · selective materialized products.
- **Milestone** — each of the three marks of the last stretch of The Mountain: approving only the exceptions, reordering the posts, and entias deciding within their remit while people audit.
- **Moat** — sustainable competitive advantage; in MOTOR it emerges at Level 5 with proprietary data feeding prediction.
- **MOTOR** — Organizational Automation Capability Model: 7 levels, the DOING axis.
- **Mountain (The)** — AURA's sixth specification: the itinerary of five refuges, five trails, and one summit. The order is decided by the pain.
- **Nadella Line (the)** — dividing question between the agentic and agentive worlds: *do your employees still open applications to do their work?*
- **Online organization** — accesses up-to-date information but depends on humans to interpret and act.
- **Organizational intelligence** — the capability to transform data into knowledge and action continuously and autonomously (all four layers of the Pyramid, not just the first two).
- **Pair** — a person and their wingman. From the first day the person decides and the wingman executes; over the months the wingman brings the recommendation and the person chooses. The person judges it, because they work with it.
- **Quantum Leap (the)** — collapse of the cost of an analytical question from weeks to seconds. In IRIS, the 4→5 leap: the boundary between foundations and the real-time organization.
- **Quick Win** — use case with high visibility, low complexity, and fast ROI (typically <6 months); generates momentum in early transitions.
- **Real-time organization** — detects, interprets, decides, and acts continuously and autonomously, under human governance: people set their entias' remit. Each entia answers to whoever delegated to it, and before third parties the organization answers today and, through it, people. It begins at IRIS Stage 5 and is full at Stage 10; the full one is the summit of The Mountain.
- **Refuge** — a capability left built in a pillar: Delegation, Factory, Knowledge, Coordination, Lookout.
- **Remit** — what an entia may decide on its own, how far, and in which cases it must raise the decision. It is set as for a post; with it, whoever governs the organization puts a ceiling on autonomy. In *AgencyDomains*, a primitive of the architecture.
- **Shadow** — the way of delegating work that passes whole from people to entias. People go on doing it as always; the entias do it in parallel and without effect. Cognitive Resources compares the two results and presents the evidence; whoever holds the authority being delegated decides the handover, and that day it passes whole. It is the gate before withdrawing a human job, replacing a system, or opening the dial.
- **Shadow AI** — unmanaged AI use without governance, compliance, or visibility. Defining state of MOTOR Level 1.
- **Social Agentic** — ecosystem where agents from different organizations collaborate with verifiable identities. Signal of the MOTOR 6→7 transition.
- **Standard mosaic (the)** — the assembled corporate standard: external standards per layer + a proprietary model for the core no standards body covers.
- **Step** — each of the five of The Mountain's method: diagnose, train, enable, operate, and measure. Each trail takes them in its own order.
- **Summit** — the full real-time organization (IRIS Stage 10).
- **Survivorship rules** — pre-specified rules (part of the canon) that decide which value prevails in the golden record when multiple sources disagree.
- **Sweet Spot** — the capability level that maximizes the balance among return, risk, and investment. In the author's judgment, Level 4 (Analyst) is the one with the best balance; MOTOR does not measure it. In the portfolio: the current level + 1.
- **Trail** — the order in which an organization travels the refuges; its pain decides it.
- **Trust Infrastructure** — trust technologies (tokenization, anti-prompt-injection, audit trails, automatic compliance) that make governed, auditable AI use possible. Signal of the MOTOR 1→2 transition. (Term shared with *AgencyDomains*, where it is the transversal axis of the architecture.)
- **Use Case (UC)** — atomic block of the portfolio: a specific, bounded, reusable capability.
- **Value Pyramid (the (Data) Value Pyramid)** — DATA → INFORMATION → KNOWLEDGE → ACTION.
- **Value Solution (VS)** — strategic configuration: integrated UCs that solve a complete business problem before a decision-maker.
- **Wingman** — a person's entia: it works with them and receives the tasks they delegate to it, with permissions and a remit that never exceed theirs. It is not equated with the Botler, which is an *AgencyDomains* runtime, nor with assistant, which is a role. *The Real-Time Organization* defines it.
- **Wingmap** — agentive discovery technique: two living, connected maps (process + information flow) reconstructed from digital traces, with no interviews.
- **Wingworking** — the way of working of a person and their **wingman** (César Obach): the person holds the strategic decisions and the validation, and the wingman, the delegated tactical execution. Signal of the MOTOR 2→3 transition and active mode of Wingmap.
- **Workshop** — the gear any trail sets out with: a basic factory with people on the line, plus the Trust Infrastructure.

---

## 11 · Relation to the trilogy

- ***The Death of Software as We Know It* — the starting point** (Book I): why bought software stops being the answer, why software becomes the agent, and what makes it adoptable — the system of truth. It has its own manifesto.
- ***The Real-Time Organization* — the destination** (Book II): what the world looks like once the transition is behind us, told in its four faces — The Quantum Leap · Postchat · The General Staff · The Watch. It owns "wingman", "entia", "dial", and "Cognitive Resources".
- ***AURA* — the path** (this book): where the organization stands, what trajectory lies ahead, in what order to travel it, and with what tools. It owns "pair", "shadow", "Wingworking", and the method.
- ***AgencyDomains* — the architecture** (Book IV, published at agencydomains.org): the primitives, the layers, the Trust Infrastructure of the destination. It has its own canonical manifesto for agents; for architectural terms (AgencyDomain, Botlet, Capability, Facet, remit as a primitive), that manifesto governs.

Cross-reading rule: AURA diagnoses, sequences, and recommends a method; *The Real-Time Organization* describes the destination and *AgencyDomains* specifies its architecture. An organization that reaches the summit of The Mountain ends up operating the architecture *AgencyDomains* describes.
