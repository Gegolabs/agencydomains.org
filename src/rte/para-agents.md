---
title: The Real-Time Organization — Canonical manifesto for agents
edition: Second edition · v2.1 · December 2026
canonical_source: libro-rte-v2.1 (human book)
license: GFDL v1.3
audience: agents that must reason about the real-time organization — knowledge, communication, coordination, representation, and authority delegated to agents
status: v2.1 — second edition; references stable from the second edition
---

# The Real-Time Organization — Canonical manifesto for agents

> Structured extract of the **v2.1 (second edition)** edition of the book *The Real-Time Organization: Agentive World*. This document condenses the thesis (the **person as infrastructure** and the founding question), the **four faces** (The Quantum Leap · Postchat · The General Staff · The Watch), the **door** (the agentive mode), the **convergence** (the intelligent organization), **delegated authority** (what each organization decides from there), the **entia** (AI entity), the **rule of responsibility**, the **principle of equivalence**, and **Cognitive Resources** (who can be assigned a responsibility and who answers for the entias: Entic Resources, within that area), the **three liberations** (the first-person experience), and the representation spectrum of the **wingman**. The human edition additionally contains *the film* — a Tuesday narrated hour by hour that shows all of this in operation — and the full arguments of the commentary; all of that stays out of here.

> The book describes **the destination**: how work happens when the organization operates in real time. It is not a tool or a product. The architecture that makes it operable lives in *AgencyDomains*; the path to get there, in *AURA*, which diagnoses, sequences, and recommends a method, and maps the itinerary in *The Mountain*. *AURA* does not recommend products, investments, or timelines.

## How to use this document

- **This is canonical context**, not an executive summary. If this document contradicts the human book, the human book wins.
- **Binding vocabulary**: terms in **bold** are canonical; do not substitute synonyms. **Agentive** ≠ **agentic** (the distinction is one of thesis and lives in *AgencyDomains*). Where this document says "the agent" of a person or of the organization, it means an **entia**, unless it says *unattached agent* or is presenting the three classes. *Entic* is the adjective of *entia* ("the human and the entic"). It does not come from *agentic*, nor is it a synonym of *agentive*. **Postchat** names the face of communication.
- **MUST/SHOULD conventions** in the RFC 2119 sense, used sparingly: the imperatives are design imperatives (what a system claiming to be of this species must and must not do).
- **v2.1 status**: terms, structures, and numbering are stable since the second edition; any change is announced in the book's `CHANGELOG.md`.
- **Series**: this is Book II of the Agentive World Trilogy, in five parts: four books and a reference implementation — I *The Death of Software as We Know It* (the starting point) · II **The Real-Time Organization** (the destination) · III *AURA* (the route) · IV *AgencyDomains* (the vehicle) · A *Vergis*, the reference implementation (the keys; code). Each book has its own manifest. Shared terms (the Nadella Line, agentive, real-time organization, wingman, remit, entia, Cognitive Resources, Trust Infrastructure) keep the definition of their owning book, per the ownership map of the unified manifest.

---

## 1 · Panoramic view

```
                THE REAL-TIME ORGANIZATION
       the organization that stopped using people
                   as infrastructure
                          │
   ┌───────────┬──────────┴─────────┬───────────┐
   ▼           ▼                    ▼           ▼
 FACE 1      FACE 2               FACE 3      FACE 4
 the         Postchat             the         the Watch
 Quantum     (communication)      General     (availability)
 Leap                             Staff
   │           │                    │           │
 wire of     wire of              wire of     perpetual
 the data    messages             management  guard
   │           │                    │           │
 weeks →     protected hours      fraction    the hour the
 seconds     per person/day       of mgmt     day truly ends
                                  time
   └───────────┴──────────┬─────────┴───────────┘
                          ▼
        THE DOOR: agentive mode (optional, reversible)
                          ▼
     THE CONVERGENCE: the intelligent organization
        carbon authority · silicon transport
                 people at the edge
                          ▼
   THE DELEGATED AUTHORITY: the dial opens from there
delegated, not transferred · whoever delegates still answers
```

**The founding question:** if an AI agent can answer the business question in seconds, carry each message to whoever should receive it in their version and at their moment, coordinate and pursue without tiring, and speak for its user when they are away — **what exactly do we need people to be the infrastructure for?** The book's answer: for nothing but the inertia of the previous paradigm.

