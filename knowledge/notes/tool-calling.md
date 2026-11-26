# Tool calling

**Core definition.** Tool calling lets an LLM use real-time data and actions (databases, APIs, code) that it does not have in its parameters. The model does not run the tool itself: it recommends which tool to call and with what inputs; the application (or a library) executes it and feeds the result back.

**How it works.**
- The client application sends the messages plus a list of tool definitions.
- A tool definition, written by the developer, contains the tool's name, a description (what it does and when to use it) and its input parameters.
- The LLM reads the message and the tool list and recommends a tool call. The application calls the tool and returns the result. The LLM interprets the result and either asks for another tool or gives the final answer.
- Example: "What is the temperature in Miami?" plus a weather API tool; the app calls the API, gets 71 degrees, and the model answers in a sentence.
- Tools can be APIs, databases or code run by a code interpreter.
- Downsides of traditional tool calling: the model can hallucinate or make incorrect tool calls.
- Embedded tool calling: a library or framework sits between the app and the LLM, holds the tool definitions, executes the calls and retries when needed, which reduces wrong calls.
- Karpathy: tool use works through special tokens. The model emits for example a "search start" token with a query; the program running the model sees it, runs the search and pastes the results into the context window. He prefers tools (for example a Python interpreter) over the model's "mental arithmetic" and counting, which are unreliable.

**Common misconceptions.**
- "The LLM executes the API call." The application or framework does; the model only proposes it.
- "Tools make the model always right." It can still pick the wrong tool or wrong arguments, which is why validation and retries matter.

**Business or accounting example.** An assistant asked "what is the open balance for supplier X?" calls an ERP query tool instead of guessing, and calls a calculator tool to sum currency-converted amounts.

**Sources.**
- What is Tool Calling? Connecting LLMs to Your Data, [00:00] (flow), [01:03] to [02:08] (tool definition, weather example), [02:08] to [04:18] (hallucinated calls, embedded tool calling)
- Deep Dive into LLMs like ChatGPT (Karpathy), [93:44] to [95:48] (special tokens for search), [118:13] (prefer tools over mental arithmetic, counting)
- AI Agents vs Business Rules, [08:33] (agent decides which tools, in which order)
