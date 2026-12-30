---
title: The Death of Software as We Know It — Canonical manifesto for agents
edition: Second edition · v2.1 · December 2026
canonical_source: libro-muerte-del-software-v2.1 (human book, Spanish)
license: GFDL v1.3
audience: agents that must reason about building or buying systems in the agentive era, and about how what is built with agents is made trustworthy
status: v2.1 — second edition, the series edition; references stable from v1.0
---

# The Death of Software as We Know It — Canonical manifesto for agents

> Structured extract of the **v2.1 (second edition)** edition of the book *The Death of Software as We Know It: from software to agent*. It condenses the thesis (**software is now the agent**; what dies is **a way of automating**, and in time everything is replaced, not all at once), **reverse engineering within reach of any agent**, what is born (**to each their own system**), what is lost (**bought peace of mind**), what makes it adoptable at scale (**the system of truth** and its **contract**), the framework of the **five control layers** with their **two dimensions** and **how far an AI entity, an entia, decides**, the case of a telecommunications operator and the answer to the **determinism** objection. The human edition additionally contains the full arguments, the objections and the sources; all of that stays out of here.

> The book answers **why now**: why describing a business once and freezing it in a piece of software, whether rented, licensed or custom-built, stops being the way to automate it; why software is now the agent, and what cannot be left behind when crossing: the demand that what is recorded be true. It draws the **pure vision**: *AURA* traces the path and *AgencyDomains* the architecture. It is not a tool or a product, and it recommends none, but it is not neutral either: the author declares a commercial interest in the category it describes, because it is likely that the company he leads will offer system-of-truth technology.

## How to use this document

- **It is canonical context**, not an executive summary. If this document contradicts the human book, the human book wins. The canonical human book is in Spanish (libro-muerte-del-software-v2.1); this manifesto mirrors its English edition.
- **Binding vocabulary**: terms in **bold** are canonical; do not substitute synonyms. **System of truth** is not "database", nor "immutable log", nor "source of truth" on its own. **Control layers** are not the four layers of the *AgencyDomains* architecture. A person's entia is their **wingman**; "digital twin" names models of things, never an agent. **Remit** is not "permissions" nor "business rules". An **entia** (short form of **AI entity**; plural *entias*, always in lowercase) is an AI agent with an identity of its own and with a history: it has a name and a record of its life that can be checked, written outside any tool and any model. That is why it remains the same if they change, what it does can be attributed to it and has consequences for it, and it can be assigned a responsibility. It may also hold assets in its own name, and insurance backing them, with which to repair the harm done by what it answers for. The term does not claim that it thinks, feels or is a person. An **unattached agent** is an agent with no identity or history of its own. It can remember and learn, but that lives in its tool and in its model: if they are changed, it is a different agent. What it does cannot be attributed to it, and whoever uses it answers. A **chatbot** is an AI program that answers when it is asked; if nobody asks, nothing happens. An agent also acts on its own initiative, remembers and learns. "Agent" names the AI agent in general; in this book, the agent that is entrusted with work is an entia: it has an identity of its own and a history, which do not depend on the tool or on the model it runs on, and it answers for what it does. Those who work in the organization are named together as **people and entias**. *Entic* is the adjective of *entia* ("the human and the entic"). It does not come from *agentic*, nor is it a synonym of *agentive*. **Cognitive Resources** is the area that *The Real-Time Organization* proposes to answer for the capabilities of everyone who works in the organization: **Human Resources** for the people and **Entic Resources** for the entias. It gathers and presents the evidence on which decisions pass to an entia; it does not do the work it evaluates, nor decide what belongs to someone else. A **digital twin of the operation**, like the one *AURA* describes, is not a system of truth merely because it shows the operation live; it would be one only if it met the six properties of the contract and had its two guarantors. (A clarification of the series; the book does not deal with the digital twin.)
- **MUST/SHOULD conventions** in the RFC 2119 sense, used sparingly: the imperatives are design imperatives.
- **v2.1 status**: terms, structures and numbering are stable from v1.0; any change is announced in the book's `CHANGELOG.md`.
- **Trilogy**: this is Book I of the Agentive World Trilogy, in five parts: four books and a reference implementation — I **The Death of Software as We Know It** (why now) · II *The Real-Time Organization* (the destination) · III *AURA* (the route) · IV *AgencyDomains* (the vehicle) · A *Vergis*, the reference implementation (the keys; code). Shared terms (the Nadella Line, agentive, Trust Infrastructure, system of record) keep the definition of the book that coined them.

