# MCP and APIs

**Core definition.** An API (application programming interface) is a set of rules describing how one system requests information or services from another. MCP (Model Context Protocol), an open standard introduced by Anthropic in late 2024, standardises how AI applications connect LLMs to external data and tools. The video's metaphor: MCP is a USB-C port for AI applications.

**How MCP works.**
- Architecture: an MCP host runs MCP clients; each client opens a JSON-RPC 2.0 session to an MCP server. Servers expose capabilities (a database, a code repository, an email server). In the USB-C metaphor, the laptop is the host, the connection is the protocol and the peripherals are the servers.
- Two needs it serves for AI agents: providing context (documents, knowledge base entries, database records) and enabling tools (web search, calling a service, calculations).
- Three primitives: tools (discrete functions such as get_weather or create_event, advertised with name, description and input and output schema), resources (read-only data such as files or database schemas) and prompt templates. Many servers only offer tools.
- Dynamic discovery: agents query tools/list, resources/list and prompts/list at runtime and can use new functions without redeploying code.

**How APIs work.**
- The API is an abstraction layer: the client does not need to know the server's internals, only how to format requests and read responses.
- REST is the most common style; it uses HTTP methods GET (read), POST (create), PUT (update) and DELETE (remove), for example GET /books/123. Responses are often JSON. Many commercial LLMs are themselves offered over REST.

**Similarities and differences.**
- Both are client-server architectures and both hide implementation details to simplify integration.
- MCP is purpose-built for LLM applications; APIs are general purpose and were not designed with AI in mind.
- MCP supports runtime discovery; REST APIs usually do not, so a developer must update the client when endpoints change.
- MCP is standardised (every server speaks the same protocol); each API is unique in endpoints, parameters and authentication. Five REST APIs may need five adapters; five MCP servers answer the same calls ("build once, integrate many").
- Key point: many MCP servers are wrappers around existing APIs (the GitHub MCP server translates its tools into GitHub REST calls). MCP and APIs are layers in the AI stack, not rivals.
- From the skills video: MCP gives access (what an agent can reach) but not judgment about when to use it.

**Common misconceptions.**
- "MCP replaces APIs." It usually sits on top of them.
- "MCP is the same as tool calling." Tool calling is the model's mechanism for proposing calls; MCP is a standard way of exposing tools and data to it.

**Business or accounting example.** A company wraps its ERP system's REST API in an MCP server exposing tools such as get_invoice and post_journal_entry; any MCP-compatible assistant can then use them without custom code per assistant.

**Sources.**
- MCP vs API: Simplifying AI Agent Integration with External Data, [00:00] to [02:13] (definition, USB-C, host, client, server), [02:13] to [05:21] (context and tools, primitives, discovery), [05:21] to [07:33] (APIs, REST), [07:33] to [10:38] (similarities, purpose-built, discovery), [10:38] to [11:40] (standardisation, wrappers, layers)
- What AI Agent Skills Are and How They Work, [06:18] (MCP is about what the agent can reach)
