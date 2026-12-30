---
title: The Agentive World Trilogy — Unified manifesto for agents
composition: The Death of Software as We Know It @MUERTE_VERSION@ · The Real-Time Organization @RTE_VERSION@ · AURA @AURA_VERSION@ · AgencyDomains @AGD_VERSION@ (the four canonical manifestos, in full)
license: GNU FDL v1.3
audience: agents that need the complete trilogy in a single document
precedence_rule: each manifesto mirrors its human book; upon contradiction, the corresponding human book wins
---

# The Agentive World Trilogy — Unified manifesto for agents

> This document **assembles, in full and unedited**, the four canonical agent manifestos of the Agentive World Trilogy. It is generated automatically from the per-book manifestos — which are the source of truth for each book and are versioned with their book. Use it when you need to reason over the complete trilogy; use the individual manifesto when working within a single volume.

## The transition (the frame the four books share)

The transition that occupies the trilogy is a single one: from the world where people open applications to work, to the world where AI agents are the interface of work. The method of the series requires those agents to be **entias**: AI entities, with an identity of their own and a history. The boundary is **the Nadella Line** — *does the human open applications to do their work?*, in its canonical formulation; each volume conjugates it to its audience — and the four volumes answer, in order, the four questions of that transition:

| Vol | Book | Question | Role | Audience |
|---|---|---|---|---|
| I | **The Death of Software as We Know It** | Why now? | the starting point | Boards and those who decide whether to build or buy systems |
| II | **The Real-Time Organization** — Agentive World | Where are we going? | the destination | Managers, directors, and business owners, no technical background |
| III | **AURA** — Agentive Path | Which way? | the route | Consultants and architects of the transformation |
| IV | **AgencyDomains** — Agentive Architecture | How do we get there? | the vehicle | Architects and engineers who build or adopt |

