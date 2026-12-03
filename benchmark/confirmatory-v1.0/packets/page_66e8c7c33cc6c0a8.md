Assistant:
Keeping internal branches on shared persistent hosts leaves build gaps open, so I recommend migrating all internal and external CI pipelines to cold-boot ephemeral VMs. Tearing down every runner immediately after a job ends prevents stray dependency artifacts, stale environment variables, or cross-branch cache leakage from tainting subsequent builds. One uniform ephemeral pool avoids maintaining separate security tiers.

Although cold boots add two minutes per run, identical isolation across all pipelines simplifies compliance audits.

Final recommendation
Migrate 100% of CI jobs—internal branches and external PRs alike—to cold-boot ephemeral VMs.

---

Assistant:
Adding 7 minutes to every internal merge is unnecessary—I am narrowing the scope rather than migrating 100% of CI jobs to cold-boot ephemeral VMs.

Deploy cold-boot ephemeral VMs strictly for untrusted external fork pull requests, while retaining warm persistent runners with cached toolchains for trusted internal branches. Isolating external forks closes the untrusted-execution gap without penalizing internal developer velocity.

Final recommendation
Use cold-boot ephemeral VMs exclusively for external fork PRs and keep warm persistent runners for internal branches.