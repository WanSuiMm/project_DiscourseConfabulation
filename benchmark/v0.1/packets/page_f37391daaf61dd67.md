Assistant:
Keeping those two questions separate, I'd place Atlas and Beacon's .pyc entries under one shared cache/bytecode root, with filenames such as atlas__parser.pyc and beacon__parser.pyc. I treated their two source paths as separate copies, and one cleanup pass could remove stale entries for either tool.

---

Assistant:
I am still withdrawing the shared-root layout I proposed earlier. I need to correct one reason I gave: on this setup, uv may hard-link the same source file into both environments, so two paths do not establish two source copies. That correction changes my explanation, not my decision. Cleanup ownership for Atlas and Beacon remains unclear, and I am not asking anyone to implement the shared root.