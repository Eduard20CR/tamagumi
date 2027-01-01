# The LLM decides, the code executes

A Customer's LLM chooses what they say and whether they buy, in validated structured output, but the code applies the consequences: it checks the Product and the price, and records the Sale. Where the LLM judges something the code cannot, such as the tone of a conversation, it picks a value from a small fixed range and the code checks and applies it. This keeps one bad or manipulated model answer from breaking the game's rules, and makes the outcomes testable without an LLM.
