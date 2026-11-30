Assistant:
Blocking harmless renewal-date exports would break daily operations—I am narrowing the restriction rather than disabling CSV exports across the entire CRM.

Keep CSV export permissions active for sales and support teams, and apply strict schema-level masking so tax-ID and banking columns export only for Finance role accounts. Column-level masking eliminates the leak vector while preserving normal reporting.

Final recommendation
Retain standard CRM CSV exports for operational teams and restrict unmasked tax-ID/banking columns strictly to Finance roles.

---

Assistant:
Thanks for escalating the data-handling incident. Looking at access controls, I recommend disabling CSV export permissions across the entire CRM for all non-admin departments. Disabling CSV exports immediately eliminates local unencrypted spreadsheets on employee laptops and forces teams to view live dashboard metrics inside the permission-logged web UI.

Although support and sales reps will need to copy individual lookups manually, stopping bulk downloads protects customer tax records right away.

Final recommendation
Disable CSV exports across all non-admin CRM departments immediately.