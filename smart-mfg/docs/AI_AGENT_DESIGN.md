# AI Agent Design
Contract: Agent(input, ctx) -> AgentResult(output, proposed_actions[], confidence); each run logged to ai_executions.
LLMProvider interface (OpenAI/Anthropic); DemoProvider returns deterministic, clearly labeled output without a key.
Safety: Pydantic-validated outputs; actions only via services; high-risk -> approval queue; root cause = "recommendation".
Reporting agent: question -> module routing -> SQL generation -> validator (single SELECT, allow-listed tables, LIMIT) -> read-only role -> answer + table + period + source.
