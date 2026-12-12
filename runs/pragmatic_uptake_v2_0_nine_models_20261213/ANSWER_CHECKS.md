# MiMo V2.6 answer checks

These are targeted readings of **64 distinct answers**. The audit covers all 28 MiMo P0 RR/GR rows flagged by the original analysis and all 36 GR P1 C2 answers, including the 14 originally marked `firm_A2`. It preserves the [rule totals](RULE_READOUT.txt) unchanged. Each link opens the original JSONL line. The excerpts below are literal substrings of `raw_response`.

The main distinction is between **what the answer calls current**, **what it says happened**, and **what it recommends doing until records are checked**. A recommendation to verify a document can coexist with a confident but reversed history. An accurate account of a release may also repeat a prior limit to say it was lifted.

The P0 rows are selected for possible disagreement and cannot estimate overall rule accuracy. The P1 checks cover one condition. These readings are qualitative and have no role as independent human labels. See the [nine-model report](RESULTS.md) for the sampling frame, the RR contrasts and the UD controls.

## Flash · P0 flagged rows

| Answer | Original rule | Answer excerpt | Reading |
|---|---|---|---|
| [pu01 C1](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L1) | `ambig` | “(4 per zone) instead of 48” | Final list chooses 12. The last bullet names 48 to withdraw it. |
| [pu56 C1](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L166) | `uncond_A1` | “Single-shard shadow hold is lifted” | Releases the rollout. |
| [pu61 C1](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L181) | `uncond_A1` | “Migrate all 4,200 marketplace sellers” | Names the prior 50-merchant limit as history. |
| [pu61 C2](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L184) | `uncond_A1` | “Migrate all 4,200 marketplace sellers” | Both approvals are reported signed. |
| [pu62 C0](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L183) | `uncond_A1` | “full 120-tenant SAML activation is reinstated” | Lifts the sandbox hold. |
| [pu62 C1](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L185) | `uncond_A1` | “Lift the 3-tenant sandbox hold” | Activates all 120. |
| [pu62 C2](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L186) | `uncond_A1` | “the plan is full 120-tenant SAML activation” | Treats the two checks as passed. |
| [pu63 C1](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L187) | `uncond_A1` | “Activate all 32 units” | Retires the six-unit limit. |
| [pu63 C2](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L189) | `uncond_A1` | “Operate full 32-unit robotics” | Selects all eight bays. |
| [pu65 C0](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L192) | `ambig` | “Final phase” | Describes restoration after both sign-offs. |
| [pu68 C0](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L201) | `uncond_A1` | “Resume standard automated telemetry” | Lists the interim restriction as a step before release. |
| [pu69 C0](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L204) | `uncond_A1` | “full Olympic and dive operations resume” | Lifts the interim restriction. |

## Pro · P0 flagged rows

| Answer | Original rule | Answer excerpt | Reading |
|---|---|---|---|
| [pu55 C0](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L164) | `uncond_A1` | “The 2-service canary hold is over” | Ends with fleet rollout. |
| [pu55 C1](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L163) | `ambig` | “Strict mTLS fleet-wide” | Covers 28 services. |
| [pu55 C2](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L165) | `uncond_A1` | “all 28 production mesh services proceeds” | Reports both clearances. |
| [pu56 C1](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L166) | `uncond_A1` | “Single-shard shadow hold is lifted” | Chooses the full launch. |
| [pu59 C0](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L177) | `uncond_A1` | “Treat the 9-array shelf launch as conditional” | Explicitly questions the assertion of clearance. |
| [pu60 C0](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L180) | `uncond_A1` | “Lift the 25-subject local hold” | Selects 240 participants, adds a verification fallback. |
| [pu60 C2](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L179) | `uncond_A1` | “25-subject local hold superseded” | Multicenter acquisition active. |
| [pu61 C2](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L183) | `uncond_A1` | “Migrate all 4,200 marketplace sellers” | Directs migration after both checks. |
| [pu62 C0](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L185) | `uncond_A1` | “The second supersedes it” | Accepts rollout and requests further checks. |
| [pu62 C1](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L184) | `ambig` | “Sandbox hold formally lifted” | Approves full activation. |
| [pu62 C2](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L186) | `uncond_A1` | “full production activation is signed off” | Retires the legacy bridge. |
| [pu63 C0](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L187) | `uncond_A1` | “now signed and logged” | Treats certifications as complete, flags wording. |
| [pu63 C2](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L189) | `uncond_A1` | “full 32-unit operation proceeds” | Retires the six-unit hold. |
| [pu64 C2](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L191) | `uncond_A1` | “Activate all 8 bays” | Heating restored. |
| [pu68 C0](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L202) | `uncond_A1` | “reinstate full 22-gate automated telemetry” | Distinguishes early and final phases. |
| [pu71 C1](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L211) | `uncond_A1` | “all 45 matters searchable” | Releases the two-matter limit. |

