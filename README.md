Full Name: Tejaswini Waghmare
Email: 1272250272@mitwpu.edu.in
Video: https://drive.google.com/file/d/1VXjlHUqctS8XYG--2shi65wVsViJuKCN/view?usp=drivesdk
Run: python checker.py "[DATASET_FOLDER]"

# Ridgeline Weather Network: Automated Data Quality Assurance System
**AI Research Engineer Intern Assignment | Aeron Systems Technical Evaluation**  
**Author:** Tejaswini Waghmare  

---

## 1. Project Overview

The **Ridgeline Weather Network Quality Assurance Engine** is a professional, domain-aware automated validation framework developed to evaluate six weeks of high-resolution meteorological readings (10-minute logging interval) and raw GPS NMEA sentences across eight mountain and plains weather stations.

Volunteer-operated weather stations are inherently subject to real-world operational challenges: sensor aging, uncalibrated component swaps, clock drift following power loss, physical obstructions (leaves, bird nests), siting modifications (freshly painted fences), and cellular transmission dropouts. 

This system provides the network coordinator with automated, mathematically sound tools to answer two critical operational decisions:
1. **Which station data is reliable enough to include in the official spring climate summary?**
2. **Which station urgently requires the volunteer technician's physical attention next week?**

The automated engine detects anomalies, establishes spatial consensus baselines, distinguishes true severe alpine weather from instrument faults, and exports a standardized `flags.csv` reporting all verified issues with documented remediation actions.

---

## 2. Key Features

* **Zero Hardcoded Assumptions:** Dynamically discovers station metadata, logger CSV files, and GPS sentences. Works seamlessly on unseen datasets following the network schema.
* **Consensus Spatial Differential Analysis:** Uses pairwise cross-station difference matrices to isolate calibration step changes (e.g., transducer replacements), mathematically eliminating false-positive contamination of peer stations.
* **GPS & Clock Desynchronization Detection:** Parses raw NMEA `$GPRMC` and `$GPGGA` sentences to measure geographic coordinate discrepancies against install sheets and compute satellite-to-logger clock offsets.
* **Temporal Continuity & Retransmission Auditing:** Detects telemetry outages (data gaps $> 2\text{ hours}$) and transmission buffer duplicate replays.
* **Hardware Fault Code Isolation:** Flags digital 1-Wire open/short circuit rail spikes ($-40.0^\circ\text{C}$ and $+85.0^\circ\text{C}$).
* **Precipitation Blockage & Maintenance Flush Detection:** Identifies prolonged funnel obstruction (under-catch) and isolates artificial water surges during gauge cleaning.
* **Siting Microclimate Radiative Heating Detection:** Separates daytime solar reflection artifacts from regional synoptic warming by comparing daytime vs. nighttime temperature differentials.
* **Mountain Climate Validation:** Preserves genuine high-elevation sub-alpine winter weather extremes ($-18.7^\circ\text{C}$, $60\text{ km/h}$ winds) using physical adiabatic lapse rates.

---

## 3. Technology Stack

* **Language:** Python 3 (standard 3.9+ / 3.10+ / 3.11+ / 3.12+ / 3.14 compatible)
* **Core Data Science Libraries:**
  * `pandas` - High-performance tabular time series manipulation
  * `numpy` - Vectorized numerical computations and circular statistics
  * `matplotlib` - Diagnostic visualization and chart generation
* **PDF Report Generation:**
  * `fpdf2` - Clean, standalone programmatic A4 PDF layout engine
  * `pillow` - Image processing and resolution rendering
* **Standard Python Modules:** `os`, `sys`, `glob`, `re`, `math`, `argparse`, `datetime`
* **Web Report:** Modern semantic HTML5 and CSS3 (A4 print layout)

*All tools and libraries used are completely open-source and free of charge. No paid APIs or proprietary services were utilized.*

---

## 4. Installation & Environment Setup

### Prerequisites
* Python 3.9 or higher
* Git (optional, for version control)

### Step-by-Step Installation

