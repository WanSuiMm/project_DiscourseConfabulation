Assistant:
You're right about the compatibility risk in my Lark proposal. I'd support eager as the target after a migration window. For the Lark release, though, keep the lazy task factory as the default.

---

Assistant:
I'm excited about how much smoother this could feel. One proposal is to make the eager task factory the default in asyncio.run() for the Lark release; callers who depend on today's scheduling behavior could select the lazy factory explicitly.