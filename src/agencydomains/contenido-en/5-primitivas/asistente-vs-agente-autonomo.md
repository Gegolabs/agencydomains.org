## Chatbot, agent, and entia

<!-- FIG:g32-asistente-vs-agente -->
![Chatbot and agent · distinct classes](figuras/g32-asistente-vs-agente.png)

The industry talks about "AI agents" as if they were a single thing. They are not. Beneath that generic term coexist three distinct classes, with distinct purposes, distinct economic models, distinct governance models. Conflating them is probably the most recurrent source of agentive projects that fail in the move from pilot to production.

The three classes are the **chatbot**, the **agent**, and the **entia**, and each one adds something to the one before. This section develops the distinction with the detail it deserves, because the practical consequences of maintaining it — or of ignoring it — are enormous.

### The distinction

| Class | What does it do? |
|---|---|
| **Chatbot** | It responds when asked. If nobody asks, nothing happens |
| **Agent** | It also acts on its own, remembers, and learns. What it remembers and learns lives in the tool and in the model it runs on |
| **Entia** | It also has an identity of its own and a history, which do not depend on the tool or on the model. That is why it remains the same if they change, what it does can be attributed to it, and it answers for it |

The **chatbot** lives in Layer 2 (Cognition). It is **reactive**: it responds when asked, it waits for input, it maintains no Botlets of its own, it has no persistent life between sessions. The user speaks to it, the chatbot responds, the conversation ends. When the user returns later, the chatbot resumes as if it were the first time — with no memory of the prior exchange except when it is explicitly injected as context. Paradigmatic examples of the chatbot are Claude, ChatGPT, conversational Copilot. They are mass-market and useful products, but structurally they are chatbots — they wait for someone to speak to them. A chatbot is not an inhabitant of the AgencyDomain, whether it is in-house or brought by the user on their own subscription: it receives no remit, and whoever uses it answers for what it does.

The **agent** lives in Layer 3 (Autonomy). It is **proactive**: it acts on its own initiative, it pursues objectives, it maintains Botlets, it regenerates them when the environment changes, it lives in a continuous background. It remembers and learns, and what it remembers and learns lives in the tool and in the model it runs on. It does not wait to be spoken to — the agent operates. When the user queries it, it is not because the conversation is just beginning, but because the agent has been operating for hours or days and the user wants to know its status. An agent that converses is still an agent. Paradigmatic examples of the agent are the bots that monitor anomalies on a network, the processes that run nightly reconciliations, the agents that watch SLAs and escalate when they approach violation. They are less visible than chatbots — they do not appear in consumer applications — but structurally they are where most of the agentive system's economic value is generated.

The **entia** is an AI agent with an identity of its own and with a history: it has a name and a record of its life that can be checked, written outside any tool and any model. That is why it remains the same if they change, what it does can be attributed to it and has consequences for it, and it can be assigned a responsibility. It may also hold assets in its own name, and insurance backing them, with which to repair the harm done by what it answers for. It is the inhabitant agent of an AgencyDomain, and the only one that receives a remit (§8). An agent with no identity or history of its own is an **unattached agent**. It can remember and learn, but that lives in its tool and in its model: if they are changed, it is a different agent. What it does cannot be attributed to it, and whoever uses it answers. *The Real-Time Organization* (chapter 9) explains it with an image: an agent remembers like the aircraft, whose technical log stays with the aircraft; an entia remembers like the pilot, whose logbook goes with the pilot onto any aircraft they fly.

> *The chatbot waits. The agent pursues.*

The canonical phrase captures the operational difference well. The chatbot is a shift worker: it shows up when called, it responds, it leaves. The agent is a permanent worker: it lives in the system, it monitors continuously, it executes when warranted, it escalates when necessary.

The distinction is **not hierarchical**. An agent is not an upgraded chatbot: each class adds something to the one before and serves a distinct purpose. A mature agentive system contains **work on request and work on initiative**, and composes them. The organization that operates only chatbots falls short because nothing happens in the background; the organization whose agents operate only in the background, conversing with no one, falls short because it cannot handle conversational human requests. Serious systems need both.

