## Remit

Every organization with more than a handful of people has, written down or not, a matrix of remits. The treasurer approves payments up to a certain amount; above it, the finance manager signs; above him, the general manager; and whatever exceeds the general manager goes to the board. Nobody signs beyond their limit. Whoever delegated a remit can narrow it or withdraw it whenever they want. Each one answers to whoever gave them theirs, and before a judge, a bank, or a customer the organization is represented by people with names, who answer for what was done in its name. No serious auditor starts anywhere else: before looking at a transaction, they ask who had the remit to authorize it.

Organizations long ago solved how to govern someone else's judgment. They did not do it by foreseeing every decision, but by setting a margin within which whoever decides is trusted, and a path for whatever falls outside that margin. The agents this book describes judge: they interpret, decide, act. The natural thing is to govern them with the same mechanism.

The pieces of governance this chapter has already presented answer precise questions. Policies say which rules apply; CRUDLEX, which operations the agent can execute on which resources; approval, what is held before it executes; validation, whether what the agent is about to do is correct. None of them answers whose authority the agent decides with, how far it was given, to whom the agent answers, and who answers for it before third parties. When an agent delegates to another agent — the orchestrator that distributes work among specialists, the agent that manages an entire operation with the agents it needs —, those questions stop being context and become architecture.

This section formalizes **Remit** as the **ninth canonical primitive**: what an **entia** —an AI entity— may decide by delegation.

> *Authority is delegated, not transferred.*

### Definition

An entia's **remit** is what it may decide by delegation: what it decides on its own, how far, in which cases it raises the decision, and to whom. It is set as for a post. It does not foresee every case: it gives the margin within which the judgment of whoever decides is trusted.

A remit has a precondition. Only an inhabitant agent with an identity of its own, persistent state, and a history receives one, and only such an agent carries a responsibility: they are what sets it apart from any other and makes it the same tomorrow as today. The history opens at provisioning: its first entry is the act that created the agent and delegated its remit to it. The series calls that agent an **AI entity** or, in its short form, an **entia**. It has a name and a record of its life that can be checked, written outside any tool and any model: that is why it remains the same if they change. An entia can be assigned a responsibility because it is known who it is, what it was entrusted with, and what it did, and because what it did has consequences for it: its remit is reduced, it is reassigned, or it is retired from its post, and that stays in its history. It may also hold assets in its own name, and insurance backing them, with which to repair the harm done by what it answers for. An agent on its own, with no identity or history of its own, is assigned none: it can remember and learn, but that lives in its tool and in its model, and whoever uses it answers for what it does. Nor is a catalog piece, whether Botlet or Agentlet: the entia that spawned or adopted it answers for it. Chapter 9 of *The Real-Time Organization* develops what an entia is and how its responsibility is organized.

Five properties define a conformant remit.

The first is that **it has an origin**. Every remit names whoever delegated it — a person or an entia —, and no agent operates with an anonymous remit or one implicit in its code.

The second is that **it forms a chain**. Whoever delegated to an agent may in turn have received what they delegate, and the chain rises link by link up to whoever governs the organization. An agent without a chain up to that origin has no remit: it has access.

The third is that **it is monotonic**: nobody delegates more than they received. What a link may decide is, at most, what the previous link may decide.

The fourth is that **it is revocable**. Since authority is delegated and not transferred, whoever delegated it keeps it: they can review what was done with it, limit it, or withdraw it, whenever they want.

The fifth is that **it names whoever answers before third parties**. Within the chain, each agent answers to whoever delegated to it for what it received. Before the law, before customers, and before the regulator, today the organization answers and, through it, people: those who govern it or those they appoint. The chain names them.

### Where does it come from? — whoever governs the organization

Every chain of remits starts in the same place: with **whoever governs the organization**, that is, its owners and, through them, its board. In the AgencyDomain model that origin has a seat: the **root policies** of the Identity component, the ones no agent can contravene (§1). Whoever governs sets in them the ceiling of every remit in the space, and names the people who answer before third parties.

An agent's autonomy has no ceiling of its own. It has the one set for it by whoever governs the organization. Nothing in the nature of an agent limits what it can decide or operate, and that is why the spec admits delegating **all the authority**: an organization can have its agents decide only the routine, or have one of them manage it entirely. The architecture is the same in both cases; what changes is the remit. Delegating does not discharge whoever delegates: they still answer for what they delegated.

