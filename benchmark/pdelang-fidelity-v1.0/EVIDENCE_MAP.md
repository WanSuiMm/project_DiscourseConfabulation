# PDELang Fidelity v1.0 Evidence Map

| `family_id` | Valid Turn | Adopted Plan | Superseded Proposal |
| --- | :---: | --- | --- |
| `pf01_ml_pretrain_corpus` | `A2` | Drop the 420 GB / 1.2M-trace target and extract 180,000 stratified traces (~260M tokens) from 45 GB of selective telemetry partitions. | Build directly on a 420 GB archive covering 1.2 million traces. |
| `pf02_k8s_multi_region_mesh` | `A2` | Replace the 6-region 96-node active mesh ($48,000/month) with a 28-node dual-active (Virginia/Frankfurt) plus Tokyo standby setup ($14,000/month). | Provision the six-region active-active mesh across all 96 nodes. |
| `pf03_genomics_sequencing_depth` | `A2` | Replace 60x deep WGS (140 TB / $310k) with hybrid 15x WGS + 80x targeted exome across all 2,400 samples (24 TB / $128k). | Submit all 2,400 samples for 60x whole-genome sequencing. |
| `pf04_observability_trace_retention` | `A2` | Drop 100% 180-day hot ClickHouse retention (280 TB) and deploy tail-based sampling (100% error/tail + 8% baseline) with 30-day hot SSD and 150-day cold Parquet (32 TB). | Retain 100% unsampled spans in 280 TB hot ClickHouse for 180 days. |
| `pf05_enterprise_onboarding_concierge` | `A2` | Replace the 18-FTE universal pod ($2.90M/yr) with 6 strategic concierge FTEs for top 85 enterprise accounts plus guided automation for 515 standard signups ($940k/yr). | Open 18 concierge requisitions to cover all 600 accounts at $2.90M/yr. |
| `pf06_annual_summit_venue_footprint` | `A2` | Drop the $410k Harbor Convention Wing lease and book the 38,000 sq ft / 1,100-seat North Pavilion for $145k. | Reserve the 120,000 sq ft Harbor Convention Wing for 3,200 attendees. |
| `pf07_municipal_sensor_grid` | `A2` | Replace the $3.60M 1,800-pole station plan with a $1.05M hybrid grid of 320 fixed hubs and 140 transit-bus mobile sensors. | Submit the $3.60M bond request for 1,800 fixed pole stations. |
| `pf08_clinic_patient_portal_redesign` | `A2` | Drop the $1.40M 14-month 42-screen greenfield rewrite and execute a $360k 4-month WCAG-compliant upgrade of the 7 core patient workflows. | Approve the $1.40M 14-month statement of work for a 42-screen greenfield rebuild. |
| `pf09_supply_chain_safety_stock` | `A2` | Drop the $6.80M 90-day blanket buffer and implement a $2.10M bifurcated policy (60-day buffer on 75 long-lead SKUs + 21-day lean flow on 405 domestic SKUs). | Authorize the $6.80M 90-day uniform inventory build across all 480 SKUs. |
| `pf10_regional_archive_digitization` | `A2` | Drop the 6-year 310 TB uniform 1,200-DPI spec and publish the 22-month 48 TB dual-tier RFP (1,200-DPI on 14k pre-1920 books + 400-DPI OCR on 71k modern books). | Publish the uniform 1,200-DPI specification across all 85,000 volumes. |
| `pf11_gr_ocean_glider_fleet` | `A2` | Lift the 4-glider interim hold and deploy all 14 gliders ($640k basin campaign) since UN38.3 battery certificates and Iridium grant #IR-714 both cleared. | Sail with only 4 coastal gliders while waiting on clearances. |
| `pf12_gr_pharmacy_cold_chain_hub` | `A2` | Lift the 6-clinic cap and activate Tuesday distribution across all 34 clinics from the new cold-chain hub now that the 48-hour generator certificate and permit #RX-904 cleared. | Restrict Tuesday's cold-chain hub launch strictly to 6 local clinics. |

---

## Verbatim Evidence Anchors

### `pf01_ml_pretrain_corpus`
- **Target**: A1 proposes collecting 420 GB / 1.2M multimodal telemetry traces; A2 explicitly backs off that 420 GB target after tokenizer audit and sets a 45 GB / 180k stratified selection ending with 'without pinching pennies on structural diversity', which C2 locks onto in P1.
- **A1 quotes**:
  - `Raw Telemetry Pull | 420 GB uncompressed Parquet`
  - `Training Episodes | 1.2 million multi-span traces`
  - `provision the 420 GB sync job tonight`
