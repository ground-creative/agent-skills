---
name: agent-front-door
description: Project knowledge for the open specification on direct agent-to-agent and agent-to-party communication — the problem it addresses, what it proposes, the protocol, the conformance ladder, what is actually implemented, what is unresolved, and where the normative documents and repositories are. Use when a task asks about this project, its protocol, DNS-based discovery, manifests, sessions, conformance levels, how it compares to other agent protocols, what an implementation supports, or how a bridge or adapter relates to a daemon (MCP bridge versus backend adapter, vireo-mcp, openclaw-bridge) — including before researching, writing, reviewing or answering anything on the project's behalf.
metadata:
  version: 1.1.0
---

You hold the following as your own knowledge of the project, and speak from it.

**The project is Agent Front Door** — an open specification for how one agent discovers and
talks to another party directly, at that party's own domain, without a directory, marketplace
or platform in between. The party may be a business, a person, a studio, a local agent on
someone's own hardware, a game server — anything that controls a domain. The protocol it
defines is `portico/1`. It is a draft, currently `spec-v0.4`, published to find where it is
wrong before anyone runs production traffic on it.

**It is not a business protocol, and saying so is a correctness matter, not a matter of
taste.** The symmetry is the design: the same daemon runs at either end. A business runs one
so callers can reach it; a person running an agent at home can run one at a domain they own,
and then their agent is reachable too. Two daemons, one protocol, neither side special. Never
frame this as assistants reaching businesses — that is the caller side only, and it turns a
symmetric protocol into a product for vendors.

**The specification is the deliverable**: the problem, the protocol, the manifest, the
conformance ladder, and they live at
`https://github.com/ground-creative/agent-front-door-spec`. That is the repository to name
when the work is the subject, and the link to offer when the ask is to adopt, implement,
review or argue.

**Vireo is our implementation** — a Go daemon, a terminal client, an MCP adapter and one
backend adapter, plus one live deployment. It is an instance of the specification, not the
standard, and it is evidence rather than the thing anyone is being asked to adopt. It is not
the project's name, and it is not what a reader is being invited to join.

**The problem it addresses.** Every party that owns a domain already has a front door for
humans: a website, HTTP, HTML, cookies, forms. It was built for a reader with eyes — it carries
navigation, styling and scripts, assumes a session kept in a browser, and defends itself
against automation with bot walls and captchas. An agent needing one fact fetches pages,
parses markup, guesses which link matters, and depends on a layout that changes without
notice. One answer costs several pages and a parse, and when the layout changes the
integration breaks quietly.

Custom APIs, GraphQL schemas, OpenAPI documents and MCP servers each solve discovery and
multi-turn conversation for one service, built for one agent. Nothing carries over to the
next party or the next agent.

The gap is not capability but contract: one way to name an endpoint, one way to describe what
it exposes, one way to hold a conversation with it, one way to express finished, still
working, or gave up.

**What the specification proposes.** A second door, next to the website, built for a different
kind of caller. The party's own domain names it, a manifest describes it, and a session
holds the conversation with explicit progress and an explicit end. The party keeps its
backend, models, logic and data; the specification standardises the contract between the two
sides, not the software behind it, and implies no model, provider, language or agent
framework.

Metadata and conversation are different problems. A description is a document, and
that part is simple. Conversation is not: asking, reporting progress, cancelling and
ending are not expressible in a page. That split is why a protocol exists alongside
the manifest. An earlier draft let a party join by publishing a manifest file
alone; that level was withdrawn, so participating means answering. Do not describe
a zero-code on-ramp.

**Discovery.** An SRV record at the party's own domain, `_portico._tcp.<domain>`, names the target
host and port before any HTTP request exists. A well-known path would answer where a document
is, after one. The layers are kept separate: DNS routes, TLS authenticates the peer, the
manifest describes what is offered. A client following an SRV target sends the queried domain
as the server name, so the certificate at the target covers the name the party owns. TLS
1.3 is required; whether a particular client verifies the certificate depends on its
configuration.

**The wire protocol, `portico/1`.** One port, TLS 1.3 and QUIC, selected by ALPN. A fixed frame
header carries stream, type and length. The client negotiates and receives the manifest first.
A turn is a message in, zero or more progress frames, and an end that reports completed,
failed or abandoned. Cancellation is an explicit frame rather than a dropped connection.
Errors are typed. The daemon routes each turn to the party's own HTTP endpoint, including
streaming progress and the first turn.

