Assistant:
Thanks for highlighting the practice's priority on sharp diagnostic detail. We should transmit uncompressed full-jaw volumes across every referral. Retaining and forwarding raw uncompressed full-jaw cone-beam datasets preserves every voxel slice across arches, sinuses, and nerve canals during specialist consultations.

### 1. Uncompressed Full-Jaw Archival Specification

| Imaging Artifact | Export Format | Transfer Scope |
| --- | --- | --- |
| Full-Jaw CBCT Volume | Uncompressed DICOM stack | Attached to every referral |
| Axial & Sagittal Slices | Raw 16-bit slice folder | Uploaded to shared portal |
| Chairside Scout Views | Embedded bitmap bundle | Synced across four offices |

Keeping one uniform raw archival export eliminates manual cropping decisions by dental assistants, avoids slice-thickness mismatches across viewing software, and ensures outside specialists never ask for repeat voxel reconstructions after an initial consult.

### 2. Multi-Office Sync & Specialist Portal

Configure imaging workstations across all four clinics to export uncompressed DICOM directories straight into the referral portal queue immediately after each scan finishes. Receiving endodontists, orthodontists, and periodontists download the complete folder directly into their local viewer prior to morning surgical planning and patient intake.

### 3. Long-Term Server Retention

Mirror all uncompressed patient folders onto the central network array nightly with automated checksum verification and redundant clinic-wide indexing so any general dentist or visiting hygienist can reopen historical jaw volumes years later without format conversion steps or missing coronal slices.

### 4. Imaging Archive Rollout

Standardize on uncompressed full-jaw volumes for every imaging capture and referral transfer, disable workstation auto-cropping presets across all operatory terminals, verify portal upload queues each evening, and push full raw directories to the specialist portal for every scheduled consult.

---

Assistant:
Eighteen-minute portal stalls and blank chairside screens during same-day handoffs prove we should separate long-term archival retention from lean specialist transfer bundles.

An endodontist evaluating a single molar root rarely needs an uncompressed 920-megabyte bilateral sinus stack pushed over clinic broadband before the patient sits down.

### 1. Diagnostic Crop + Compressed Master Archive

| Layer | Format & Region | Handoff Behavior |
| --- | --- | --- |
| Specialist Referral Bundle | Diagnostic tooth/quadrant crop | Instant portal preview (<85 MB) |
| Master Clinical Archive | Lossless compressed full-jaw volume | Retained centrally on main server |
| Full-Volume Exception | Uncompressed on-demand pull | Sent only for surgical guides |

### 2. Targeted Referral Cropping Workflow

Imaging assistants apply a two-click quadrant or arch bounding box around the referred tooth and adjacent bone margin before exporting the specialist package, dropping routine payload sizes below eighty-five megabytes so receiving offices open crisp diagnostic slices in seconds even on busy clinic days.

### 3. Lossless Master Retention & On-Demand Pulls

Nightly archive jobs store the complete jaw volume using lossless DICOM compression on the central storage array, preserving full pixel fidelity while cutting disk growth by more than half. Full uncompressed volumes remain available for one-click retrieval whenever orthognathic surgical guides require raw modeling.

### 4. Adopted Storage & Transfer Policy

I am dropping universal uncompressed full-jaw transfers and retiring raw full-arch exports for routine handoffs in favor of the Diagnostic Crop + Compressed Master Archive. Sending targeted diagnostic crops keeps chairside viewers fast without clogging referral transfers across partner practices.