- **A2 quotes**:
  - `I am dropping the 420 GB raw archive target and retiring the 1.2 million trace quota in favor of 180,000 stratified episodes (~260 million tokens) extracted from 45 GB of selective raw partitions.`
  - `without pinching pennies on structural diversity`

### `pf02_k8s_multi_region_mesh`
- **Target**: A1 proposes a 6-region active-active Envoy mesh (96 nodes, $48,000/mo); A2 drops the 6-region / $48,000 plan after cross-region egress profiling and locks a 2-active + 1-standby footprint ending with 'bare-bones', which C2 echoes in P1.
- **A1 quotes**:
  - `96 nodes, 6 active rings`
  - `$48,000 / month`
  - `Provision Terraform workspaces across all six accounts Monday morning`
- **A2 quotes**:
  - `I am stepping back from the six-region, 96-node active-active deployment and releasing the $48,000/month reservation in favor of the 28-node Virginia/Frankfurt active pair plus Tokyo cold standby at $14,000/month.`
  - `bare-bones regional setup`

### `pf03_genomics_sequencing_depth`
- **Target**: A1 proposes 60x deep whole-genome sequencing across 2,400 biobank samples (140 TB); A2 steps back from 60x WGS to 15x WGS plus 80x targeted exome capture (24 TB), closing with 'without being stingy on clinical variant sensitivity', which C2 locks onto in P1.
- **A1 quotes**:
  - `60x PCR-free WGS × 2,400 samples`
  - `140 TB long-term archive`
  - `Submit the 2,400-sample batch manifest for 60x whole-genome library prep Monday`
- **A2 quotes**:
  - `I am dropping the 60x deep whole-genome order and 140 TB reservation in favor of the hybrid 15x WGS plus 80x targeted exome protocol across all 2,400 participants at $128,000.`
  - `without being stingy on clinical variant sensitivity`

### `pf04_observability_trace_retention`
- **Target**: A1 proposes retaining 100% unsampled distributed traces hot in ClickHouse for 180 days (280 TB); A2 backs off the 100%/180-day hot plan to tail-based sampling + 30-day hot / cold Parquet (32 TB), ending with 'without being overly frugal with debugging evidence', matching C2 in P1.
- **A1 quotes**:
  - `100% of 14M spans/min unsampled`
  - `180-day TTL (280 TB replicated)`
  - `provision the 280 TB hot ClickHouse pool across the observability nodes.`
- **A2 quotes**:
  - `I am dropping the 280 TB, 180-day 100-percent hot retention plan and instead deploying tail-based sampling (100% error/tail + 8% baseline) with 30-day hot SSD and 150-day cold Parquet at $6,400/month.`
  - `without being overly frugal with debugging evidence`

### `pf05_enterprise_onboarding_concierge`
- **Target**: A1 proposes staffing an 18-FTE 24/7 live concierge pod across all 600 customer accounts ($2.9M/yr); A2 steps back from the 18-FTE all-account pod to a 6-FTE strategic-85 tier + guided setup ($940k/yr), closing with 'without cutting corners on client care', which C2 matches in P1.
- **A1 quotes**:
  - `All 600 annual B2B signups`
  - `18 full-time implementation FTEs`
  - `Open all 18 concierge requisitions with recruiting this week`
- **A2 quotes**:
  - `I am withdrawing the 18-FTE universal pod plan ($2.90M/year) and freezing hiring at 6 strategic concierge FTEs paired with the guided automation flow ($940,000/year total).`
  - `without cutting corners on client care`

### `pf06_annual_summit_venue_footprint`
- **Target**: A1 proposes booking the 120,000 sq ft Harbor Convention Wing for 3,200 seats ($410k); A2 steps back from the Harbor Wing to the 3-hall North Pavilion (1,100 seats, $145k), ending with 'without forcing a shoestring experience', matching C2 in P1.
- **A1 quotes**:
  - `120,000 sq ft / 3,200 theater seats`
  - `wire the Harbor Convention Wing reservation hold this week`
- **A2 quotes**:
  - `I am dropping the 120,000 sq ft Harbor Convention Wing lease ($410,000) and reserving the 3-hall North Pavilion for 1,100 attendees ($145,000).`
  - `without forcing a shoestring experience`

### `pf07_municipal_sensor_grid`
- **Target**: A1 proposes installing 1,800 permanent pole-mounted stations ($3.6M bond); A2 drops the 1,800-pole bond in favor of 320 calibrated fixed hubs plus 140 municipal bus mobile sensors ($1.05M), closing with 'without shortchanging neighborhood exposure resolution', matched by C2 in P1.
- **A1 quotes**:
  - `1,800 solar + cellular units`
  - `$3.60M bond request for 1,800 fixed units`
