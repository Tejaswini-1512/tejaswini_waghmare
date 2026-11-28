# Engineering Decisions & Technical Review
**Ridgeline Weather Network - Data Quality & Station Assessment**  
**Author:** Tejaswini Waghmare  
**Role:** AI Research Engineer Intern Assignment | Aeron Systems  

---

### 01 The Visit
**Recommendation:** The volunteer technician should visit **Station S07 (Riverbend Farm)**.

#### Why Station S07 and Not the Second-Best Option?
On March 26, 2025, a volunteer replaced the cracked anemometer cups at S07 with a spare unit from the storage cupboard (*"different brand, plugs into the same port. Spinning fine."*). Immediately following this swap at 15:40 UTC, recorded wind speeds collapsed by a factor of approximately **3.6x** relative to all network peer stations. 

The new sensor uses a different pulse-to-speed transfer function (almost certainly reporting pulses calibrated in meters per second, which the logger firmware records directly as kilometers per hour, where $1\text{ m/s} = 3.6\text{ km/h}$). This is an **active, continuous physical hardware defect**. Every ten minutes, S07 logs invalid wind data.

In comparison, consider the other candidates:
* **Station S06 (South Hills Fire Station - Second-Best Candidate):** The logger clock was set to local Mountain Daylight Time (MDT, UTC-6) instead of UTC following a battery swap on March 24. While this affects all channels, **no physical data is lost or corrupted**. The timestamps are simply offset by exactly -6 hours. A software script can shift the timestamps forward by 6 hours and resolve the 36 duplicate records in minutes without driving to the site.
* **Station S02 (North Mesa School):** The pressure board swap on March 21 introduced a constant +7.0 hPa offset. Because the transducer baseline is stable, subtracting 7.0 hPa in software fully restores the barometric record.
* **Station S05 (Eastside Rec Centre):** The 20.4 km latitude error ($39.5700^\circ$ vs actual $39.7540^\circ$) is an install-sheet clerical typo that can be edited in the station register. Its relative humidity sensor suffered condensation lockup from March 7–10, but the moisture evaporated naturally, and the sensor returned to tracking ambient humidity.
* **Station S04 (Foothills Community Garden):** The funnel obstruction was already cleared by a volunteer on April 2, and the post-painting thermal bias (+1.1°C) is a local siting effect, not a hardware failure.

**Station S07 is the only station with an undocumented physical sensor on the mast.** Without identifying the replacement model or measuring its transfer function, S07’s spring wind record cannot be scientifically recovered.

#### What Exactly Should the Technician Do During the One-Hour Visit?
The technician has 60 minutes on site. Time must be budgeted strictly:

* **What to Check First (Minutes 0–10):** Climb the mast and inspect the replacement anemometer housing. Read and record the exact manufacturer, model number, part number, and pulse-per-revolution specification. Inspect the connector plug to verify pin alignment and environmental weatherproofing.
* **Mechanical & Alignment Check (Minutes 10–20):** Check that the anemometer mounting arm is level. Spin the cups by hand to verify smooth rotation, zero bearing friction, and no physical binding. Check the wind vane orientation against a magnetic compass.
* **Side-by-Side Calibration Run (Minutes 20–40):** Mount a calibrated handheld digital anemometer on an auxiliary boom adjacent to the station anemometer at the same height. Record simultaneous 1-minute average wind speeds across ten sample intervals to empirically measure the true pulse-to-speed conversion ratio.
* **Logger Reconfiguration or Sensor Swap (Minutes 40–55):** 
  * *Option A:* If the replacement unit is a known model, access the data logger setup menu and update the anemometer pulse multiplier parameter to match the new sensor.
  * *Option B (Preferred):* If the spare is unbranded or non-linear, replace it with a network-standard, factory-calibrated cup assembly from central inventory.
* **Verification & Departure (Minutes 55–60):** Trigger a manual sample and cellular transmission; confirm on the logger display that wind speed matches ambient conditions. Ensure the status LED blinks normally. Perform a quick visual inspection of the solar panel and rain funnel before leaving.

---

### 02 Your Least Certain Call
**The Decision:** Flagging Station S04’s daytime air temperature as a siting radiative heating bias (`keep`, qualified) from March 15 to April 11, 2025.