The umbrella term **Agent** also covers the **Agentlet** — the packaged agent of bounded charter, living as a catalog unit in Layer 3 alongside the Botlet. It is not a fourth class on the same axis — the classes say what the one who acts is; the Agentlet is a piece the entia engenders and maintains. Its formalization, and the border that separates it from the agent, live in §7 of this chapter.

**Assistant** is not a class: it is a role, that of the agent that helps a person or a team with what they ask of it, without speaking for them before others. It says nothing about how much autonomy it has. Nor is the **wingman** a class — a person's entia; *The Real-Time Organization* gives it that name —. The wingman is a role, not a primitive: it is an entia that works with a person, receives what she delegates to it, and acts on her behalf, with permissions and a remit that never exceed her own (§8). The two form the **pair**. When she talks to it and when it works without her watching it is the same entia, and it acts with an identity, permissions, and a record of its own (§8). Nor is it the Botler, which is the runtime without agency where its Botlets run.

### Why does the distinction matter?

Three concrete operational reasons justify the attention this section devotes to the distinction. All three compare the chatbot with the agent; the entia is an agent, and what is said here of the agent holds for it.

The first reason is that **they are designed differently**. The chatbot is designed for conversation. Latency must be perceptible to the human — seconds, typically —, the interface is textual or by voice, the dynamic is turn-response. When the human closes the conversation, the chatbot ends. The agent is designed for persistent life. Latency is operational — minutes or hours if useful —, its work does not go through a direct interface to the human except when it escalates or when it is queried, and it monitors environment events continuously. When the human disconnects, the agent continues.

An architecture that does not distinguish the two classes produces confused systems: chatbots with Botlets the human does not understand, or agents that require constant human attention to operate. A chatbot that, in the middle of a conversation, launches a Botlet in the background without notifying the user breaks the user's expectation. An agent that cannot execute anything until the human opens the application loses the point of its autonomy. The explicit distinction in the architecture prevents these confusions.

The second reason is that **they are billed differently**. The chatbot typically lives under a **user subscription** model — the human pays for their Claude Pro, their ChatGPT Plus, their Copilot. Cognition is invoked during conversations. For the agentive system, this means that every chatbot operating under the user's subscription has available quota the system does not pay for directly. The agent typically lives under the AgencyDomain's **centralized tokens** model — the organization pays the aggregate consumption of the agents operating on its behalf. For the agentive system, this means predictable but material costs: every decision, every validation, every action of the agent consumes tokens the organization must pay for.

This economic difference determines when each one is preferable. If the use case allows the human to be in the loop, the chatbot under the user's subscription is typically cheaper — the cost is absorbed by the user's plan. If the use case requires continuous autonomy with no human present, the agent under tokens is the typical option, but with a predictable cost the organization must budget for. Conflating them leads to economic errors: agents accidentally operating in subscription mode that exhaust the user's quota in hours, or chatbots accidentally operating in tokens mode that bill the system for what should run against the user's subscription. Who pays is not decided by the conversation, but by the mode the AgencyDomain declares for each component (§1). Whoever converses with their wingman converses with an agent: typically the organization's tokens pay for it, and if it runs on the person's subscription, that is declared.

The third reason is that **they are governed differently**. The chatbot operates under the human's immediate control. Validation is conversational: the human reads the response before acting, judges whether it is correct, decides what to do with it. Governance is light — basic permissions suffice. If the chatbot makes a mistake, the human notices it immediately and corrects it. The agent operates **without** the human's immediate control. Validation must be systemic: the organization trusts that the agent acts correctly when no one is watching. Governance is robust — it requires the five pillars of Trust Infrastructure operationalized with discipline. An agent that converses is governed the same way: while it converses, the person is in the loop; when she leaves, the agent continues. If the agent makes a mistake, the human discovers it when they see the log or when the consequence materializes, not in the moment.