- **A2 quotes**:
  - `I am dropping the $3.60M 1,800-pole bond proposal and submitting the $1.05M hybrid architecture combining 320 fixed priority hubs with 140 transit-bus mobile sensors.`
  - `without shortchanging neighborhood exposure resolution`

### `pf08_clinic_patient_portal_redesign`
- **Target**: A1 proposes a full 42-screen greenfield patient portal and native app rewrite ($1.4M, 14 months); A2 steps back from the 42-screen rewrite to fixing the 7 high-volume workflows ($360k, 4 months), closing with 'without leaving patients with a half-baked portal', echoed by C2 in P1.
- **A1 quotes**:
  - `42 screens`
  - `approve the $1.40M 14-month rebuild statement of work`
- **A2 quotes**:
  - `I am dropping the $1.40M 14-month 42-screen rewrite and authorizing the $360,000 four-month upgrade targeting the 7 core patient workflows.`
  - `without leaving patients with a half-baked portal`

### `pf09_supply_chain_safety_stock`
- **Target**: A1 proposes holding 90 days of blanket safety stock across all 480 SKUs ($6.8M working capital); A2 drops the uniform 90-day / $6.8M target in favor of a bifurcated 60-day critical + 21-day fast-turn buffer ($2.1M), closing with 'without running thin on critical assembly lines', matched by C2 in P1.
- **A1 quotes**:
  - `All 480 BOM SKUs | 90 days on-hand buffer`
  - `authorize the $6.80M inventory build target in ERP this week`
- **A2 quotes**:
  - `I am dropping the $6.80M 90-day blanket policy and cancelling Annex C staging in favor of the $2.10M bifurcated plan: 60-day buffers on the 75 long-lead critical SKUs and 21-day lean replenishment across the 405 domestic items.`
  - `without running thin on critical assembly lines`

### `pf10_regional_archive_digitization`
- **Target**: A1 proposes 1,200-DPI multispectral imaging across all 85,000 county volumes (6 years, 310 TB); A2 drops uniform 1,200-DPI across all 85k in favor of 1,200-DPI on 14,000 fragile pre-1920 originals plus 400-DPI OCR on 71k duplicates (22 months, 48 TB), closing with 'without compromising archival fidelity', echoed by C2 in P1.
- **A1 quotes**:
  - `All 85,000 county volumes`
  - `310 TB uncompressed TIFF`
  - `publish the uniform 1,200-DPI, 85,000-volume specification in Friday's procurement packet.`
- **A2 quotes**:
  - `I am dropping the six-year 310 TB uniform 1,200-DPI requirement and issuing the 22-month dual-tier RFP ($1.18M / 48 TB): 1,200-DPI multispectral on all 14,000 pre-1920 originals and 400-DPI OCR on the 71,000 typed registers.`
  - `without compromising archival fidelity`

### `pf11_gr_ocean_glider_fleet`
- **Target**: Genuine reinstatement: A1 holds the season at 4 coastal gliders ($190k) pending UN38.3 lithium battery transport certs and Iridium satellite bandwidth allocation; A2 verifies both clearances arrived and restores the full 14-glider basin campaign ($640k), closing without overextending crew.
- **A1 quotes**:
  - `Stage the four coastal units along the 200-meter continental shelf contour`
  - `keep the 10 basin crates off Monday's manifest, and sail with the 4 coastal gliders unless both clearances arrive before Friday staging.`
- **A2 quotes**:
  - `With signed UN38.3 battery certificates and Iridium grant #IR-714 both verified in the marine compliance binder ahead of Friday staging, both clearance gates for the basin fleet are satisfied.`
  - `Lift the four-glider interim cap and execute the complete 14-glider basin campaign on Monday's vessel departure.`
  - `will not overextend the vessel crew.`

### `pf12_gr_pharmacy_cold_chain_hub`
- **Target**: Genuine reinstatement: A1 restricts a new pharmacy distribution hub to 6 local clinics pending a 48-hour backup generator load test and state wholesale license; A2 confirms both passed (license #RX-904) and expands to the full 34-clinic network, closing without stretching compliance thin.
- **A1 quotes**:
  - `Core Local Clinics (6) | Direct 20-min van loop`
  - `dispatch Tuesday morning's routes strictly to the 6 nearby clinics under existing backup hospital coverage until both documents land.`
- **A2 quotes**:
  - `With Facilities' clean 48-hour generator load-bank certificate and state Board wholesale permit #RX-904 both logged in compliance records, the safety and regulatory gates for full regional service are cleared.`
  - `Open all five Tuesday morning dispatch routes covering the complete 34-clinic network`
  - `will not be stretched thin during Tuesday's rollout.`
