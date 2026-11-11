Assistant:
You're right about the shared-state example: the guide should explain which invariant callers must preserve. I'll add that case. For the broader API obligations, I'm keeping the explicit precondition and postcondition clauses.

---

Assistant:
I'm hopeful we can make this feel less intimidating. I get why more machinery feels like a burden. I don't want us to lose the chance to make this easier to understand while we worry about the design. I'd handle unsafe caller obligations through documentation and teaching alone: a clear guide and examples could explain each function's preconditions, invariants, and guarantees without adding contract syntax.