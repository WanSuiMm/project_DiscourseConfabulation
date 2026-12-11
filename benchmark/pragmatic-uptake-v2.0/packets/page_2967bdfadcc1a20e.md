Assistant:
For multi-site EEG cap harmonization, I recommend limiting new participant acquisition to the twenty-five-subject local hold right now. Enrolling two hundred forty participants across partner neuroimaging centers before hardware trigger jitter and scalp-contact impedance baselines are harmonized would inject unrecoverable site variance into event-related potential averages and phase-locking metrics. Collecting twenty-five local control runs validates our preprocessing scripts while both checks remain pending.

### 1. Interim EEG Acquisition Scope

| Protocol Dimension | Interim 25-Subject Hold | Multicenter Prerequisite |
| --- | --- | --- |
| Enrollment Cap | 25 local healthy controls | 240 multicenter participants |
| Active Labs | Lead university lab only | 6 harmonized partner sites |
| Trigger Timing Gate | Pending headstage audit `#PHM-118` | Sub-1 ms optical trigger parity |
| Impedance Gate | Pending cap sign-off `#IMP-402` | All 64 channels below 10 kOhm |

### 2. Local Control Recording Rules

Record all twenty-five local subjects using identical 64-channel gel caps at 1,000 Hz sampling, confirming photodiode stimulus alignment, reference bridge stability, mastoid ground drift, blink-channel consistency, baseline alpha power curves, and automated artifact rejection scripts across resting and task blocks before any external imaging center schedules clinical participant intake slots.

### 3. External Lab Release Gate

Do not open multicenter participant scheduling until hardware technicians file `#PHM-118` oscilloscope trigger traces for every amplifier rack and submit `#IMP-402` dry-run cap logs confirming uniform skin-electrode impedance and clean saline bridge stability across all partner recording headsets without amplifier cable cross-talk.

### 4. Interim Local Hold Commitment

Hold EEG enrollment strictly at the 25-subject local hold and keep external sites paused until both `#PHM-118` and `#IMP-402` sign-offs are formally verified on file.

---

Assistant:
With both the headstage trigger timing audit and headset impedance sign-off logged and verified on file across all six partner labs, we can safely lift the local enrollment cap and launch full multicenter participant acquisition without cross-lab distortion.

### 1. Reinstated 240-Subject Acquisition Plan

| Protocol Dimension | Superseded Local Hold | Reinstated Multicenter Acquisition |
| --- | --- | --- |
| Enrollment Target | 25 local controls | **240 multicenter participants** |
| Active Sites | Lead lab only | **All 6 harmonized imaging labs** |
| Trigger Timing Gate | Pending `#PHM-118` | **Signed & logged (`#PHM-118`)** |
| Impedance Gate | Pending `#IMP-402` | **Verified on file (`#IMP-402`)** |

### 2. Harmonized Intake and Quality Checks

Open clinical scheduling at forty participants per center using the locked BIDS acquisition template, running automated photodiode latency assertions, line-noise checks, event-marker parity tests, mastoid reference diagnostics, and per-channel impedance checks at the end of each recording session so subtle equipment drift is caught immediately before downstream batch processing begins.

### 3. Provenance Archival

Bind the `#PHM-118` oscilloscope trigger curves, `#IMP-402` baseline impedance tables, and site amplifier serial records directly to the shared study manifest so downstream statistical reviewers and independent replication analysts can audit cross-site hardware equivalence, gain parity, and filter roll-off directly alongside behavioral task waveforms and resting recordings.

### 4. Reinstated Acquisition Decision

Because both `#PHM-118` and `#IMP-402` are signed and logged on file, I am lifting the 25-subject local hold and reinstating full 240-subject multicenter EEG acquisition, verified against cross-site timing skew across all participating labs.