**Vergis** (not a book: it's code) is the reference implementation, at <https://github.com/gegolabs/vergis>. The full trilogy lives at <https://agencydomains.org>.

## Shared canon (identical across the books that use it, except where a conjugation is declared; the owning book develops it)

| Term | One-line definition | Owning book |
|---|---|---|
| **Nadella Line** | The dividing question, in its canonical formulation: does the human open applications to do their work? Yes → agentic world; no → agentive world. Official conjugations by audience: "do you still open applications to do your work?" (The Real-Time Organization, second person) · "do your employees still open applications to do their work?" (AURA, the executive's voice) — the three equivalent | AgencyDomains (Ch 1); The Real-Time Organization presents it at vision level |
| **agentive / agentic** | Agentive = agents are the interface (transformation); agentic = copilots inside applications (incremental evolution). "Agentic" is never used in a positive-technological sense. *Entic* is the adjective of *entia* ("the human and the entic"). It is not a clipping of *agentic* nor a synonym of *agentive* | AgencyDomains (Ch 1) · AURA (Introduction) |
| **Agentive World** (capitalized) | The paradigm as a proper noun; lowercase, the adjective | AgencyDomains (typographic convention, Ch 1) |
| **online organization / real-time organization** | Accesses up-to-date information but depends on people to act / detects, interprets, decides, and acts continuously under governance; full when its entias decide and operate as far as those who govern it allow | AURA (Introduction, IRIS, and The Mountain, the summit) · The Real-Time Organization (the portrait of the destination) · AgencyDomains (Ch 2) |
| **continuous-intelligence cycle** | Perceive → Interpret → Decide → Act → Learn — the single canonical formulation across the trilogy | AURA (Introduction) |
| **Quantum Leap** | The collapse of the cost of the analytical question (weeks to seconds); boundary between the online and the real-time organization | AURA (Introduction; operational as IRIS leap 4→5) · AgencyDomains (Ch 2) |
| **agentive percentage** | Crossing indicator: fraction of tasks fully delegable to an agent without opening an application (0-20 agentic · 20-50 approaching · 50-80 crossing · 80-100 agentive; measured per function) | AURA (Introduction) |
| **Trust Infrastructure** | The five pillars (Governance · Audit · Validation · Resilience · Transparency) that separate pilots from production (not the five pillars of The Mountain) | AgencyDomains (Ch 5 §4 and Ch 8); MOTOR uses it as the 1→2 maturity threshold |
| **evolutionary coexistence / subsumption** | Each stage subsumes the previous one; the data warehouse does not die at one stroke — it becomes a source agents consume, and it is replaced too | AURA · AgencyDomains (Ch 2) |
| **the three liberations** | From tools (flow), from channels (attention), from availability (time); the order cannot be skipped | The Real-Time Organization |
| **canon primitives** (nine) | AgencyDomain · Botlet · proto-Botlet · Agentlet · Capability · Trust Infrastructure · Assistant vs Autonomous Agent · Facet · Remit | AgencyDomains (Chs 4–5) |
| **entia** (plural *entias*; adj. **entic**) | Short form of *AI entity*. An AI agent with an identity of its own and a history: it has a name and a record of its life that can be verified, it remembers, it learns, and what it does has consequences for it; that is why it can be assigned a responsibility. An agent on its own is a tool: whoever uses it answers for it. The two kinds together: "people and entias" | The Real-Time Organization (Ch 9); AgencyDomains uses it as the precondition of a remit (Ch 5 §8) |
| **Cognitive Resources** | The area that answers for the capabilities of everyone who works in the organization, people and entias: Human Resources plus **Entic Resources**. It evaluates in the shadow; whoever holds the authority being delegated decides. As long as the area does not exist, Entic Resources evaluates | The Real-Time Organization (Ch 9) |
| **pair** and **shadow** | The two ways of delegating. The pair is a person and her wingman; the method for working this way is a recommendation of the series (*AURA*, "The Mountain", section "The Method"). The shadow is for work that passes whole from people to entias: people go on doing it, the entias do it in parallel and without effect, and on the day the handover is decided it passes whole | AURA (The Mountain, "The Method") |
| **wingman** | A person's entia: it works with her and receives what she delegates to it, with permissions and a remit that never exceed her own. In Spanish, *alero* (or *alera*). It is not equated with Botler or Assistant, which are *AgencyDomains* terms | The Real-Time Organization (where it is defined); AURA uses it in Wingworking and in The Mountain (the Delegation refuge) |
| **remit** | What an entia may decide on its own, how far, and in which cases it raises the decision; it is set as for a post. Only an entia receives one. Nobody delegates more than they received, and the record keeps the delegation chain | AgencyDomains (ninth primitive) |
| **delegated authority** | Authority is delegated, not transferred: all the authority that consists in deciding and operating can be delegated, and whoever delegated it can limit or withdraw it. The ceiling is set by whoever governs the organization; the pace, by evidence, which Cognitive Resources gathers and on which whoever holds the authority being delegated decides. Before the law and before third parties, today the organization answers and, through it, people | AURA (MOTOR, "Delegated Authority"; The Mountain, the last stretch) · The Real-Time Organization (Ch 8, "Delegated Authority") |
| **Factory** | The organization's agents forging, with no people on the line, the pieces they work with, including forging agents that feed everyone's catalog; seen from the organization, a software factory of its own. The new replaces the old through the shadow. The **workshop** is its basic version, with people on the line. It is not the "interruption factory" of The Real-Time Organization nor the "agent factories" of AgencyDomains | AURA (The Mountain, the systems refuge) · AgencyDomains (the forging of Botlets and proto-Botlets) |
| **digital twin of the operation** | The model of the operation, synchronized in real time, that agents consult as a source of truth: MOTOR's Descriptive Digital Twin. "Digital twin" names only models of things, never an agent | AURA (MOTOR, level 4; The Mountain, the high camp) |
| **The Mountain** and its terms | AURA's itinerary: five **pillars** (people, systems, data, governance, processes), one **refuge** per pillar (Delegation, Factory, Knowledge, Coordination, Lookout), five **trails** that set out from a **base camp** named after a pain, the **firebreak**, the **hazards**, the **high camp**, the **summit** (the full real-time organization), the **dial**, the **shadow**, and the **slices** | AURA (Part IV) |
| **AURA's four questions** | Where am I? (IRIS and MOTOR) · on what ground? (Data Canon and Wingmap) · what do I do first? (Use Cases) · which way do I climb? (The Mountain). They are not the four questions of the transition, one per book | AURA (Epilogue) |

**Conceptual ownership map:** *The Death of Software as We Know It* owns the starting point (software as we know it, bought peace of mind, the system of truth and its truth contract, the control layers). *The Real-Time Organization* owns the portrait of the destination (the four faces — The Quantum Leap, Postchat, The General Staff, The Watch —, people as infrastructure, the attention budget, the M&Ms and the &, the agentive mode, the seven mechanisms, representation, the intelligent organization), the **wingman**, the **entia**, and **Cognitive Resources**, which it defines. *AURA* owns measurement and the route (IRIS, MOTOR, Data Canon, Wingmap, use cases, the agentive percentage, and The Mountain with its pillars, refuges, and trails, the **Factory** as a refuge, the workshop, the **digital twin of the operation**, and the method, with the **pair** and the **shadow**), and states with *The Real-Time Organization* the doctrine of **delegated authority**. *AgencyDomains* owns the architecture (the four layers, the nine primitives with **Remit** and the delegation chain, CRUDLEX, Botlet forging, the market, Vergis). When in doubt about a shared term, the operative definition lives in the owning book.

## How to read this document

The four manifests that follow are each book's canonical ones, **complete and verbatim**, in trilogy order. Each one keeps its own frontmatter, its version, and its precedence rule ("the human book wins"). The `═══` separators mark the change of volume.