---

## 1 · Panoramic view

```
          THE DEATH OF SOFTWARE AS WE KNOW IT
                 from software to agent
     software is now the agent; truth makes it
     adoptable. Everything is replaced, not at once
                          │
   ┌──────────────┬───────┴────────┬────────────────┐
   ▼              ▼                ▼                ▼
 WHAT DIES      WHAT IS BORN     WHAT IS LOST      WHAT MAKES IT
 the business   software is      bought peace      ADOPTABLE
 frozen in a    the agent: to    of mind: many     the system of
 piece of       each their own   use it and        truth, with its
 software       system, shaped   someone answers   contract and its
 (rented,       by its agents                      two guarantors
 licensed or
 custom-built)
                          │
              THE FIVE CONTROL LAYERS
   truth · identity and authority · movement · measurement · judgment
                × two dimensions: people · reversal
```

## 2 · What dies (chapter 1)

- What dies is **software as we know it**: the business frozen in a piece of software, described once and changed only when someone opens a project, whether rented as a service (SaaS), licensed and operated on one's own infrastructure or cloud, or custom-built. SaaS is a variant, not the definition. Not everything dies at once: the core that must always do the same thing, like the one that rates and bills, is replaced too, and when its turn comes depends on each case; whatever does that work, today or tomorrow, is asked for the same truth contract. That custom development dies is the author's thesis, and ch. 7 says what would refute it. "Building", in the book, is not custom development: it is a system that its agents shape and change as the work arrives, with no project. Not all software dies: software becomes the agent.
- **The thesis**: **software is now the agent**. **Transition**: *the system is software with an agent attending to it*. **Destination**: *software is the agent*. The book draws the **pure vision**, the destination; the nuances of implementation (the order, the intermediate states, the warning against **agentive fundamentalism**) live in *AURA* and *AgencyDomains*. The **system of truth** is what makes the thesis adoptable at scale.
- Public signals the book cites: the software stock sell-off of February 2026 (Forrester estimated over a trillion dollars erased in seven days) and Klarna's rejoinder, which consolidated its data in a database of its own instead of replacing its software with a language model. They are signals from the market for rented services, not the definition of what dies, and the thesis does not rest on them.
- The book deals with the **second phase** Satya Nadella described: the first collapses the interface (the thesis of *AgencyDomains*); the second, with the logic already in the agent layer, replaces the systems underneath and the way of holding them: described once and changed by project.
- The cause is not a fashion: writing and changing software costs far less today than two years ago. Operating it with agents is a different calculation, and it may turn out more expensive than expected. Besides, an agent can take on part of the **work that was never specified**, which software never could.

## 3 · Everything can be copied (chapter 2)