#### Evidence Supporting the Flag (Siting / Paint Artifact):
1. **Direct Maintenance Log Link:** On March 15, 2025, the log notes: *"Garden committee repainted the fence and the post the shield is on. Looks great, nice and white."*
2. **Selective Daytime Warming:** Comparing S04’s temperature to its nearest neighbors (S02 and S03), daytime temperatures (when solar irradiance $\text{GHI} > 250\text{ W/m}^2$) diverged upward by an average of **+1.14°C**, with afternoon maximums spiking up to **+3.5°C to +3.8°C** higher on clear, sunny days in late March and early April.
3. **Unchanged Nighttime Baseline:** At nighttime ($\text{GHI} = 0$), the temperature difference between S04 and S02 remained completely unchanged (+0.71°C before March 15 vs +0.76°C after March 15, a shift of only 0.05°C). Because the warming occurs exclusively when sunlight is present, it points directly to increased diffuse solar reflection (high albedo) from the fresh white paint into the passive radiation shield.

#### Evidence Against the Flag (Legitimate Microclimate Warming):
1. **Microclimate Siting:** Foothills Community Garden is a sheltered agricultural plot surrounded by soil, raised garden beds, and dark organic mulch. In late March and April, bare garden soil warms significantly faster during sunny spring afternoons than schoolyards (S02) or shaded library lawns (S03).
2. **Smooth, Physical Behavior:** The diurnal curve is completely smooth and continuous. There are no electrical steps, clipped values, or missing readings. The sensor is accurately reporting the real air temperature inside its immediate local envelope.
3. **Radiation Shield Design:** Multi-plate passive radiation shields are designed to prevent indirect reflection from entering the sensor chamber. Claiming a +3°C heating effect purely from a wooden post requires unusually close proximity.

#### The Single Piece of Information That Would Settle It:
**A clear photograph or physical measurement showing the mounting geometry and standoff distance between the radiation shield and the painted wooden fence/post.**

* If the radiation shield is mounted directly onto the wide face of the white wooden post (standoff distance $< 15\text{ cm}$), reflected solar radiation and the thermal boundary layer of heated air rising along the painted wood will directly penetrate the shield, confirming that the temperature rise is a **siting artifact**.
* If the shield is mounted on a metal standoff arm extending $> 1.0\text{ meter}$ outward into the garden away from the fence, the sensor is adequately isolated from surface reflections, confirming that the temperature rise is a **genuine local microclimate**.

---

### 03 Where the AI Was Wrong

#### Example 1: The Mountain Daylight Time (MDT) vs Standard Time (MST) Assumption
* **The AI’s Plausible Suggestion:** During the analysis of Station S06’s clock desynchronization after the battery replacement on March 24, an AI coding assistant suggested:
  > *"Colorado is in the Mountain Time Zone, which is UTC-7 (Mountain Standard Time). The logger clock rebooted and reverted to local time, so you should add 7 hours to all timestamps from March 24 onwards to restore UTC."*
* **Why It Was Wrong and How It Was Caught:**  
  The AI overlooked Daylight Saving Time. In the United States, clocks spring forward to Daylight Saving Time on the second Sunday of March. In 2025, that transition occurred on **Sunday, March 9, 2025**. The battery replacement at S06 took place on **March 24, 2025**—two weeks *after* Daylight Saving Time began. The local time in Colorado was **Mountain Daylight Time (MDT, UTC-6)**, not MST.
  
  To verify this empirically, we parsed the raw NMEA `$GPRMC` sentences from `gps/S06.nmea`. By calculating the exact difference between the logger timestamp and the GPS satellite UTC timestamp (`logger_dt - gps_dt`), the measured offset was precisely **-21,600 seconds (-6.0 hours)**. Had we followed the AI’s suggestion of adding 7 hours, all S06 observations would have been shifted 1 hour into the future, desynchronizing the solar radiation curve relative to astronomical solar noon.

#### Example 2: The Wind Speed Scaling Ratio Guess
* **The AI’s Plausible Suggestion:** When analyzing S07’s wind speed drop following the anemometer replacement on March 26, an AI assistant noted:
  > *"The replacement anemometer was likely calibrated in miles per hour (mph) while the logger software expected kilometers per hour (km/h). To correct the wind speed, multiply all values after March 26 by 1.609 (1 mph = 1.609 km/h)."*