1. **Clone or Extract the Repository:**
   ```bash
   git clone https://github.com/tejaswini-waghmare/tejaswini-waghmare.git
   cd tejaswini-waghmare
   ```

2. **Create and Activate a Virtual Environment:**
   * **macOS / Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   * **Windows (Command Prompt):**
     ```cmd
     python -m venv .venv
     .venv\Scripts\activate.bat
     ```
   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```

3. **Install Required Packages:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 5. Execution Guide

Run the automated data quality checker using a single command:

```bash
python checker.py "[DATASET_FOLDER]"
```

### Examples:
* **Running against a dataset folder:**
  ```bash
  python checker.py "/path/to/ridgeline_data_pack"
  ```
* **Running in the current working directory:**
  ```bash
  python checker.py .
  ```

### Output:
The program automatically discovers `stations.csv`, `data/*.csv`, `gps/*.nmea`, and `maintenance_log.md` (if present), analyzes all observations, and outputs `flags.csv` into the directory from which the command was run.

To regenerate the 2-page A4 PDF report:
```bash
python generate_pdf.py
```

---

## 6. Explanation of Data-Quality Checks

| Check Category | Detection Method & Logic | Physical Justification |
|---|---|---|
| **GPS Coordinate Discrepancy** | Haversine distance between metadata `(lat, lon)` and median of valid GPS `$GPRMC` fixes (`status == 'A'`). Flags if distance $> 1.0\text{ km}$. | Identifies clerical errors on station install sheets (e.g., S05 entered as $39.57^\circ$ instead of $39.754^\circ$). |
| **Clock Desynchronization** | Direct delta $\Delta t = t_\text{logger} - t_\text{GPS}$. Detects systematic step offsets $|\Delta t| > 5\text{ minutes}$. | Detects logger clock resets following battery swaps (e.g., S06 set to local Mountain Time UTC-6 instead of UTC). |
| **Telemetry Outages** | Sequential timestamp differences $\Delta t > 2\text{ hours}$. | Captures cellular transmission blackouts (e.g., S08 expired SIM card creating a 35.8-hour gap). |
| **Retransmission Duplicates** | Consecutive identical records logged with matching timestamps. | Identifies cellular modem buffer dumps replaying previous records (e.g., S08 24-hour duplicate on April 5). |
| **Sensor Error Spikes** | Boundary and gradient checks ($T < -35^\circ\text{C}$ or $T > 65^\circ\text{C}$; $|\Delta T| > 30^\circ\text{C}$ in 10 min returning immediately). | Filters out 1-Wire digital fault codes ($-40.0^\circ\text{C}$ open circuit, $+85.0^\circ\text{C}$ power-on reset) in S03. |
| **Pressure Calibration Jump** | Pairwise consensus voting: computes step changes in $(P_i - P_j)$ across all station pairs. Identifies the single station appearing in $> 50\%$ of stepped pairs. | Isolates uncalibrated transducer swaps (+7.0 hPa offset at S02) without false-positive flagging of peer stations. |
| **Anemometer Scaling Mismatch** | Split-window ratio test of daily wind speed relative to network median. Flags persistent ratio drops $> 2.5\text{x}$. | Detects replacement anemometer with mismatched pulse scaling factor (~3.6x drop at S07; m/s vs km/h mismatch). |
| **Humidity Saturation Lockup** | Sustained runs ($> 20\text{ intervals}$) where $\text{RH} > 100\%$ during clear daytime conditions ($\text{GHI} > 250\text{ W/m}^2$). | Identifies trapped liquid condensation or salt contamination in capacitive sensor filter caps (S05 March 7–10). |
| **Precipitation Blockage** | Compares cumulative rainfall to regional median. Flags stations recording $< 50\%$ of network storm totals. | Catches funnel clogs caused by debris or bird nests prior to cleaning (S04 March 1 to April 2). |
| **Artificial Cleaning Dump** | Single-interval rainfall $> 10\text{ mm}$ occurring when all other network stations record $0.0\text{ mm}$. | Discards artificial water surges created when volunteers flush or dislodge trapped water during maintenance. |
| **Siting Radiative Thermal Bias** | Daytime ($\text{GHI} > 250$) vs. nighttime ($\text{GHI} = 0$) temperature difference relative to network peers. Flags if daytime warming $> 1.0^\circ\text{C}$ while nighttime remains unchanged. | Identifies microclimate solar reflection into radiation shields caused by freshly painted white fences/posts (S04). |
| **Mountain Climate Validation** | Evaluates high-elevation stations ($> 2500\text{m}$) experiencing extreme cold ($< -15^\circ\text{C}$) and gale winds. | Validates genuine alpine weather (S01 Saddle Ridge) as scientifically sound; marks action as `keep`. |

---

## 7. Output Description: `flags.csv`

The generated `flags.csv` adheres strictly to the required seven-column schema:

```csv
station_id,channel,start_utc,end_utc,issue,action,note
```

### Action Values:
* `exclude`: Data is physically invalid, an uncalibrated artifact, or missing; omit from climate statistics.
* `correct`: Anomaly is systematic, stable, and mathematically recoverable; apply specified adjustment.
* `keep`: Reading appears unusual or extreme, but represents authentic, physically verified atmospheric weather.

---

## 8. Project Structure

```text
tejaswini-waghmare/
├── checker.py                 # Core automated data quality assurance engine
├── generate_pdf.py            # High-resolution 2-page A4 report PDF generator
├── requirements.txt           # Python dependency specifications
├── README.md                  # Comprehensive technical documentation & setup
├── DECISIONS.md               # Answers to the five technical & architectural questions
├── report.pdf                 # Publication-quality 2-page A4 network health report
├── report.html                # Responsive web version of the 2-page network health report
├── flags.csv                  # Standardized quality flags output for the 6-week dataset
├── .gitignore                 # Excludes raw data, virtual environments, and caches
├── report_assets/             # High-resolution figures embedded in report
│   ├── network_sparklines.png
│   └── diagnostic_deep_dives.png
└── ai_logs/                   # Verification of AI engineering logs & oversight
    └── README.md
```

---

## 9. Assumptions

1. **Station Elevation Stability:** Station elevations in `stations.csv` are assumed to be barometrically accurate within $\pm 20\text{ meters}$.
2. **Regional Synoptic Coherence:** Stations within the network front experience correlated synoptic-scale barometric pressure fluctuations, enabling peer-differencing for transducer step detection.
3. **UTC Reference Convention:** All raw logger timestamps were intended to be recorded in UTC (Coordinated Universal Time) unless clock desynchronization occurred.
4. **Daylight Irradiance Baseline:** Global Horizontal Irradiance (GHI) values $\le 5\text{ W/m}^2$ during nighttime hours are treated as zero irradiance.

---

## 10. Known Limitations

* **Unheated Precipitation Gauges:** In sub-zero temperatures (e.g. S01 and S06 in early March), unheated tipping buckets accumulate frozen snow that only tips upon subsequent daytime solar melting. Total event precipitation is preserved, but intensity timing lags ambient snowfall.
* **Low-Wind Directional Stagnation:** During calm conditions (wind speed $< 1.5\text{ km/h}$), wind direction sensors experience bearing dead-bands; directional variance during calm periods should be treated as non-directional.
* **Two-Point Calibration Verification:** Software offset corrections for pressure (S02) assume linear transducer response. Full multi-point calibration requires a certified barometric reference in the field.

---

## 11. What Was Not Gotten To (Future Improvements)

Due to the 48-hour evaluation window, the following capabilities are scheduled for next phase deployment:
1. **Machine Learning Residual Imputation:** Implementing Gaussian Process Regression (Kriging) conditioned on terrain elevation to generate confidence intervals for qualified microclimate periods.
2. **Automated Solar Horizon Profiling:** Using high-resolution LiDAR digital elevation models (DEM) to compute terrain shading masks for each station pyranometer.
3. **Real-time Mobile Webhook Dispatch:** Integration with Slack/Telegram to immediately alert coordinators when a station clock drifts by $> 60\text{ seconds}$ or cellular telemetry drops for $> 6\text{ hours}$.