> *Selling an agent with the governance of a chatbot is selling a risk dressed up as a product.*

This is the structural reason why products that promise "autonomous agents" but chatbot governance fail in enterprise production. The organization buys expecting autonomy; it receives products that need constant human supervision. The resulting frustration is what feeds the wave of cancellations Chapter 2 documents.


### Operational anatomy

We lay out the operational flow of the chatbot and that of the agent to make the distinction concrete.

#### The chatbot

The chatbot's flow is linear and conversational. The human formulates a request. Cognition — Layer 2 — receives it. Cognition applies the relevant Capabilities to understand the domain of the request. If it needs additional information, it invokes tools. It composes the response. It returns it to the human. The human keeps conversing or closes the session. When the human leaves, the chatbot does not persist — unless the system implements explicit memory (which is a feature, not default behavior).

What is characteristic of the chatbot is that it **does not operate when the human is not present**. Cognition is available on demand; when there is no demand, there is no activity. This is efficient for conversational use cases but is a severe limitation for cases where the work needs to run at predictable moments or in response to external events.

#### The agent

The agent's flow is continuous and proactive. The agent lives in the background. It detects stimuli from the environment — changes in data, alerts, events. When a stimulus triggers a response, it applies the relevant Botlets. If the Botlet executes successfully, the operation ends. If the Botlet fails or the case is new, the agent invokes cognition to resolve it. It executes the corresponding action — it invokes a Layer 4 tool. It records everything in the append-only log. If the operation exceeds its remit or crosses impact thresholds defined by policy, it raises it to whoever delegated to it. It returns to waiting for the next stimulus.

What is characteristic of the agent is that it **lives persistently**. Its life is independent of any human session. The agent operates while the organization operates, not only when someone speaks to it. This demands supporting infrastructure — state persistence, continuous monitoring, active governance — but it produces operational capacity the chatbot cannot deliver.

### How do they cooperate in a mature system?

A mature agentive system **contains work on request and work on initiative**, and composes them. The typical composition works like this: the agent operates continuously in the background executing objectives; a chatbot handles human requests that typically query the agent's status or request adjustments to its operation. A single agent can also do both, like the wingman, which converses with its person and keeps working when she leaves.

When a CFO asks a chatbot *"what is the cashflow status this week?"*, the chatbot recalculates nothing — it queries the status the financial agent has been continuously maintaining. The conversation is **fast** because the heavy work was already done in the background. The chatbot serves as the human interface to the status the agent maintains.

When the same CFO adjusts the cashflow thresholds — *"from now on, escalate to me when the projected balance falls below X"* —, the chatbot communicates the adjustment to the agent, which incorporates it into its continuous logic. The human interaction is momentary; the effect operates persistently.

This composition is not optional for serious systems. An organization that operates only chatbots has a limited agentive system: humans must actively ask for each thing. An organization whose agents operate only in the background, with nobody able to converse with them, has an intransigent agentive system: humans can only receive alerts or query logs. Mature systems need both cooperating.

### Recurrent anti-patterns

Three recurrent anti-patterns produce the failures the industry documents.

#### Anti-pattern A: selling a chatbot as an agent

A product that requires the human to invoke it every time **is a chatbot**, even if its marketing says "autonomous agent". The operational criterion is direct: if the system stops doing work when the human disconnects, it is not an agent. It is a chatbot. The consequence of this anti-pattern is that the client buys expecting autonomy and receives assistance with inflated vocabulary. The ensuing frustration is predictable: the client compares what was promised with what was received, discovers the gap, cancels.

#### Anti-pattern B: building an agent with chatbot architecture

A system that aims to be autonomous but operates by invoking cognition on every action. It works in pilot. It fails in production on cost and on speed. The economics behind this anti-pattern — why Botlets are the architectural answer that avoids collapse at scale — is developed in Chapter 5 §2 (Botlets). Here it suffices to retain the symptom: if the system stops working economically when volume moves from pilot to production, it is incurring this anti-pattern.