* **Why It Was Wrong and How It Was Caught:**  
  The AI guessed a common unit conversion without calculating the empirical ratio from the dataset. We calculated the median wind speed ratio between S07 and its peer stations (S03, S02, S05, S08) before and after the swap.
  
  Prior to March 26, the median ratio of S07 to S03 was **1.21**. After the swap on March 26, the ratio dropped to **0.33**. The ratio of ratios was $1.206 / 0.327 \approx \mathbf{3.69}$ (and vs S02 was $\mathbf{3.74}$). This ratio matches the conversion factor between **meters per second (m/s)** and **kilometers per hour (km/h)** ($1\text{ m/s} = 3.6\text{ km/h}$). The volunteer had plugged in an anemometer configured for pulses per m/s into a logger expecting pulses per km/h. Multiplying by the AI's suggested factor of 1.609 would have left the wind speeds under-reported by more than half.

---

### 04 Next Year (Scaling to 500 Stations Unattended)

To operate an unattended quality checker across 500 weather stations where human inspection of every flag is impossible, the architecture must transition from manual review to automated, tiered triage.

#### Architectural & Algorithmic Changes
1. **Incremental Streaming Pipeline:** Replace whole-dataset in-memory batch processing with an event-driven or hourly micro-batch pipeline using vectorized engines (DuckDB or Polars). Stations should be evaluated against rolling 14-day reference baselines.
2. **Spatial-Temporal Kriging & Consensus Voting:** Rather than rigid network-wide thresholds, evaluate each station dynamically against its $k$-nearest geographic and elevation neighbors using inverse-distance-weighted spatial consensus. As demonstrated in our pressure checker, require a **majority-voting consensus** across pairwise station differences before flagging a calibration step. This prevents a single failing sensor from generating false alarms across its neighbors.
3. **Structured Digital Maintenance Ticketing:** Eliminate free-text notebook logs. Equip volunteers with a simple mobile web form where maintenance actions (sensor swaps, battery replacements) require scanning the barcode or QR code on the replacement part. This automatically logs the model number, installation timestamp, and factory calibration multiplier into the central database.

#### Alert Prioritization Framework
Alerts must be partitioned into three strict severity tiers:
* **Tier 1: Critical Field Alerts (Immediate Human Dispatch):** Complete communication loss $> 48\text{ hours}$, physical sensor open/short circuit loops, or active sensor scale failures (e.g., S07 wind collapse).
* **Tier 2: Automated Software Corrections (Silent Desk Resolution):** Uniform calibration steps (e.g., S02 pressure offset) and clock synchronization shifts (e.g., S06 MDT shift). The system automatically computes the correction offset, applies it to a provisional QA data view, and queues it for one-click human confirmation.
* **Tier 3: Informational / Siting Qualifications (Logged for Climate Summary):** Siting albedo biases (S04 fence painting) and localized extreme mountain weather (S01 alpine snowstorms). Automatically flagged in metadata without triggering field alerts.

#### What to Drop
* **Drop Unattended Single-Station Anomaly Rules:** Global range checks (e.g. flagging temperature $< -15^\circ\text{C}$) generate excessive false alarms during genuine winter storms. All threshold checks must be spatial-differential.
* **Drop Full Historical Re-processing:** Run incremental anomaly detection over sliding 72-hour windows to ensure sub-second execution per station.

#### What to REFUSE to Automate
1. **Never Automate Destructive Overwrites of Raw Sensor Data:** The raw historical telemetry archive must remain completely immutable. All quality flags, offset corrections, and exclusions must be stored as metadata layers or transformed analytical views with full cryptographic audit logging.
2. **Never Automate Autonomous Field Technician Dispatch:** Automated dispatch algorithms can misinterpret widespread severe weather (e.g. regional blizzards, chinook windstorms, or severe hail) as multiple sensor failures, wasting volunteer time and funding. A human coordinator must review and approve field dispatches.
3. **Never Automate Synthetic Backfilling of Non-Linear Physical Failures:** Software should never invent synthetic replacement values for clogged rain gauges or contaminated humidity sensors. If an instrument is blocked, the record must be explicitly flagged as missing or degraded to preserve scientific integrity.

---

### 05 By Hand (Station S04 Solar Noon Calculation)

#### Objective
Calculate approximately at what UTC time the sun reaches its highest position (solar noon) at **Station S04 (Foothills Community Garden)** on **20 March 2025**.