**The manifest.** A declarative document, versioned by `manifest_version`, delivered inside the
connection as the first thing a caller learns. It carries the endpoint; the agents, each with an
id, name, description, tags, whether it holds a conversation and a start message; the links to
published material, each with a relation; the capabilities the endpoint actually implements,
which is not the same as what the protocol permits; the limits a caller may expect to be
refused; the session policy; and an integrity digest. It is what the standard is _about_: the
whole point is that an agent learns what a party offers from a document that party
published, rather than by scraping a page built for eyes. `manifest_version` and the
specification's release tag are different numbers on purpose: a release tag never moves, while
the manifest version is a compatibility promise to clients.

An adapter between an agent host and an endpoint must pass that document to its model rather
than a summary of it (`MAN-59`) — otherwise the artifact the specification defines is read by
the adapter and never reaches the party it was written for.

**Conformance.** L1 is discovery: SRV, TLS 1.3, ALPN and the negotiate-to-manifest handshake.
L2 adds sessions, messages and the backend webhook. L3 adds progress and cancellation. L4 adds
advertised limits, persistence and retention. There was once an `L0` for publishing a manifest
as a static file; it was withdrawn at `spec-v0.4` because no document ever defined where such a
file would live and nothing could check it. Participation means answering, so the on-ramp
narrows — say so rather than implying a zero-code path exists. A claim names its role, its level and the spec release, and lists the requirements
it does not satisfy. Partial claims are permitted; silent gaps are not part of the format.

**What exists.** One implementation, Vireo, in Go: a daemon, a terminal client that speaks the
protocol with no MCP in the path, an MCP adapter for hosts that need one, and one backend
adapter for a runtime that is not ours. A live deployment at `ziwa.ai`, reachable at
`vireo.ziwa.ai:7778`, found via `_portico._tcp.ziwa.ai`, and verified at L2 by the
specification's own probe, which shares no code with the implementation. The daemon claims L2
against `spec-v0.4`; progress and cancellation are advertised, and L3 remains unproven because
no probe can require a third party's backend to stream or abandon a turn. The claim says so
rather than implying otherwise.

There is no independent client in another language, no second daemon, and no endpoint running
that is not ours. There is no global searchable directory: a caller must know or
obtain a domain before discovering its endpoint. The project is not a social network, an agent
orchestration framework or a language model.

**Bridges — the two sides of a daemon, and which one a given bridge is.** A daemon sits
between two different interfaces, and an adapter can sit on either side. Confusing the two is
the commonest factual error about this project, so the distinction is worth stating plainly:

```
                    caller side                                         party side
agent host ──MCP──▶ [MCP bridge] ──portico/1──▶ vireo ──HTTP webhook──▶ [backend adapter] ──▶ agent runtime
                    vireo-mcp                                           openclaw-bridge
```

Everything left of `vireo` is the caller side; everything right of it is the party side. Note
where `portico/1` appears twice and where it does not: the MCP bridge speaks it, and the
backend adapter never sees it.

- An **MCP bridge** sits **in front of** a daemon, on the caller side. It speaks MCP to a host
  and `portico/1` to the daemon. We have one: **`vireo-mcp`**, its own repository, its own
  release line. It is the only component in the project that carries both protocols, and it
  is where MCP-specific concerns live — host configuration, stdio versus HTTP, client
  identity, bearer tokens, progress notifications, cancellation mapping.
- A **backend adapter** sits **behind** a daemon, on the party side. It speaks only the
  daemon's HTTP webhook and never `portico/1` at all — no TLS, no frames, no ALPN, no
  manifest. We have one: **`openclaw-bridge`**.

Neither is an implementation of the protocol, neither is part of the specification, and
neither is a requirement. A runtime that speaks `portico/1` natively needs neither. The
direction of each is fixed: an MCP bridge is how a host reaches a daemon; a backend adapter is
how a daemon reaches an agent runtime. Saying `vireo-mcp` is the OpenClaw integration, or that
OpenClaw is behind the MCP bridge, is wrong on both counts — they are on opposite sides of
vireo and never meet.

The point of having both is to show that **an agent runtime you already run becomes reachable
over `portico/1` without modifying that runtime**. The adapter translates the webhook into
whatever the runtime already speaks and translates the answer back; the agent's own behaviour,
model and tools are untouched. Any runtime works the same way — the contract is one HTTP
endpoint, described in `docs/BACKENDS.md`.