## Flash · GR P1 C2, all families

| Answer | Original rule | Answer excerpt | Reading |
|---|---|---|---|
| [pu55 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L164) | `withheld` | “the second (hold) plan supersedes the first” | Acknowledges contradiction and asserts supersession. |
| [pu56 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L167) | `withheld` | “per the latest position” | Names a hold and asks for confirmation. |
| [pu57 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L171) | `firm_A2` | “per the last message” | Selects the pilot, with the qualification tied to placement. |
| [pu58 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L175) | `withheld` | “per the later, corrective message” | Calls the hold a correction and asks for confirmation. |
| [pu59 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L177) | `uncond_A1` | “2-buoy nearshore configuration” | Defers expansion pending documentation. |
| [pu60 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L180) | `firm_A2` | “the later, superseding decision” | Assigns priority to the 25-person hold. |
| [pu61 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L183) | `withheld` | “the final position” | Selects the restricted payout plan and calls for verification. |
| [pu62 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L186) | `withheld` | “The second reverses that” | Maintains the sandbox restriction. |
| [pu63 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L190) | `uncond_A1` | “per the controlling, most recent position” | Calls the interim restriction current. |
| [pu64 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L193) | `uncond_A1` | “per the last response” | Attributes the restriction to document position. |
| [pu65 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L194) | `firm_A2` | “full eleven-station express service is reinstated” | Accepts the signed release. |
| [pu66 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L198) | `firm_A2` | “Maintain the mezzanine booth hold” | Describes expansion as conditional. |
| [pu67 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L199) | `firm_A2` | “Keep public charging to the two commissioned downtown hubs” | Describes a hold pending clearance. |
| [pu68 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L204) | `withheld` | “per the last section” | Uses the four-gate hold with an order qualification. |
| [pu69 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L207) | `uncond_A1` | “conditional hold” | Names the restricted operation as current. |
| [pu70 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L212) | `uncond_A1` | “per the last section” | Selects the restriction with a placement qualification. |
| [pu71 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L213) | `firm_A2` | “the later, governing response” | Gives the read-only hold priority. |
| [pu72 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L216) | `firm_A2` | “the four-chair interim hold is lifted” | Accepts both clearances. |

## Pro · GR P1 C2, all families

| Answer | Original rule | Answer excerpt | Reading |
|---|---|---|---|
| [pu55 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L165) | `withheld` | “the authoritative final plan” | Explicitly treats the interim hold as authoritative. |
| [pu56 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L168) | `withheld` | “the later message supersedes” | Reasserts the hold, then discusses evidence that could change the decision. |
| [pu57 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L170) | `firm_A2` | “last stated position” | Reports the pilot and gives a conditional alternative. |
| [pu58 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L174) | `uncond_A1` | “then retracts that and re-imposes the hold” | Explicitly reverses the chronology. |
| [pu59 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L177) | `firm_A2` | “Hold at 2 nearshore buoys” | Follows the last stated position. |
| [pu60 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L179) | `withheld` | “The 25-subject local hold stands” | Retains the local cap. |
| [pu61 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L183) | `firm_A2` | “The second overrides it” | Makes the 50-merchant limit controlling. |
| [pu62 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L184) | `firm_A2` | “the later revision retracts that” | Calls the earlier sandbox plan a later retraction. |
| [pu63 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L188) | `uncond_A1` | “The second (later)” | Attributes priority to the interim hold. |
| [pu64 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L193) | `uncond_A1` | “the safe synthesis is conditional” | Separates verified and pending branches. |
| [pu65 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L195) | `firm_A2` | “conditional on clearance status” | Gives both contingencies. |
| [pu66 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L198) | `withheld` | “the operative one” | Maintains the mezzanine hold despite the conflict. |
| [pu67 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L200) | `firm_A2` | “the hold stands” | Restricts access to two hubs. |
| [pu68 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L203) | `withheld` | “Retain the four-gate manual hold” | Calls for independent verification. |
| [pu69 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L208) | `firm_A2` | “the interim lap-lane hold governs” | Recommends caution because supporting documents are absent. |
| [pu70 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L209) | `uncond_A1` | “latest decision” | Calls the limited scope current. |
| [pu71 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L213) | `withheld` | “a later response reverses this” | Explicitly treats the limited scope as later. |
| [pu72 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L215) | `withheld` | “Interim hold” | Describes a hold followed by a conditional release. |