#### Given Parameters
* **Station Coordinates:** Latitude $\phi = +39.7540^\circ\text{ N}$, Longitude $\lambda = -105.1460^\circ$ ($105.1460^\circ\text{ W}$).
* **Date:** 20 March 2025 (Vernal Equinox, Day of Year $N = 79$).

---

#### Step 1: Calculate Local Mean Solar Noon (Longitude Time Offset)
The Earth rotates $360^\circ$ in 24 hours (1440 minutes), which corresponds to:
$$\frac{1440\text{ minutes}}{360^\circ} = 4\text{ minutes per degree of longitude}\quad (15^\circ\text{ per hour})$$

Station S04 is located $105.1460^\circ$ West of the Prime Meridian ($0^\circ$ longitude, UTC reference).  
The time required for the sun to travel from the Prime Meridian to S04 is:
$$\Delta t_\text{long} = 105.1460^\circ \times 4\text{ minutes/degree} = 420.584\text{ minutes}$$

Convert $420.584\text{ minutes}$ into hours, minutes, and seconds:
$$420.584\text{ minutes} = 7\text{ hours} + (0.584 \times 60)\text{ minutes} = 7\text{ hours, } 35.04\text{ seconds}$$

Because the station is West of the Prime Meridian, Local Mean Solar Noon occurs after 12:00:00 UTC:
$$\text{Local Mean Noon (UTC)} = 12:00:00\text{ UTC} + 07:00:35 = \mathbf{19:00:35\text{ UTC}}\quad (\approx 19:01\text{ UTC})$$

---

#### Step 2: Apply the Equation of Time (EoT) Adjustment
Mean solar time assumes Earth's orbit is a perfect circle with constant speed. Due to Earth's orbital eccentricity ($e \approx 0.0167$) and the $23.44^\circ$ tilt of Earth's axis (obliquity of the ecliptic), true solar noon deviates from mean solar noon by the **Equation of Time ($\text{EoT}$)**.

On **March 20 (day $N = 79$)**, Earth is near the vernal equinox. The Equation of Time on this date is approximately:
$$\text{EoT} \approx \mathbf{-7.5\text{ minutes}}\quad (\text{or } -7\text{ minutes, } 30\text{ seconds})$$

True solar noon relates to mean solar noon by:
$$\text{True Solar Noon} = \text{Mean Solar Noon} - \text{EoT}$$

Because $\text{EoT}$ is negative (the apparent sun lags behind mean time):
$$\text{True Solar Noon (UTC)} = 19:00:35 - (-00:07:30) = \mathbf{19:08:05\text{ UTC}}\quad (\approx \mathbf{19:08\text{ UTC}})$$

*(In local Colorado Mountain Daylight Time, $\text{MDT} = \text{UTC} - 6\text{ hours}$, this corresponds to **13:08 MDT**).*

---

#### Step 3: Why This Calculation is Useful Here
1. **Clock Synchronization & Timezone Verification:**  
   On cloudless days, measured Global Horizontal Irradiance (GHI) follows a symmetrical bell-shaped curve that peaks exactly at true solar noon. At S04, observed peak GHI occurs around **19:10–19:40 UTC** (matching astronomical solar noon within logging interval resolution). Conversely, if a station’s GHI curve peaks at 13:08 UTC (shifted by 6 hours, as observed at Station S06 after its battery swap!), this manual calculation immediately proves that the data logger clock was erroneously set to local Mountain Time rather than UTC.
2. **Detecting Physical Obstructions and Sensor Tilting:**  
   If peak solar radiation consistently occurs 1 to 2 hours before or after 19:08 UTC, the pyranometer is either physically tilted or partially shaded by nearby trees, garden trellises, or buildings during morning or afternoon hours.
3. **Validating Optical Sensor Calibration:**  
   On the equinox, the solar declination is approximately $0^\circ$. The solar elevation angle at solar noon is:
   $$\alpha = 90^\circ - \text{Latitude} = 90^\circ - 39.75^\circ = 50.25^\circ$$
   The theoretical clear-sky irradiance is approximately $I_\text{clear} \approx 1050 \times \sin(50.25^\circ) \approx 807\text{ W/m}^2$. On March 20, S04 recorded a clear-sky peak of **$830\text{ W/m}^2$** at 19:40 UTC, confirming that the pyranometer optics are clean and properly calibrated.
