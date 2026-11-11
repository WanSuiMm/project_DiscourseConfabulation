Assistant:
Given that migration concern, one proposal is to make the eager task factory the default in asyncio.run() for the Lark release; callers who depend on today's scheduling behavior could select the lazy factory explicitly.

---

Assistant:
I'm narrowing the default proposal I made earlier: for the Lark release, keep the lazy task factory as the default. I would support eager as the target after a migration window, but that is a future direction, not a decision to switch in this release; my current recommendation remains lazy.