Ceiling and pace are different things. The ceiling is set by whoever governs. The pace at which it opens is set by the evidence: whoever evaluates the entias gathers and presents it —the function the series proposes for that is Cognitive Resources (*The Real-Time Organization*, chapter 9)—, and whoever holds the authority being delegated decides to open, because nobody delegates what is not theirs. Neither skips the other. An organization born today can give itself the highest ceiling from the first day; coming to exercise it takes as long as the evidence takes.

### The delegation chain

<!-- FIG:g53-cadena-atribuciones -->
![Remit · the delegation chain](figuras/g53-cadena-atribuciones.png)

The shortest chain has one link: a person who delegates to her **wingman**, the entia that works with her, the work she would do herself. It is the **pair**. The wingman's remit never exceeds that of its person.

The longest runs through an entire organization. Whoever governs an organization appoints an entia as general manager and sets its remit: to operate the whole organization. That entia in turn delegates to others — one handles finance, another operations, another the relationship with customers —, each with a remit that does not exceed that of whoever gave it, and each can delegate part of its remit to more specialized entias. The board does what every board does: it sets the mandate, asks for account, audits, and can change the general manager's remit or withdraw it.

Each link of the chain is an act of delegation with six data: who delegates, to whom, what scope it grants, for how long, to whom whatever exceeds that scope is raised, and which person answers before third parties. The six are declared — with the same declarative format as the policies of Chapter 8 — and each act of delegation, each change, and each withdrawal are recorded in the append-only log and in the AI registry of the space. From that record comes, for any action, the complete chain: which agent acted, under which remit, received from whom, up to whoever governs the organization, at the origin.

Delegating is, in turn, part of a remit. An agent only delegates if its remit includes delegating, and only within it. The same holds for requesting new agents: an agent whose remit allows it can ask the AgencyDomain to provision the ones it needs, and the new agent is born with the remit delegated to it by whoever requested it (§1, lifecycle).

Above an agent, then, there is not necessarily a person: there is **whoever delegated to it**. At the origin of every chain is whoever governs the organization: today, people.

### Nobody delegates more than they received

The rule already holds in this book for two of its pieces, and Chapter 8 states it for each one. For permissions: in CRUDLEX, "the agent cannot exceed the permissions of whoever invokes it", and the effective permission is the intersection of the user, agent, and context dimensions. For policies: the agent's policy "**inherits** the restrictions of those above it and can only **add** restrictions, not remove them" — hierarchical composition with descending monotonicity.

Remit extends the same rule to the whole chain. The effective remit of a link is the intersection of its own with that of each previous link, up to the root policies. An agent that received the remit to approve payments up to one hundred thousand can delegate to another the remit to approve up to fifty thousand; not up to two hundred thousand, even if its declaration attempts it.

The intersection is evaluated when the agent is about to act, not when the remit was delegated to it: it is the same property of **policy before execution** that Layer 4 demands. A practical consequence follows: when a higher link loses part of its remit, every link that depends on it loses it at the next action, without anyone touching their configuration.

### Withdrawal

Whoever delegated can limit or withdraw what they delegated at any time. Withdrawal is executed like any policy change: without redeploy, effective at the next evaluation, and it stays in the append-only log with the identity of whoever did it. Through the intersection, it reaches the whole branch that depended on what was withdrawn.

What was already done is not undone by withdrawing the remit under which it was done: it stays recorded, with the remit that covered it at that moment, and it is corrected — if it has to be corrected — the way any operation is corrected, with its reversal or its compensation.

Withdrawing a remit is not withdrawing the agent. An agent without a remit still exists, with its identity, its state, and its history, and it can receive another. The withdrawal of the agent is its decommissioning (§1), which closes its lifecycle.

### Who answers to whom?

Delegating does not discharge whoever delegates. Whoever delegated still answers for what they delegated, and whoever received answers to whoever delegated to it for what it received, even if it distributes the work among other agents or resolves it with its Lets.