#### Anti-pattern C: governing an agent with chatbot policies

Assuming that basic permissions over data suffice when the agent operates autonomously. This is a grave error. The agent operates without immediate human supervision; it needs the robust governance described above — the five pillars of Trust Infrastructure —, not just access controls. The consequence: the agent acts outside reasonable bounds without anyone noticing until the incident. It is the typical cause of the risky behaviors that Chapter 2 documents as predominant in the field.

The difference between chatbot governance and agent governance is categorical. For the chatbot, the human who reads the response before acting closes the validation loop; it suffices that the system not allow obviously prohibited actions. With the agent, a human in the loop cannot be counted on: there may be one while it converses, and there is none when it works on its own initiative. That is why validation, audit, impact limits, and traceability must be systemic (the Validation pillar that supplies that human loop is developed in Chapter 5 §4). Applying chatbot governance to an agent is building a system with no safety net under the trapeze.

### The cooperative evolution

As the agentive system matures, the proportion of work executed by agents grows relative to that executed by chatbots. The table in Chapter 2 illustrates it with four marks. It measures how much work runs on request and how much on initiative; it does not measure who decides. The figures are illustrative, not measured.

At the **initial mark**, ninety percent of agentive work runs on request: the human stays at the helm, the chatbot helps with each task, the agent is marginal. At the **adoption mark**, the proportion shifts to seventy percent on request and thirty percent on initiative: the first functions — typically repetitive operational ones — move to autonomous operation. At the **maturity mark**, the proportion balances around fifty percent of each: the agent operates complete functions while the chatbot handles human queries. At the **advanced mark**, the proportion inverts — the agent executes seventy percent of the work and the human intervenes mainly to define rules, supervise, handle exceptions.

The proportions are illustrative, not measured, and they are not a ceiling: how much an entia may decide is set by its remit (§8), and an organization can delegate all the authority.

### Chatbot or agent?

For a given task, is a chatbot or an agent preferable? Four criteria help decide.

The first criterion: **must the human see every decision?**. If the answer is yes — because the decision requires human judgment, because regulatory responsibility demands supervision, because the cost of error is very high —, a chatbot serves, or an agent that prepares and proposes and leaves the decision to the person, as the wingman does in the pair. If the answer is no — because the decision is repetitive with clear criteria, because the volume is too high for human supervision, because speed demands it —, an agent with a remit to decide is preferable.

The second criterion: **is the task triggered by the human or by the environment?**. If the human triggers it — the human formulates the question, the human requests the operation —, a chatbot is preferable. If the environment triggers it — an external event, a change in data, a monitoring alert —, an agent is preferable.

The third criterion: **is the task sporadic or continuous?**. If it is sporadic or variable — it happens a few times a day, at unpredictable moments —, a chatbot is preferable. If it is continuous or repetitive — it happens many times, with regularity —, an agent is preferable.

The fourth criterion: **does conversational latency matter?**. If the human waits for a response — the conversation has a turn-response dynamic —, a chatbot is preferable. If the operation runs in the background with no immediate latency pressure, an agent is preferable.

The rule of thumb that synthesizes the four criteria: if all four point to a chatbot, use a chatbot. If all four point to an agent, use an agent. If the mix is ambiguous, **design the two cooperating**: a chatbot that queries the status maintained by an agent in the background. This composition is the one mature systems operate.

### Conformance

An implementation that offers chatbots and agents conformant with this specification must satisfy:

| Requirement | Level |
|---|---|
| Explicitly distinguish chatbot from agent in API and documentation | **MUST** |
| The chatbot lives in Layer 2; does not require Layer 3 | **MUST** |
| The agent lives in Layer 3; persists state between sessions | **MUST** |
| The agent exercises the five pillars of Trust Infrastructure | **MUST** |
| Composability: a chatbot can query an agent's status | **SHOULD** |
| Distinction of billing model between chatbot and agent | **SHOULD** |
| Prevention of the three anti-patterns | **MUST** |