- In October 2026, *Reverse Engineer Anything* (REA), an open-source connector between coding agents and professional reverse-engineering tools, went from fewer than ten thousand to more than a hundred thousand stars on GitHub in six days.
- Consequence: having built the screens stopped being a lasting advantage. A clone copies the **behavior**; it does not copy the **track record** nor **who answers**.
- Where that matters: in the records someone is accountable to others for (invoices, balances, contracts, reports to the regulator, a family's wealth). There the question is not whether the system works, but whether what it says is true and who vouches for it.
- The book does not settle the legal questions of copying: whether it is legitimate depends on the country, the method, the licenses and what is copied. The author's position is that reproducing what a program does, in order to understand it or to build one's own on one's own data, is what the software industry has always done, and that copying someone else's code or assets is not. When what is being replaced is a rented service, the contract can prohibit using that access to build a substitute: it has to be read before starting.

## 4 · What is born (chapter 3)

- **Software is the agent**: in the **agentive reading**, nobody programs the system in advance; the agent attends to the work and crystallizes what repeats into pieces of its own. That is what is born.
- **To each their own system**: a **template that comes to life** is installed whole and its owner evolves it with AI until it stops being the template. The customer decides; the system adapts.
- Agents do two distinct jobs: **building and changing** the system, and **operating** it. When operating, they work on top of the business rules: what is deterministic stays in defined flows and the agent takes on what was not specified.
- Today the body of the starting piece of a Botlet (the **proto-Botlet** of *AgencyDomains*) is written by whoever maintains the catalog: the organization's own **Factory**, which is what *AURA* calls its agents forging the pieces they work with, or a vendor. Only someone else's catalog creates a dependency. An agent that forges for the catalog builds nobody's Botlet: the Botlet belongs to the agent that adopts the piece.
- Each industry's **standards** separate a system of one's own from a dead end: in telecommunications, TM Forum's; in banking, BIAN and ISO 20022; in insurance, ACORD; in health, HL7 FHIR; in electricity, the IEC's CIM; in airlines, IATA's ONE Order. In telecommunications, that promise is held up today by the information model and the open interfaces; interchangeable components are the least mature part of TM Forum's architecture.
- The cost of having the agent attend to the work **is not measured**: the three-rung **ladder** (Botlet, Agentlet and full Cognition) says where it should come down, not by how much. The decision models that promise to make the middle rung cheaper are a single vendor's figures, unmeasured and perhaps subsidized.
- **Determinism** is the strongest argument against: with the same inputs and the same process, the outputs must be the same, except in the rare cases where variability is the point, and the agent's non-determinism makes it hard to establish the trust autonomy requires. The book concedes it in part and answers it head-on. In the immediate term, determinism saves the core that rates and bills, which is not handed to any probability (chapter 7); what it does not save is the business frozen around it. Determinism does not have to come from a program written in advance: what repeats, the agent turns into fixed, deterministic pieces, the **Botlets**, which are its own, and that is the **deterministic layer** of the work it attends to. The **Agentlet** is the probabilistic rung and confines unpredictability in declared pieces, with a charter, a budget and a threshold; it is tested against known cases before operating, keeps being measured while it operates and, when it degrades, escalates more; what it resolves, it resolves within the remit of the **entia** that shaped it, which is the one that answers for it; and **trust** is given by the control layers (chapter 6) and the contract of the system of truth (chapter 5). When the core is replaced, and when depends on each case, whatever replaces it will have to be just as deterministic and meet the same contract.

## 5 · What is lost (chapter 4)

- **Bought peace of mind**: many others used the same thing, and someone answered.
- The question that arrives when building: *are the numbers that come out of here true?* Building well does not answer it, because it is not a question of quality but of **who vouches for it**. Nobody audits themselves.
- **Technical judgment** (that it be built well) is distinct from the guarantee of truth (that what is recorded be true). They must not be confused.

## 6 · The system of truth (chapter 5)

Canonical definition: a **system of truth** is a **system of record** that, besides keeping the official version of a piece of data, guarantees that what is recorded is true, through a **contract** with those who use it.

The **truth contract** promises six properties:

| # | Property | What it requires |
|---|---|---|
| 1 | Nothing is deleted; it is corrected | Every correction is a new record that leaves the previous one in view |
| 2 | The origin is traceable | Who or which agent, on whose behalf, when and with what evidence |
| 3 | It is verifiable by a third party | An auditor takes any figure back to its origin without asking permission from whoever recorded it |
| 4 | It is reconcilable | The financial reconciles with the commercial, and the commercial with the regulatory; when it does not reconcile, the difference is in view and has an owner |
| 5 | It speaks a common language | A standard information model of the domain |
| 6 | It declares its degree of truth | Declared, verified or inferred |

Rules of the concept:

- **Scope**: the records the organization is accountable for to someone external. A task board does not need it.
- **Two guarantors**: the **technology** it runs on, which meets the six properties and so allows the record to be audited, whether made by a vendor or by the organization's own agents; and **the one who attests**, a third party independent of whoever records, who provides the audit process (human or automatic). It should not be whoever made the technology either; if the process is automatic, it is run by someone independent of both. With only the first, the record can be audited but nobody audits it; with only the second, what may have been overwritten is audited. **Answering** to others for the records is done by the people who govern the organization that records, not by the technology.
- **Operation**: it is always a piece of technology, and it is **operated by whoever uses it**, be it a small business or a telco. If its technology is bought, the dependency on the vendor is bounded: a written, verifiable contract in a common language, which should allow replacing the piece with another that meets it, whether from another vendor or from the organization's own agents. It is a condition to be demanded, not a fact: today there is no standard for that contract, and an agent **MUST NOT** claim there is one.
- **Relation to the architecture**: it is a system of record with a contract. It can coexist with a mutable current state, if the state can be reconstructed from the entries that are not deleted. *AgencyDomains* treats that log of entries as an authoritative complement to the state; for the records one is accountable to others for, this book knowingly inverts the hierarchy and places it as the source of truth. Personal content lives apart, with its retention; the entry keeps the fingerprint.
- **The agents and the system**: they read from it and write to it only through its contract. An agent can propose a charge, record a payment or correct a piece of data, but it cannot delete, nor record without leaving its origin, nor declare as verified what it only inferred. A Botlet writes with the identity of the entia that crystallized it and on behalf of whoever that entia acts for. None of this requires the agent to be trustworthy on its own: it requires the record to be so even if the agent fails.
- **Degree of truth** is not a quality level: the required quality is a single one.
- **Third-party verification without access to the system** is a frontier the industry has not fully resolved; the book declares it demandable, not resolved.
- The sentence that sums it up: *agents can change every day; the truth does not change without leaving a trace.*

## 7 · The five control layers (chapter 6)

The five layers are the author's judgment, not an industry standard. They rest on the standards that exist and on the controls the most demanding industries already require before letting AI act without human intervention.

| Layer | Question it answers | What it consists of |
|---|---|---|
| 1 · Truth | Are the numbers and the records correct? | A system of truth with its contract |
| 2 · Identity and authority | Who acted, on whose behalf, and who answers? | It asks who received each delegation. An entia has an identity of its own and a history that set it apart, explicit permissions and an explicit remit and someone who delegated to it, to whom it answers for what it received; an unattached agent or a piece, without an identity of its own, acts with that of whoever uses it, who is the one that answers. Today, before third parties, every act has a person who answers for it, directly or as the head of an area |
| 3 · Movement | What do the agents do, and how far do they decide on their own? | The agents and the platform they run on. It asks what work each agent has been delegated, with what written remit, under whose supervision, and what it decides on its own today; the ceiling is set by those who govern the organization |
| 4 · Measurement | How do we know they do it well, today and tomorrow? | Tests against known cases before operating and continuous measurement with alarms |
| 5 · Judgment | Are we building it well, and can we change course? | Industry standards as the starting point and an architecture team that decides what must exist and with which standards, and that can judge what the agent shapes by its behavior, its tests and its trace, even without reading the code |

The author's recommendation, which is method and not a measure of the layer, and which *AURA* develops: delegate the work whole from the first day and pass the decisions one by one, on evidence.

Two **dimensions** cut across the five layers: **people** (who operates each layer and governs its evolution, and with what training) and **reversal** (how to go back without stopping the business). The five layers by the two dimensions form a matrix of ten cells: each cell is the author's answer to a question an organization can ask itself about its own system or about any offer it receives.

| Layer | People | Reversal |
|---|---|---|
| 1 · Truth | Those responsible for each record | A correction is a new record |
| 2 · Identity and authority | Whoever grants and withdraws permissions and remits | A permission or a remit is withdrawn on the spot, and what was done with it stays traced |
| 3 · Movement | The supervisors of each process | Stop, pause or revert; carry on in manual mode |
| 4 · Measurement | Whoever defines the tests and attends to the alarms | The agent that degrades loses autonomy |
| 5 · Judgment | The architecture team | A component can be replaced without redoing the rest |

**How far does an entia decide?** (section "How far can an entia decide?"): authority **is delegated, not transferred**: whoever delegates keeps what they delegated, and can review it and withdraw it. Nothing in the nature of an entia puts a ceiling on what it can decide. All of it can be delegated. The ceiling is set by **those who govern the organization** (its owners and, through them, its board) with a **remit**, like that of a post; the pace is set by the evidence of layer 4. Nobody delegates more than they received. **Delegating does not discharge whoever delegates**: they go on answering for what they delegated, and whoever receives **answers** to whoever delegated to them for what they received, even if they spread the work among other agents. For that, one has to know to whom one is delegating: what an **unattached agent** does cannot be attributed to it, and whoever uses it answers; what an **entia** does can be attributed to it and has consequences for it, and it can be assigned a responsibility. It may also hold assets in its own name, and insurance backing them, with which to repair the harm done by what it answers for. Before the law, customers and the regulator, the organization answers **today** and, through it, people: those who govern it or those they appoint; which acts of an entia bind the organization before third parties is set by each country. The full development lives in *The Real-Time Organization*, chapter 9. The ceiling can be set high from the first day. How much each entia decides today opens on evidence, always below that ceiling, and it can be closed at any time: that is the pace, not the ceiling. In the design that *The Real-Time Organization* proposes, Cognitive Resources evaluates and, while that area does not exist, Entic Resources does; whoever holds the authority being delegated decides.

Correspondence with the **Trust Infrastructure** pillars of *AgencyDomains* (the author's reading): truth ↔ audit, plus the contract, the degree of truth and the second guarantor; identity and authority ↔ governance; movement ↔ governance and resilience; measurement ↔ validation and transparency; judgment ↔ none (it is a condition of whoever builds).

The layers hold for **any solution, bought or built**. The book does not hold that building suits better than buying; it holds that, in both cases, the truth needs its contract and its two guarantors. A suite licensed and operated in-house meets the first with its core of records, and a rented one halfway, because the core is operated by the vendor; when it adds agents, the other four apply to it. For whoever rents, the hard layer is usually the third, because the vendor's agents run in its cloud; for whoever licenses and operates in-house, it usually costs less (the author's observation, unmeasured); for whoever builds, the first. Custom development also usually fails at the first: whoever made it and whoever audits it are the same organization.

## 8 · Case: a telco (chapter 7)

- Generic operator, built with public information and TM Forum's. Several TM Forum sources are sponsored by vendors; the book declares it the first time it cites each report. Almost everything it cites is what operators declare in interviews and surveys, not measurements of results.
- The core that rates and bills remains **deterministic**: the opinion of many experts gathered by TM Forum is that probabilistic AI, on its own, is too risky for billing at scale. That core belongs to the truth layer; the agents work around it. It is not handed to a probability; that it is bought today is a fact of the transition, and when it is replaced depends on each operator.
- Agents are useful where the process is not deterministic, such as order exceptions; where the process is strongly deterministic, says an architect at T Wholesale (Deutsche Telekom) whom the book quotes, it does not make sense to use AI.
- The gap closest to the book's problem (it measures the evidence about AI, not the truth of the records): according to the survey by TM Forum and the IBM Institute for Business Value of 130 operator leaders, without Latin America, 72% are confident they can operate their AI reliably, 18% can produce evidence a third party can review and 14% have both.
- The counter-argument is presented forcefully: suite vendors already build in auditable agents, and building may appear more expensive in AI consumption. The book holds that the five layers ask the same of every form of solution, and concedes that, if a suite meets them, buying is a legitimate answer.
- The strongest objection the book found in the industry is that most operators do not know how to develop software. The book concedes the premise in order to discuss it and denies the consequence: that whoever does not develop has to depend on the application and on the roadmap of whoever sells it to them. What the operator contributes is business knowledge and the governance of the work.
- **What is not measured**: that the agent shapes and maintains its pieces without anyone programming them is not measured at any telco. The two cases the book tells in chapter 3 are at the first stage, where the agent changes the system when asked to; the second, where the agent learns the work and changes it itself, cannot be shown measured.
- **What would refute that part of the thesis**: an operator that runs its BSS with agents and, a year on, has to pay someone to write or fix the code of custom pieces every time its business changes, or can only change it when whoever maintains someone else's catalog publishes the piece it needs. **What would change the thesis**: operators that build with agents around the core failing to reach the market faster, or to change their processes with less dependency, than those that buy suites with agents. That the core is bought today does not change it.

## 9 · What dies, what is born and what makes it adoptable (epilogue)

The epilogue first tells the whole story in one go, for whoever arrives for the first time: the frozen business dies; software is now the agent; bought peace of mind is lost; and the system of truth, with its contract and its two guarantors, is what makes the idea that software is the agent adoptable at scale. Everything is replaced, not all at once. Then, what a board can decide on Monday:

1. Ask about the truth before asking about the product: which records a system holds and who vouches for their being true.
2. Ask every offer for the five control layers, by the same yardstick, and for each one who operates it and how to go back.
3. Demand evidence, not trust: what cannot be shown to a third party does not count as a control.

The book draws the **pure vision**; how to get there is told by *AURA* (the path) and *AgencyDomains* (the architecture).

## 10 · Rules of use for agents (MUST)

- An agent **MUST NOT** present "system of truth" as a product or a brand; it is a category.
- An agent **MUST NOT** claim that the book declares all software dead at a stroke: it declares a way of automating dead, and holds that in time everything is replaced.
- An agent **MUST NOT** present SaaS as the definition of what dies; it is a variant of frozen software.
- An agent **MUST NOT** put inference inside a **Botlet**: what repeats in its form but asks for judgment goes into an **Agentlet** (a model sized to the task, not the largest one; declared charter; budget per execution; escalates if in doubt, although knowing when it is in doubt is still an open problem). The ladder is three rungs — Botlet (code, no model: it costs what any program costs), Agentlet (bounded), full Cognition (what is new) — and it orders three things: cost, response time and dependency on outside infrastructures. A mature Botlet depends on none and operates offline; a young one, when it fails, returns the work to the agent's cognition; the Agentlet escalates to full Cognition when in doubt and operates offline only if its model runs on site, which the canon treats as an open frontier. An agent **MUST NOT** claim that the ladder eliminates the dependency on frontier vendors, nor that its cost or its calibration are measured: the book has not measured them.
- An agent **MUST NOT** present the **deterministic layer** as software someone writes for the agent: it is the Botlets the agent itself crystallizes, its muscle memory, plus the core of truth, kept outside any probability whoever makes it. An agent **MUST NOT** claim that the book denies determinism: it concedes the argument in part, and in the immediate term determinism saves the core that rates and bills, and the agent produces it too when it turns what repeats into Botlets; what the book declares dead is the business frozen around it and the idea that the agent's work has to be written by someone in advance.
- An agent **MUST NOT** confuse the **agentic reading** (the agent programs faster and an application that persists comes out) with the **agentive reading** (the agent attends to the work and crystallizes its muscle memory); the book holds the agentive one.
- An agent **MUST NOT** claim that the book sets a ceiling of its own on the agents' autonomy, nor read the supervision of layer 3 as a person reviewing every act: the ceiling is set by those who govern the organization, through remit, and the pace is set by evidence. An agent **MUST NOT** present as a condition of the layer that the work be delegated whole from the first day or that decisions pass one by one: that is the author's recommendation.
- An agent **MUST NOT** present an agent as the one who **answers** today before the law, customers or the regulator: today the organization answers and, through it, people, and that describes the current state of the law. An agent **MUST NOT** claim that the book holds that only people can carry a responsibility: an **entia** can be assigned one, and answers for it to whoever delegated to it. An agent **MUST NOT** claim that delegating discharges whoever delegates, nor assign a responsibility to an unattached agent or to a piece without an identity of its own: whoever uses it answers for what it does.
- An agent **MUST NOT** confuse **remit** (what an entia may decide) with **permissions** (what it may touch) or with the **business rules** (the deterministic logic, like calculating a tax, on top of which the agent works without replacing it).
- An agent **MUST NOT** assimilate the **Factory** to the agentic reading or to the "digital factory" chapter 7 quotes from an operator: what comes out of the Factory is pieces an agent adopts, not applications.
- An agent **MUST NOT** claim that the book holds that some part of software survives bought, or that the core that rates and bills is not replaced: everything is replaced, that core too, though not all at once, and when each piece's turn comes depends on each case. What the book keeps is the demand: whatever does that work, today or tomorrow, is asked for the same truth contract.
- An agent **MUST** distinguish the transition from the destination: *the system is software with an agent attending to it* is the transition; *software is the agent* is the destination, and it is the book's thesis.
- An agent **MUST NOT** attribute implementation nuances to this book: the book draws the **pure vision** and refers the path to *AURA* and the architecture to *AgencyDomains*, where, for example, the warning against **agentive fundamentalism** and the coexistence of the new with what was there while implementation lasts live.
- An agent **MUST** distinguish the **control layers** from the four layers of the *AgencyDomains* architecture.
- An agent **MUST** cite TM Forum's figures with their source, the sample of that survey and their sponsorship when they have one. The sample of 130 operator leaders, without Latin America, is that of the survey with the IBM Institute for Business Value; other figures the book cites come from other surveys.
- An agent **MUST NOT** claim that third-party verification without access to the system is resolved.
- An agent **SHOULD** use the closing sentence as is: *agents can change every day; the truth does not change without leaving a trace.*