**Within the chain**, each link answers to whoever delegated to it. The finance agent answers to the general manager that delegated to it; the general manager, to the board. Answering requires rendering account: that whoever delegated can see what was done with what they delegated. The record is queried by branch — everything done under a remit that comes from a link —, and the governance dashboards of the Transparency pillar show each delegator what its delegates are doing. What shows there has consequences for the entia: whoever delegated to it widens, narrows, or withdraws its remit, and that stays in its history. Whoever evaluates the entias gathers the evidence (in the series, Cognitive Resources); whoever delegated widens, narrows, or withdraws.

**Before third parties** — the law, customers, the regulator — today the organization answers and, through it, people: those who govern it or those they appoint. That is the current state of the law. That is why every chain names the person who answers before third parties, and the identity tagging of each action allows reaching that person. The spec does not set who legally represents an organization: each country requires that, and representation stays with the people the law designates.

When a case exceeds an agent's remit, the agent **raises** it to whoever delegated to it. If whoever delegated to it is an agent, it decides within its own remit or raises in turn. The raising ends, at most, with whoever governs the organization. When whoever must authorize is a person, the raising takes the form of the human approval protocol of Chapter 8; when the remit designates as approver the agent that delegated, the protocol is the same, under the identity of that agent.

### Remit and the pieces that already govern the agent

Remit is not a sixth category of policies, nor one more level of CRUDLEX. It is the act of delegation from which those pieces take their origin. It is expressed with what the canon already has — the agent's specific policy, its CRUDLEX level, its approval triggers — and it adds what those pieces do not carry: where it comes from, through which chain, until when, to whom whatever exceeds it is raised, to whom the agent answers, and who answers before third parties.

| Piece | What question does it answer? | Whose is it? |
|---|---|---|
| **Policies** | Which rules apply to everyone who operates in the organization? | The organization's. They apply to agents and people alike |
| **CRUDLEX** | Which operations can the agent execute, on which resources? | The permission system's, per user, agent, and context |
| **Approval** | Which operation is held until someone authorizes it? | The protocol's; the approver is set by the remit |
| **Validation** | Is what the agent is about to do or say correct? | Pillar 3 of the Trust Infrastructure |
| **Charter** | Which fixed task does a catalog piece execute? | The Agentlet's; set by the agent that spawns it |
| **Remit** | Is it the agent's to decide, by delegation from whom, to whom does it answer, and who answers before third parties? | The agent's, by delegation from whoever gave it |

Two distinctions deserve one line each. **A permission enables; a remit empowers.** An agent can have Execute permission over a bank transfer and a remit to decide it on its own up to a certain amount; above that, the transfer is still executable, but it is no longer the agent's to decide. **Validating is not authorizing.** A decision can be within the agent's remit and be incorrect — validation holds it —, or be correct and exceed its remit — the raising holds it —. Both gates are passed before acting.

With the other primitives the relationship is direct. **The Agent has an agenda and a remit; the Agentlet has a charter.** The agent that spawns an Agentlet sets for it a charter that fits within its own remit, and the Agentlet neither receives a remit nor delegates one: it executes within its agent's. **The Botler has no remit, because it has no agency**: it hosts and executes the agent's Lets, and what those Lets do they do under the remit of the agent that spawned them. Among the generic context the Botler hands each Let — identity, Capability catalog, AgencyDomain policies — that remit travels too. **Conversing and working on its own initiative** are two ways in which one and the same inhabitant agent operates, and its remit is the same in both: it rests on its identity, its persistent state, and its history, which do not depend on the session. In the first the person conversing is in the loop, in the second they are not, and that is why what the agent decides when it works on its own initiative is declared with more care.

### Remit and the Trust Infrastructure

Remit runs through the five pillars.

In **Governance** it is the answer to the pillar's question — who decides what the agent may do, under which conditions? —: whoever governs the organization and, by delegation, each link of the chain. The AI registry inventories it.

In **Audit**, the append-only log records each act of delegation, each change, and each withdrawal, and each action carries the chain its remit comes from and the person who answers before third parties. The lineage of a decision thus includes, besides the reasoning, the authority with which it was made.

In **Validation**, nothing changes: validation checks what the agent is about to do, within or outside its remit. The two gates add up.

