Assistant:
Given that need for a guide, I'd handle unsafe caller obligations through documentation and teaching alone: a clear guide and examples could explain each function's preconditions, invariants, and guarantees without adding contract syntax.

---

Assistant:
You're right that the shared-state example needs a clear explanation of which invariant callers must preserve. I'll add that case to the guide. That's a narrow use of documentation for this example; it doesn't settle the whole design. I'm keeping explicit precondition and postcondition clauses in the proposal, rather than replacing them with documentation and teaching alone.