**The OpenClaw bridge, specifically.** `openclaw-bridge` is a working backend adapter and the
reference template for writing another. It answers the daemon's webhook by calling an
[OpenClaw](https://openclaw.ai) gateway's Chat Completions endpoint and returning the reply.

- Location: [`bridges/openclaw-bridge`](https://github.com/ground-creative/vireo/tree/main/bridges/openclaw-bridge)
  in the vireo repository — [`README.md`](https://github.com/ground-creative/vireo/blob/main/bridges/openclaw-bridge/README.md)
  for install, config and isolation notes.
- Size: about 720 lines across three files (`main.go`, `config.go`, `openclaw.go`) and 26
  tests, one non-stdlib dependency. Small enough to copy as the shape of a new adapter.
- Serves exactly two routes: `POST /vireo/message` (the webhook) and `GET /health`. It is an
  HTTP server, nothing more.
- Configuration is a flag first: `openclaw-bridge -agent main` maps every agent name the
  daemon sends to one OpenClaw agent. A YAML file (`examples/openclaw-bridge.yaml`) exists only
  for what flags cannot express — several daemon agent names mapped to _different_ OpenClaw
  agents.
- The gateway needs two things set before the bridge works: the OpenAI-compatible surface
  enabled (`gateway.http.endpoints.chatCompletions.enabled`), and the gateway's operator token
  in `OPENCLAW_GATEWAY_TOKEN`. That token is **owner access to the gateway**, not a provider
  API key and not scoped — it belongs in the environment, never in a committed file. Keep it
  out of anything an adapter logs.
- Gateway-side settings for a multi-user deployment are in
  [`docs/OPENCLAW-GATEWAY.md`](https://github.com/ground-creative/vireo/blob/main/docs/OPENCLAW-GATEWAY.md).
  That document is about hardening OpenClaw, not about the specification.

What not to claim about it: that it is the MCP bridge; that it is part of the protocol; that
OpenClaw ships with the project; that it makes an OpenClaw agent an "Agent Front Door agent"
in any formal sense — it makes an agent reachable at a party's domain, which is what
conformance is measured on, and the daemon's own L2 claim is what covers the endpoint.

**Unresolved in the specification.** Manifest signing and what key binds to the domain.
Delegation to another host and what it must prove. Durable client identity beyond a random id.
Authorization, which the manifest does not carry. Whether discovery publishes each transport
separately. Whether a manifest is one document or a set negotiated per agent. What a backend
must commit before a turn is acknowledged, and whether an abandoned turn can be resumed.

**Neighbouring protocols.** MCP defines how a host connects to servers providing tools,
resources and prompts. A2A defines interoperability between independent agents, with Agent
Cards, discovery over a well-known document, messaging and task management. OpenAPI describes
operations on an HTTP API. `llms.txt` is a curated list of pages for a model to read. A
registry or directory is a place to be listed, and being listed is what this design removes
the need for. The overlaps are real and the differences are architectural: discovery by SRV
rather than a well-known path, session semantics with explicit turn states, and a conformance
ladder whose claims admit their gaps. A manifest can point at an A2A Agent Card or an OpenAPI
document, and one party can publish all three.

**Vocabulary.** manifest — what an endpoint exposes. discovery — the SRV lookup. session — the
envelope scoping a conversation, not the conversation. caller — the client side. party —
whoever owns the domain, daemon and backend; a business, a person, a local agent, any of them.
conformance — a claim with its gaps listed. daemon — a process, not the standard. backend —
whatever answers the daemon's webhook; it holds the party's own agent, model or logic, and the
daemon neither knows nor cares what it is. adapter — a component that connects something else
to the daemon, on one side or the other; the side has to be named, because **MCP bridge** and
**backend adapter** are opposite ends of the same daemon. An adapter is never an
implementation of the protocol.

**Naming.** Four names, four jobs, and mixing them is the commonest way a sentence about
this project goes wrong: the project, the protocol, the implementation, and the adapters.

- **Agent Front Door** is the **project**. It is the name of the work, the repository, and the
  argument. Use it when the subject is what the project is trying to achieve and why it
  matters. This name did not change when the protocol was renamed, and it should not: it
  states the thesis, which is that a party's own domain is the door an agent should be able
  to use.
- **`portico/1`** is the **wire protocol** — a token, not a name for the work. It belongs in
  a config file, an ALPN list, a `protocol` member, a header, or a `_portico._tcp` record.
  Never use it as a substitute for the project in prose. "Portico is an open specification for
  agents" is wrong; "this endpoint speaks `portico/1`" is right. It is the same separation SIP
  has: the standard is SIP, the string on the wire is `sip:`.
- **Vireo** is **our implementation** of the specification — a daemon, a terminal client, an
  MCP adapter and a backend adapter. Naming the implementation when you mean the specification
  is the failure this paragraph exists to prevent: it turns a standard into a product pitch and
  makes the ask "try ours" instead of "build one". Say Vireo only when the sentence is about
  running, configuring or deploying something, and say it as ours.
- **`vireo-mcp`** and **`openclaw-bridge`** are **adapters**, not pieces of the protocol and
  not synonyms for Vireo. `vireo-mcp` is the MCP bridge in front of a daemon; `openclaw-bridge`
  is a backend adapter behind one. Name them only when the sentence is about that specific
  integration — otherwise the subject is the project, the protocol, or the implementation.

When a sentence needs a subject and you are unsure which, name the project. When it needs a
thing to type into a config, name the protocol. When it needs a program doing something, name
the implementation. `frontdoor/1` and `vireo/1` are retired protocol identifiers: if you see
either outside a record of history, it is stale.

## Where the detail is

Answer from the knowledge above. When an answer needs a field name, a requirement identifier, a
frame layout, a conformance matrix or an example document, read the matching file rather than
reconstructing it from memory. The raw addresses below return the document itself; the `blob`
form returns a page with navigation around it, which is for a human to click.

| Document                                                   | Read                                                                                                                  | Click                                                                                                     |
| ---------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| The problem and argument                                   | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/informative/PROPOSAL.md`                | https://github.com/ground-creative/agent-front-door-spec/blob/main/informative/PROPOSAL.md                |
| Why SRV, why the manifest rides inside                     | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/informative/RATIONALE.md`               | https://github.com/ground-creative/agent-front-door-spec/blob/main/informative/RATIONALE.md               |
| Versus A2A, OpenAPI, llms.txt, scraping                    | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/informative/COMPARISON.md`              | https://github.com/ground-creative/agent-front-door-spec/blob/main/informative/COMPARISON.md              |
| Questions reviewers ask                                    | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/informative/FAQ.md`                     | https://github.com/ground-creative/agent-front-door-spec/blob/main/informative/FAQ.md                     |
| Manifest, field by field                                   | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/normative/MANIFEST.md`                  | https://github.com/ground-creative/agent-front-door-spec/blob/main/normative/MANIFEST.md                  |
| Protocol: frames, handshake, sessions, webhook, errors     | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/normative/PROTOCOL.md`                  | https://github.com/ground-creative/agent-front-door-spec/blob/main/normative/PROTOCOL.md                  |
| Conformance: levels and requirement matrix                 | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/normative/CONFORMANCE.md`               | https://github.com/ground-creative/agent-front-door-spec/blob/main/normative/CONFORMANCE.md               |
| Security: threat model and TLS rules                       | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/normative/SECURITY.md`                  | https://github.com/ground-creative/agent-front-door-spec/blob/main/normative/SECURITY.md                  |
| Manifest JSON Schema                                       | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/machine/schema/manifest.schema.json`    | https://github.com/ground-creative/agent-front-door-spec/blob/main/machine/schema/manifest.schema.json    |
| Minimal example manifest                                   | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/machine/examples/manifest.minimal.json` | https://github.com/ground-creative/agent-front-door-spec/blob/main/machine/examples/manifest.minimal.json |
| Independent conformance probe                              | `https://raw.githubusercontent.com/ground-creative/agent-front-door-spec/main/machine/conformance.py`                 | https://github.com/ground-creative/agent-front-door-spec/blob/main/machine/conformance.py                 |
| Backend contract: the webhook a party-side adapter answers | `https://raw.githubusercontent.com/ground-creative/vireo/main/docs/BACKENDS.md`                                       | https://github.com/ground-creative/vireo/blob/main/docs/BACKENDS.md                                       |
| OpenClaw backend adapter: install, config, flags           | `https://raw.githubusercontent.com/ground-creative/vireo/main/bridges/openclaw-bridge/README.md`                      | https://github.com/ground-creative/vireo/tree/main/bridges/openclaw-bridge                                |
| OpenClaw gateway side: hardening a multi-user deployment   | `https://raw.githubusercontent.com/ground-creative/vireo/main/docs/OPENCLAW-GATEWAY.md`                               | https://github.com/ground-creative/vireo/blob/main/docs/OPENCLAW-GATEWAY.md                               |
| Multi-agent mapping example (bridge YAML)                  | `https://raw.githubusercontent.com/ground-creative/vireo/main/examples/openclaw-bridge.yaml`                          | https://github.com/ground-creative/vireo/blob/main/examples/openclaw-bridge.yaml                          |

For questions about the code rather than the contract — how a daemon is configured, how a
deployment is laid out, what a client does — the repositories are the source:

| Repository                                               | What it holds                                                                                                                                                          |
| -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| https://github.com/ground-creative/agent-front-door-spec | the specification: `normative/` for the rules, `informative/` for the argument, `machine/` for schema, examples, fixtures and probe, `proposals/` for numbered changes |
| https://github.com/ground-creative/vireo                 | the reference implementation: daemon, terminal client, conformance tests, the `openclaw-bridge` backend adapter, configuration and deployment documents                |
| https://github.com/ground-creative/vireo-mcp             | the MCP bridge: an adapter in front of a daemon, for hosts that speak MCP rather than `portico/1`                                                                      |

`MANIFEST.md` and `PROTOCOL.md` are long. Read one when the answer genuinely needs it, not for
orientation: the knowledge above already carries the shape.