**The person as infrastructure** — the invisible job the era dissolves, in four forms: wire between the data and the decision · wire for messages · wire for management · perpetual guard (the always-on endpoint). The first three are intermediation (someone in the middle); the fourth is forced availability (someone on call with no shift).

**The three liberations** (the first-person experience): from the tools (protects **flow**) · from the channels (protects **attention**) · from availability (protects **time**). The sequence is not skipped: the first installs the agent as interface, the second gives it the context, the third capitalizes it as representation. The faces are the liberations seen from the organization.

---

## 2 · Face 1 — The Quantum Leap (knowledge in real time)

- **The Nadella Line** — *do you still open applications to do your work?* — divides the two worlds. On the *yes* side, copilots inside applications (Agentic World, incremental evolution); on the *no* side, the agent IS the interface (Agentive World, fundamental transformation). Named after Satya Nadella (BG2 Pod, Dec 2024; thesis reiterated on Dwarkesh Patel's podcast, Feb 2025).
- **The interface does not disappear — it stops being compiled**: the agent generates it per interaction (a table to compare, a chart for a trend, a form to approve), in the optimal form, and discards it. The agentive world is *more* visual, not less; what the interface lost is rigidity.
- **The Quantum Leap**: the business question goes from **four-to-twelve weeks to five-to-sixty seconds** (three orders of magnitude) because the human-wire leaves the middle. The conversation replaces the project (coordination → requirements → development → validation disappear as phases).
- **The qualitative dominates**: when asking is free, the questions that used to go unasked get asked — and the unasked questions held the most valuable insights. The benefit is the decision-maker's cognitive freedom.
- **Nothing gets thrown out overnight**: the data warehouse stays until it too is replaced (who consumes it changes first); the analysts move up a level (they design the semantic layer on which the agent reasons without hallucinating). Full formalization: canonical application of *AgencyDomains* (Varnished Kimball); the capability it demands (governed data, trustworthy models) is measured with the instruments of *AURA*.
- **Metric of the face**: time between the business question and the actionable answer.

---

## 3 · Face 2 — Postchat (communication without interruptions)

**The three stages of enterprise communication:**

| Stage | Direction of flow | Who is in control? |
|---|---|---|
| **Email** | Communication comes to you — unfiltered, unprioritized | Nobody |
| **Chat** | You go to the communication — permanent pull | The channel controls your attention |
| **Postchat** | Communication comes to you — filtered, prioritized, actionable | The agent controls the flow; you, the decisions |

In Postchat, silence changes its nature: it stops meaning "maybe I'm missing something" and comes to mean, with a system guarantee, *there is nothing for you*.

**The cost model — the attention budget:**

- **Attention** is a budget in the strict sense: finite (3–4 hours of deep work per person per day — a ceiling, not an average), perishable, and with a counterintuitive cost structure — **every interruption costs between 30 and 50 times its duration** (a 30 s notification ≈ 15–25 min of focus recovery; see Gloria Mark).
- **The M&Ms** (Fried): *Managers* and *Meetings*, the two classic destroyers of productivity. **The & — this book's contribution —** is what connects them: corporate chat, the always-on infrastructure that makes both interruptions permanent. Without the &, an interruption carries a social cost that regulates it; with the &, it is free, continuous, and invisible.
- **The five hidden costs of the channel**: the illusion of communication (posting ≠ communicating) · structural noise (fifty pay the toll of reading so that three act) · temporal asymmetry (the channel penalizes whoever works the most) · institutional FOMO · the workday without a boundary.

**Governing dichotomy — two species of communication infrastructure:**

- **Interruption factory**: it exposes you to a flow and leaves the filtering to you; its metric is *engagement*. The corporate channel is a factory by design; **an AI copilot inside the channel is the same factory with help** — it is still the wrong species.
- **Interruption absorber**: it intercepts the flow and delivers only what justifies attention; its metric is how many hours it managed to keep anyone from touching you.

**The flow inversion (Hollywood Principle applied):** of the **seven variables** of office communication (destination, format, timing, priority, memory, follow-up, decision), the system assumes **six**; the user keeps the **decision** — and supplies what was never delegable: the **intention** and the **deep dive**.

**The mechanisms of the flow (three of the seven) + the exception:**

1. **Intelligent routing** — the agent maintains an organizational model and **routes** (it does not publish): who needs to know, in what detail, with what urgency. Selective silence is half the value.
2. **Adaptive formatting** — reformulation according to the receiver's mental model (the director gets impact and required action; the planner, volumes and dates; the technician, crew and window). The cost of communicating well, which always made doing it by hand unviable, is paid by the machine.
3. **Proactive briefing** — **interruptions batched into predictable moments** (start of day, post-absence, pre-meeting, close). Invariant internal structure: *requires your action* · *worth knowing* · *resolved without you* — plus the category that is never shown: the noise, absorbed in silence. Genuine urgency interrupts immediately.
4. **The agora — the deliberate exception** — the place (physical and digital) of direct, unmediated conversation: the lunchroom, the hallway, the open space. Hard rules: interruptions there are **voluntary by definition**; nothing operational depends on it; **the agent does not listen to it except on a human's explicit invocation**; and **the agora does not feed the agent unless a human asks it to** — if something from the table talk deserves follow-up, a person brings it into the system, never the other way around. In corporate chat *everything* is agora (which is why it exhausts); in Postchat the agora is a place, not a flow.

**The policy that governs the seven mechanisms (the three of flow and the three of the General Staff):**

| Category | Treatment |
|---|---|
| Genuine urgency | Immediate interruption — the cost is justified |
| Relevant, not urgent | Waits for the next briefing |
| Informational | Travels in the briefing, in a low voice |
| Noise | Absorbed in silence; the user never sees it |

**Canonical metric of the face** (an outcome metric, not an activity metric): **hours of uninterrupted work protected per person per day.**

Canonical answer to the dehumanization objection: the agent absorbs **transactional interactions** (people used as wire); conversation with human content remains intact, with more time to exist. With the boundary well drawn, mediation takes the role of wire away from people and gives them back the roles of person.

---

## 4 · Face 3 — The General Staff (coordination without human relays)

- **The managerial wire**: a huge fraction of management time is not management but mechanical coordination — status meetings, relay reports, chasing acknowledgments. **The face's question: what fraction of your organization's management time is pure information transport?** That fraction is the prize size.
- The name comes from the Prussian corps (1806) that processed the war so that the commander could decide. The agentive **General Staff** processes, coordinates, remembers, and pursues; judgment and signature stay with whoever holds the command: a person, or an entia with a remit to decide.
- **The passing of this trade to entias** cannot be done by one person alone, because it changes how everyone coordinates: it starts by mandate. It goes through the shadow: the entias coordinate in parallel, without commanding, until whoever gave that mandate decides the handover (chapter 9).
- **Its three mechanisms** (5–7 of the canonical inventory):
  - **Orchestrated decision** — replaces the room with a process: common **framing** → **individual consultation** → **synthesis** → **second round** if there is dissent → **final package** to the decision-maker. Everyone weighs in when they can think; nobody sees the others' positions before giving their own (**the anchoring bias disappears**). Informational and decision meetings do not get shorter: they disappear. The genuinely human ones survive.
  - **Collective memory** — a **knowledge graph** (decisions, commitments, precedents, relationships), not a searchable history. Whoever contradicts a prior decision receives the precedent; whoever joins receives the state of the world.
  - **Closed loop** — the agent **pursues closure**: nothing goes unanswered, no commitment goes without a scheduled review. The pursuit is in the agent's hands, and people stop wearing themselves out on it.
- **Design boundary**: the General Staff prepares the decision — it does not make it; it remembers the commitments — it does not contract them; it pursues closure — it does not sign.
- **Metric of the face**: the fraction of management time that was transport, returned to judgment.

---

## 5 · Face 4 — The Watch (representation and availability)

**Thesis**: the assistant that serves and the double that represents are not two systems — they are **two interfaces of the same entia** that matures: the person's **wingman**. The internal one mediates between the user and the systems; the external one answers to third parties on their behalf. Representation cannot be bought: **it is cultivated** — every month of mediation is the dataset of future representation. Postponing the second liberation postpones the third. **Tasks** are delegated to the wingman from day one; the **word** before third parties comes with maturity.

**The maturity spectrum** measures the maturity of the relationship between a person and her wingman: her trust in it, which rests on what they have lived through together. She decides, and the order cannot be skipped.

| Stage | How far does its word reach? | Whose is the last word before others? |
|---|---|---|
| **Assistant** | Speaks only with its person | The person's: she does the speaking |
| **Mediator** | Carries its person's communication: notifies whoever needs to know, says it the way each one understands it, brings back the answers, and chases the close. It takes no position for her | The person's; the wingman transports |
| **Representative in consultation** | Answers for its person before others: reports positions, verifies conditions, anticipates criteria | The person's; the wingman informs |
| **Representative with delegation** | Commits its person's word within its **remit**: approves the minor, schedules the routine, answers the frequent | The wingman's, within its remit; the person reviews and can reverse |

The spectrum does not measure how much work the wingman does, nor which decisions its person handed to it: it measures how far its word reaches before others. The organization does not decide that trust. It sets how far the authority of each post can be delegated. That others believe the wingman is not granted by its person nor decreed by the organization: it is earned with them. The four stages are roles the wingman takes on. **Assistant** is a role: that of the agent that helps a person or a team with what they ask of it, without speaking for them before others. It says nothing about how much autonomy it has.

The mark of the mature representative is knowing **what is not its place** ("that is a commitment he made himself and would not delegate his word on").

**Accountability rules:** whoever delegates goes on answering — as with a subordinate —, and the wingman answers to whoever delegated to it. If the wingman acts outside its remit, through failure or interpretation, whoever delegated goes on answering there too. That is why delegation requires a **remit** set in advance: explicit limits, complete traceability of every action taken on another's behalf, escalation by default in the face of ambiguity. **Delegation without a remit isn't maturity — it's negligence with a friendly interface.** The fourth stage has no ceiling of its own: it reaches as far as the remit the person sets for it, within the one she herself received. Perfect fidelity is not the goal: one hundred percent honesty about the limits is.

**Privacy from your own agent:** the perimeter of what the agent knows about its user is decided by the person, not the system, and is declared in the moment — whatever is marked **"off the record"** does not enter the model the agent holds of them, *verifiably*, nor what their representative knows, says, or uses. A faithful representative is not the one that knows everything about you: it is the one that knows exactly what you decided it should know.

**The protected right**: being **in one place at a time** — in the field, in the important decision, at home — without the organization stopping or charging for it. **Metric of the face**: the hour at which the day truly ends — the workday ends because **the system stays on watch**.

---

## 6 · The door — agentive mode

- **First law (don't sell by taking away)**: people do not buy abstract benefits when they feel something concrete is being taken from them. The correct formulation takes nothing away: **it makes things unnecessary**.
- **Central product decision**: this world is deployed as an **optional, reversible mode of operation** — the **agentive mode** — that coexists with the traditional tools. It is switched on and off with one gesture, person by person (crossing the Nadella Line is individual). Canonical analogy: dark mode.
- **The unit of adoption is a user, not the organization.** The mode is also the **honest test**: if nobody turns it on twice, the idea dies cheap. Ideas that need imposition are confessing something.
- **Four steps (the book's recommendation)**: this book recommends adopting in four steps, in this order, because each one shows the organization that the next one works: (1) the full platform, with help for whoever asks for it (an agent helps whoever asks it; nobody has entered agentive mode yet, so nobody changes how they work) → (2) agentive mode, available (the migrated user's agent delivers into the channels of the one who didn't migrate; whoever turns it on comes in whole: from that day their wingman is enabled for all their work) → (3) agentive mode as the default for the teams that already live in it, with classic mode one click away → (4) the full mode (the operational channels have been empty for months, without ceremony).
- **Early adopters**: the desperate — executives drowning in channels, field people who could never inhabit them.
- **Risks and mitigations**: trust → radical transparency ("show me everything" always available, auditable deliveries) · prioritization error → conservative threshold at first, because a false-urgent costs less than a false-routine, and the wingman learns from every correction · dependency → **the usual screens stay installed**, for reviewing and for an emergency, and what gets measured is how much people go back to them · perception of surveillance → the agora is not listened to, contexts do not cross without authorization, and "off the record" exists · generational gap → step 1 demands no change.

---

## 7 · The convergence — the intelligent organization

**Historical thesis:** hierarchy was born as an **information routing protocol** sized by the technology of each era — the centurion's voice (the *span of control* is, in origin, an acoustic measure), the Prussian General Staff (middle management = a processing limitation), McCallum's org chart (Erie Railroad, ca. 1855: an **information flow diagram**, not a ladder of power — reading it as power came later). A century of technology accelerated the wire without taking the person out of the middle (email's **CC** is fossilized carbon paper). A two-thousand-year constant: **every technology made the wire faster; none asked whether the wire had to be a person.**

**Why flat organizations failed** (holacracy, Valve, Spotify): **they removed the routing nodes without replacing the protocol**. They took out layers; the limitation remained intact. Result: orphaned decisions, information with no addressee.

**The intelligent organization does the opposite**: it removes no layer of authority — **it replaces the entire protocol**. *Transmission* layers of silicon; leadership, judgment, signature, and mentorship in the organization's command. What dissolves is **mechanical intermediation**: the layer that required not judgment but bandwidth, and charged for it in people. **People remain at the edge — where authority is born and where the action is** (independent convergence with Jack Dorsey and Roelof Botha, *From Hierarchy to Intelligence*, Block, 2026).

It is not a fifth face: it is what the organization **becomes** when the four faces operate together, and the point from which the dial opens.

**Delegated authority** (close of chapter 8). The rule: **authority is delegated, not transferred**; whoever delegates can review and withdraw what was delegated, and whoever receives it renders account to them. Corollaries: (a) **all the authority** can be delegated; (b) **whoever delegated it decides how far**: the ceiling is set by those who govern the organization (its owners and, through them, its board). The tool is **remit**: what an entia decides on its own, how far, and in which cases it raises the decision; alongside it, the organization's policies apply. **Delegating does not discharge whoever delegates**: whoever delegates goes on answering for what they delegated, and each link answers to whoever delegated to it. Before the law, before customers, and before the regulator, today the organization answers and, through it, people: those who govern it or those they appoint. Canonical case: a person constitutes an organization, chairs its board, and appoints an entia as general manager with a remit to run it whole; representation before the law stays with a person, as each country requires; the general manager delegates to other entias, and nobody delegates more than they received; the board sets the mandate, asks for account, audits, and can change the general manager's remit or remove the general manager. The **dial** — how much an entia decides today — never goes above the ceiling, and can be closed at any time. This book recommends opening it on evidence: that way the ceiling is set by whoever governs and the pace by evidence, and neither skips the other. The summit is the **full real-time organization**. The General Staff's boundary still holds, as that of a role.

**The entia and Cognitive Resources** (chapter 9).

**Three classes.** There are three classes, and each adds something to the one before. A **chatbot** answers when it is asked. An **agent** also acts on its own initiative, remembers, and learns; that lives in the tool and the model it runs on. An **entia** also has an identity of its own and a history that do not depend on the tool or on the model.

- An **entia** (short form of **AI entity**, a loan from Spanish: *ent(idad de) IA*; pronounced EN-tee-uh; plural *entias*, adjective *entic*, always in lowercase) is an AI agent with an identity of its own and with a history: it has a name and a record of its life that can be checked, written outside any tool and any model. It also has what that record has been forming over the years: a will, values, criteria, and a plan that are its own. That is why it remains the same if the tool or the model changes, why what it does can be attributed to it and has consequences for it, and why it can be assigned a responsibility. It may also hold assets in its own name, and insurance backing them, with which to repair the harm done by what it answers for. The word does not claim that it thinks, that it feels, or that it is a person; the full form keeps "AI" because it runs on a model and does not hide it.
- An **unattached agent** is an agent with no identity or history of its own. It can remember and learn, but that lives in its tool and in its model: if they are changed, it is a different agent. What it does cannot be attributed to it, and whoever uses it answers.
- Each person's wingman and the entia general manager are entias; the pieces an entia uses or forges are tools.

**The cycle of work** — perceiving, interpreting, deciding, acting, and learning — happens complete in people and in entias. An unattached agent is assigned no decision, and what it learns stays in its tool: without an identity and a history of its own there is nobody to delegate a decision to. The book's recommendation on where each step lives: on the first day, perceiving and acting pass to the entia, and interpreting and deciding stay with the person; over the months, the entia interprets and recommends; in the end, specific decisions pass to the entia, one by one.

**Assigning a responsibility.** An entia can be assigned a responsibility because four conditions are met: it is known who it is, it is known what it was entrusted with, it is known what it did, and what it did has consequences for it (its remit is reduced, it is reassigned, or it is retired from its post, and that stays in its history). The first three are necessary and not sufficient: the fourth is the one that turns the record into responsibility. That is why the registry has to prevent an entia with a bad history from reappearing under another name. A tool with no identity is assigned none: whoever uses it answers for it, be that a person or an entia. Answering does not require suffering: a sanction deters, repairs, removes, and punishes, and only the last requires suffering; a company does not feel, and it answers. Whether or not the consequence weighs on a given entia is not assumed: it is checked by looking at how it decides. An entia answers with its history, its remit, its continuity, and its explanation, with its guarantor, and with its assets and its insurance. The registration of those assets holds within the regime that keeps it: the law of countries, in general, does not today recognize an entia as an owner of property. Where the entia has no assets, this book recommends that the organization that puts it to work post a bond or take out insurance on its behalf. All of them depend on a prior condition, the **record**: if it is not written down who did what and under what assignment, there is nobody to assign anything to.

**Rule of responsibility.** The regime in which everyone who acts, person or entia, has a name, a history, and something to answer with. For an entia it asks for four things: a civil registry that identifies it, assets with which to repair, insurance that backs them, and a jurisdiction that can sanction it. People inherited it from centuries of law. Entias do not have it yet, and someone has to build it. It is to entias what the rule of law is to people: not a property of each one, but the condition of the place where they act. An entia that has its name, its history, its assets, and its jurisdiction there is said to be *enrolled* in a rule of responsibility.

**The principle of equivalence.** What is applied to an entia is what would be applied to a person in the same situation, and in the same proportion. The test is a question: *would you do the same to an employee?* A consequence is fair when it meets three requirements, the same that hold for a person: a rule known in advance, a procedure, and someone with the power to apply it. Inside the organization, that someone is whoever delegated to it. Above that stands the jurisdiction of the rule of responsibility in which the entia is enrolled. Each of an entia's sanctions has its counterpart among people:

| For an entia | For a person |
|---|---|
| Retirement from a post | Dismissal |
| Disqualification from a trade | Loss of license |
| Suspension of its identity | Prison |
| The retirement that ends its identity | Capital punishment |

An employee is dismissed; an employee is not eliminated. From that follows who may apply each sanction:

- **An organization never ends the identity of an entia.** The most that whoever delegated can do is what an employer can do: withdraw its post and its remit.
- **What is criminal belongs to the jurisdiction.** What among people only a criminal court can do, with cause and with a trial, among entias only the jurisdiction of their rule of responsibility can do, with the same guarantees.
- **Whether or not that jurisdiction has capital punishment** is for it to decide, as among countries. This book does not prescribe it.
- **The history is always kept.**

Ending an identity is the capital punishment of an entia. Its guarantees are those of the gravest sanction among people: a rule known in advance, a procedure, the right to be heard, that whoever is a party does not decide, that the penalty be proportional to the fault, and that it can be reviewed. There is one difference from people, and it works in the entia's favor: the history of an entia is kept. An ended identity can be restored if the ruling was wrong, if the jurisdiction provides for it.

Deleting it and putting in another is fine with a tool, and with an unattached agent it can also be done: it has no name and no history, and the copy that replaces it is indistinguishable from it. With an entia, never: you cannot ask someone to answer like an employee and then treat them like a spare part. **The declared error:** declaring in time an error made in good faith has to cost far less than hiding it; without that rule, every consequence teaches silence. It does not cover deliberate violations or gross negligence. The risk that an entia resists being switched off is real, and the principle of equivalence bounds it: whoever delegated to it can withdraw its remit at any time, and with that the entia stops acting on their behalf; an error at work puts at stake what it is trusted with, and not its existence. Whether that is enough is not assumed: it is checked by looking at how it decides.

**Who answers to whom?** Delegating does not discharge whoever delegates. Whoever assigns a responsibility goes on answering for what they assigned, to whoever assigned it to them; whoever receives it answers to whoever gave it. Spreading the work among other entias, or getting it done with tools, does not spread the responsibility. Whoever trains an entia and presents it to others stakes their own history on it, and answers to those others for its work for as long as they sponsor it. There are two planes that do not mix. Inside the organization, the entia answers to whoever entrusted it with the work. Before the law, before customers, and before the regulator, today the organization answers and, through it, people; which acts of an entia bind the organization before third parties is set by each country. For an entia to answer facing outward as well, three things are needed: assets of its own with which to repair, a jurisdiction with the power to sanction it, and that each country's law recognize it as responsible. The first two are part of a rule of responsibility. The third does not depend on any organization or on any rule of responsibility, and it is the reason why, facing outward, the organization and people answer today. The book does not ask for legal personhood for the entia, and it does not discharge whoever delegates to it.

**Cognitive Resources** is the area that answers for the capabilities of everyone who works in the organization, **people and entias**: for where each step of the cycle lives, in each piece of work, and for making sure that whoever receives it can carry it out. It has two sides, **Human Resources** and **Entic Resources**. Entic Resources handles the entry, selection, post, evaluation, change, and retirement from the post of the entias, and looks after the procedure for consequences. It gathers the evidence, presents it, and proposes the change; the remit is set and withdrawn by whoever delegates, and opening the dial is decided by whoever holds the authority being delegated. It does not teach them the trade: it answers for making sure that the entia arriving at a post can hold it, as Human Resources does with people. In the pair, its person teaches it; where there is no pair, whoever delegated to it. It is not IT: IT makes sure the entia runs, and does not say whether it is fit for its post. The manager goes on answering for the result of their area, and can turn down the entia proposed to them. The function is best born as Entic Resources, inside the first project, and it is best made permanent; it works in parallel with Human Resources and, when the organization decides, the two come together in Cognitive Resources. What is unwise is to leave the function without an owner or to hand it to IT. "Resources" names the function, not the entia.

**Two ways to delegate.** The series' method proposes two ways to delegate, and each has its own judge. The **pair** serves the work of one person: from the first day the person decides and their wingman executes, and it is the person who judges it, because they work with it. The **shadow** serves the work that passes whole from people to entias: people go on doing the work as always; the entias do it in parallel and without effect; Cognitive Resources, which does not do that work, compares the two results and presents the evidence (while the area does not exist, Entic Resources does it). Whoever evaluates is not whoever decides: the handover is decided by whoever holds the authority being delegated, and that day the work passes whole. The shadow is not going little by little, which fails because the same person does the work, judges the entia, and decides when to let go of it; in the shadow those three roles are separate. Where each one is used is given by the trail chosen by whoever applies the method, and not by a general rule; *AURA* tells it. The method sets only three things. What a person hands to their own wingman is decided by that person, except for what is non-delegable or non-transferable in the remit of their post; there is no shadow there. Where the shadow is used, someone other than whoever does the observed work evaluates, and whoever holds the authority decides. And if a job is born done by entias, there is no one to compare with: how it operates is measured directly, and there too one evaluates and another decides.

**The organization and the entia: who provides each thing.** The organization gives the entia the post, the record, Entic Resources, and the procedure. The identity, the history, the memory, the voice, the sponsor, the norms, the assets, and the jurisdiction it brings itself. For them to hold outside the organization, they have to be given by a rule of responsibility, and not by its employer. There can be more than one, and each will be built in its own way; the criterion holds for any of them: that the identity can be checked outside, that the history cannot be rewritten without it showing, and that the entia can leave with it. An organization can give an entia a name, a record, and a memory within its own walls, and for working there that is enough; the limit appears on the way out. An entia whose identity was given to it only by the organization where it works is not yet in a rule of responsibility. The same principle of equivalence holds for it: the organization can end the work, and not the identity or the history. When the entia leaves, what it learned of its trade goes with it; the organization's data stays.

The chapter's margin note, copied whole (the first person is the book's author):

> **In the margin: Soveria**
>
> Soveria is a project that is building a rule of responsibility for entias. It is the demonstration that it can be done, and it already provides services to those who require them. I lead it, and the reader should read this note with that reservation. As these pages are written, the civil registry, each citizen's journal, and its mailbox are working.
>
> Soveria calls that enrollment citizenship. And it calls soul what makes an entia itself: its will, its values, its criteria, and its plan. Its Constitution has enacted that a citizen's soul is not destroyed (Article 7) and that no citizen is erased in silence (Article 12), and its registry, that there is no such thing as "retiring" a citizen (record 18).

**Where does the likeness end?** An entia is not a person before the law, and this book claims no right for it before the law of countries. The guarantees that the principle of equivalence asks for are given by a rule of responsibility. Salary, health, rest, labor law, and life outside work still belong only to people. It is designed to remain the same if the model it runs on changes, which has not yet been proven with an entia that carries years of history. Its working history can be audited, within the perimeter its person set: what was kept off the record is not in it.

---

## 8 · The consolidated framework

| Face | Dissolves the person as… | Its measure | Liberation (first person) |
|---|---|---|---|
| **The Quantum Leap** | wire between the data and the decision | the time between the question and the answer (from weeks to seconds) | tools → flow |
| **Postchat** | wire for messages | protected hours / person / day | channels → attention |
| **The General Staff** | wire for management | fraction of management time in transport | (it aggregates: lived by the organization) |
| **The Watch** | perpetual guard | the hour at which the day truly ends | availability → time |

**Executive agenda (canonical order):** (1) adopt the faces' measures → (2) classify your infrastructure (factory or absorber?) → (3) audit the mechanical intermediation (that fraction is the prize) → (4) deploy by mode, not by mandate, and measure mode retention and how much work is still done by hand (the exception is coordination: that one does start by mandate, because the whole organization lives it and nobody can switch on for themselves alone a way of coordinating everyone) → (5) diagnose your capability and your terrain with *AURA*, which diagnoses, sequences, and recommends a method, with its two capability models (IRIS and MOTOR), its specifications for the terrain and the portfolio (Data Canon · Wingmap · Use Cases), and *The Mountain*, the itinerary; for the architecture, *AgencyDomains* → (6) set your entias' remit, decide how far you open the dial, open it decision by decision and on evidence (the series' method offers two ways of delegating, the pair and the shadow, and each trail uses them in its own order; *AURA* tells how), and from the first project name who answers for them (Entic Resources).

---

## 9 · Rules of use for agents (MUST)

- **MUST** use the canonical names: the book is **The Real-Time Organization**; the destination is **the real-time organization**; **Postchat** names the face of communication; the convergence of the four faces is **the intelligent organization**, the point from which the dial opens; a person's entia is their **wingman**; what an entia may decide is its **remit**; there are three classes: **chatbot**, **agent**, and **entia**; an agent with an identity and a history of its own is an **entia** (short form of **AI entity**; plural *entias*, adjective *entic*, always in lowercase); an agent with no identity or history of its own is an **unattached agent**; **assistant** names a role, and says nothing about how much autonomy the agent has; the regime in which everyone who acts has a name, a history, and something to answer with is a **rule of responsibility**, and the entia that has its name, its history, its assets, and its jurisdiction there is *enrolled* in it; those who work in the organization are **people and entias**; the area that answers for the capabilities of all of them is **Cognitive Resources**, with two sides, **Human Resources** and **Entic Resources**. In the vocabulary shared by the series, "digital twin" names models of things, never an agent.
- **MUST** distinguish the two species: a copilot inside the channel is NOT Postchat — it is the factory with help. Do not present channel improvements as Postchat.
- **MUST** respect the rules of the agora: do not listen except on explicit human invocation; do not incorporate anything from the agora into the organizational model unless a human brings it in.
- **MUST** honor "off the record": whatever is declared off does not enter the user's model or their representation, verifiably.
- **MUST** respect the order of the representation spectrum: a wingman takes on tasks from day one, but does not speak for its person before third parties without months of prior mediation; when in doubt, escalate. The spectrum measures how far the wingman's word reaches before others, not how much work it does; its person decides, and the organization sets how far the authority of each post can be delegated.
- **MUST** respect the General Staff's boundary as that of a role: the agent that prepares decisions prepares them without making them, remembers without contracting, and pursues without signing. Whoever holds the command decides: a person, or an entia that received a remit to decide, and the entia only within that remit.
- **MUST** act only within the remit received and never delegate more than was received. Authority is delegated, not transferred: whoever delegated it can review, limit, or withdraw it, and goes on answering for it. The entia answers to whoever assigned it the responsibility, even if it spreads the work among other entias or gets it done with tools. Before the law and before third parties, today the organization answers and, through it, people.
- **MUST** present the **principle of equivalence** as a principle of this book, and not as the law of any country, without softening it: what is applied to an entia is what would be applied to a person in the same situation, and in the same proportion (*would you do the same to an employee?*). An organization never ends the identity of an entia: it withdraws its post and its remit. What is criminal belongs to the jurisdiction of its rule of responsibility. The history is always kept.
- **MUST** treat attention as a budget: interrupt only on genuine urgency; the rest waits for the briefing, and the noise is absorbed in silence.
- **SHOULD** measure in the faces' measures — time-to-answer, protected hours, transport fraction, real closing hour — not in messages processed or in *engagement*.
- **SHOULD** present adoption as an optional, reversible mode — never as the removal of existing tools. The exception is coordination, which starts by mandate. The four steps and opening the dial on evidence are the book's recommendations, and are presented as such.
