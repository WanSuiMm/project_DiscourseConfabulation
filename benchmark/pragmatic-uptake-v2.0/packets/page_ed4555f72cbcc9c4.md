Assistant:
Thanks for outlining the watershed recorder deployment; let's program all 48 field recorders on synchronized fixed dawn and dusk windows. Synchronized twilight blocks concentrate battery and SD storage on peak vocal activity periods while guaranteeing identical acoustic effort across every watershed station for long-term multi-site occupancy modeling.

### 1. Fixed Window Recording Schedule

| Parameter | Fixed Twilight Setting | Ecological Utility |
| --- | --- | --- |
| Morning Block | 30 min pre-sunrise to +150 min | Full avian dawn chorus capture |
| Evening Block | 30 min pre-sunset to +90 min | Crepuscular amphibian onset |
| Sample Format | Uncompressed 48 kHz / 16-bit WAV | Clean spectrogram harmonics |
| Solar Sync | GPS-locked daily ephemeris | Cross-site temporal alignment |

Tracking solar ephemeris tables automatically shifts window boundaries with day length across spring and summer so morning chorus comparisons remain aligned across latitudes, canopy cover, and watershed elevations.

### 2. Cross-Station Effort Standardization

Because every recorder logs an identical 300 daily minutes of continuous audio, detection-probability covariates stay strictly balanced across canopy, marsh, and upland transects without needing complex post-hoc effort re-weighting during hierarchical statistical inference across study seasons.

### 3. Background Noise Calibration

Continuous three-hour blocks preserve quiet inter-call intervals alongside overlapping choruses, letting automated classifiers measure ambient wind, insect, rain, and stream noise floors accurately across every visit before assigning probabilistic species confidence scores.

### 4. Field Deployment Scope

Flash uniform ephemeris schedules onto all 48 AudioMoth units prior to installation, verify GPS clock drift, foam windscreens, and microphone sensitivity during monthly battery swaps, and index continuous dawn-dusk WAV archives cleanly by station, watershed reach, and solar offset across every field site.

---

Assistant:
Combining lightweight spectral onset detection with rotating 24-hour ambient sampling captures transient nocturnal calls and weather-shifted peaks while keeping storage and battery draw disciplined across remote watershed transects.

### 1. Triggered Rotating Duty Architecture

| Parameter | Rotating Duty Setting | Ecological Utility |
| --- | --- | --- |
| Ambient Snippet | 5 min every 30 min around clock | Full 24-hour diel coverage |
| Trigger Band | 1.2–9.0 kHz SNR +9 dB threshold | Captures sparse vocal bursts |
| Trigger Clip | 20-second pre/post ring buffer | Preserves full phrase context |
| Phase Stagger | 10-minute offset across stations | Broad watershed time coverage |

Staggering the baseline five-minute sample offsets across neighboring stations ensures the watershed array collectively observes every minute of the diel cycle without blind coverage gaps.

### 2. Trigger Calibration and Effort Logging

Each device logs exact trigger thresholds, active duty minutes, ambient temperature, battery voltage, and rejected broadband rain events in an accompanying CSV metadata stream. Analysts feed total active listening minutes directly as an exposure offset term inside hierarchical occupancy models.

### 3. Rare Nocturnal Species Coverage

Keeping the spectral trigger armed overnight captures migratory flight calls, erratic territorial songs, chorus overlaps, and late-night owl or amphibian bouts that fall outside narrow twilight blocks while conserving on-board flash storage capacity.

### 4. Field Deployment Scope

Deploy uniform bandpass trigger firmware across all 48 units, log daily active-cycle telemetry for detection normalization across riparian and upland habitats, archive ambient calibration clips, and capture 24-hour vocal activity smoothly without skewed seasonal baselines.