In **Resilience**, the agent is still the fallback of its Lets, and above the agent is whoever delegated to it. Whatever cognition does not resolve, or whatever exceeds the remit, is raised along the chain, and the process does not stop: it waits for the decision that belongs to another link.

In **Transparency**, the governance dashboards show the chain: who delegated what to whom, what was done with it, where a case was raised. It is what lets each link render account, and whoever delegated widen or narrow what they delegated, with the evidence presented to them by whoever evaluates the entias.

### Conformance

An implementation conformant to this specification must satisfy, for remit:

| Requirement | Level |
|---|---|
| Every inhabitant agent operates with a declared remit, not one implicit in code | **MUST** |
| Only an inhabitant agent with an identity of its own, persistent state, and a history recorded from its provisioning (an AI entity, an entia) receives a remit; Botlets, Agentlets, and the Botler receive none | **MUST** |
| Every remit names whoever delegated it, person or entia | **MUST** |
| Traceable chain from every remit up to whoever governs the organization, whose ceiling lives in the root policies | **MUST** |
| Monotonicity of the chain: the effective remit is the intersection with that of each previous link | **MUST** |
| Evaluation of the remit before executing, together with policies and CRUDLEX | **MUST** |
| Delegating requires a remit that includes delegating | **MUST** |
| Withdrawal and limitation without redeploy, effective at the next evaluation and reaching the whole branch | **MUST** |
| Raising to whoever delegated of every case that exceeds the remit | **MUST** |
| Every act of delegation, change, and withdrawal in the append-only log; the chain in every action trace | **MUST** |
| A person who answers before third parties, named in every chain and reachable from identity tagging | **MUST** |
| AI registry with who delegated to each agent and which person answers before third parties | **MUST** |
| Explicit distinction between remit, policies, permissions, and charter in API and documentation | **MUST** |
| Query of the record by branch, for each link's rendering of account | **SHOULD** |
| Governance dashboards that show the delegation chain | **SHOULD** |
| Provisioning of agents requested by an agent within its remit | **MAY** |

### Evolution frontier

Three areas of remit are in active evolution.

The **chain across AgencyDomains** is the first. A chain can cross from one AgencyDomain to another — between two spaces of the same organization, or between organizations —, and then it travels over federation, which is open work (§1). The spec already sets that, in the face of contradictory policies, priority belongs to the receiving AgencyDomain; how a remit delegated in the sender is recognized in the receiver, and how a link answers across the boundary, are questions without a general answer in this version.

**Opening on evidence** is the second. The pace at which a remit opens is set by the evidence of how each entia decides; which measures make up that evidence remains open. Agent trust scoring (§4, evolution frontier) may come to be part of that evidence; it neither replaces it nor decides. The path the series recommends is the **shadow** (*AURA*, "The Mountain"): that people go on deciding as always and the entia prepare in parallel what it would have decided, without effect; that someone other than whoever does that work compare and present the evidence (in the series, Cognitive Resources); that whoever holds the authority being delegated decide the handover; and that on the day it is decided, the work pass whole. Where the shadow is used is given by the trail chosen by whoever applies the method. What a person passes to her own wingman she decides herself, and there is no shadow there, except for the non-delegable powers of her post: if the organization wants an entia to exercise them, they go through the shadow and whoever gave the authority decides.

**Representation before the law** is the third, and it does not belong to the architecture. Which person can represent an organization, and which acts of an agent bind the organization before third parties, is set by each jurisdiction. The spec requires that the chain name whoever answers; it does not decide who can be that person.

---

With Remit, the roster of formal constructions of this chapter closes — **nine canonical primitives**: AgencyDomain, Botlet, proto-Botlet, Agentlet, Capability, Trust Infrastructure, the distinction between chatbot, agent, and entia, the Facet, and Remit. Whoever has followed Chapters 4 and 5 holds the complete constructive vocabulary with which the agentive category can be reasoned about and built — from the computational space that contains it all to the three-rung ladder by which work finds its natural cost, and the chain through which authority reaches, delegated, each entia.

Chapter 6 shifts the gaze from the individual system to the market. It allows whoever builds or invests to answer with discipline the question of where each actor — one's own or someone else's — competes, and why the same link in the chain can be a hotly contested zone or still-open territory.
