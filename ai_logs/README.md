# AI Collaboration Logs & Engineering Session Transcripts
**Author:** Tejaswini Waghmare  
**Role:** AI Research Engineer Intern Assignment | Aeron Systems  

---

## Overview

In accordance with Aeron Systems' assignment guidelines, AI assistance was leveraged as an interactive pair-programming and analytical thought-partner throughout this project. This directory documents the session history, prompt evolutions, code scaffolding discussions, and—most importantly—the debugging dead ends and corrections where AI recommendations failed and had to be caught by domain-specific mathematical inspection.

---

## 1. Key AI Chat Sessions & Export Links

| Session ID | Tool / Model | Focus Area | Key Outcome / Dead End Caught | Export Link / PDF |
|---|---|---|---|---|
| **Session 01** | Gemini / ChatGPT | Initial Data Exploration & GPS Parsing | Verified NMEA RMC/GGA parsing logic. Successfully flagged S05 latitude mismatch (20.4 km error). | `[PLACEHOLDER_LINK_OR_PDF_SESSION_01]` |
| **Session 02** | Gemini / ChatGPT | Temporal Continuity & Retransmission | Debugged duplicate timestamps on S06 (clock rewind) vs S08 (exact duplicate 24h buffer replay). | `[PLACEHOLDER_LINK_OR_PDF_SESSION_02]` |
| **Session 03** | Gemini / ChatGPT | Timezone Offset Formulation (S06) | **AI ERROR #1:** AI suggested UTC-7 (MST) instead of UTC-6 (MDT). Caught by checking daylight saving calendar and GPS delta. | `[PLACEHOLDER_LINK_OR_PDF_SESSION_03]` |
| **Session 04** | Gemini / ChatGPT | Pressure Calibration Step Detection | Developed pairwise difference consensus voting algorithm to isolate S02 transducer swap. | `[PLACEHOLDER_LINK_OR_PDF_SESSION_04]` |
| **Session 05** | Gemini / ChatGPT | Anemometer Transfer Function (S07) | **AI ERROR #2:** AI guessed 1.609x (mph to km/h). Caught by empirical ratio calculation showing ~3.6x (m/s to km/h). | `[PLACEHOLDER_LINK_OR_PDF_SESSION_05]` |
| **Session 06** | Gemini / ChatGPT | Report Layout & FPDF2 Generation | Automated pixel-perfect 2-page A4 PDF rendering with embedded matplotlib vector sparklines. | `[PLACEHOLDER_LINK_OR_PDF_SESSION_06]` |

---

## 2. Documented Dead Ends & Critical AI Corrections

### Dead End 1: Daylight Saving Time Ignorance (Station S06)
* **Prompt to AI:** *"Station S06 battery died and was replaced on March 24. What timezone offset should be applied to convert Colorado local time to UTC?"*
* **AI Output:** *"Colorado is in the Mountain Time Zone, which is UTC-7 (Mountain Standard Time). Shift timestamps by +7 hours."*
* **The Reality Check:** Colorado shifted to Mountain Daylight Time (UTC-6) on March 9, 2025. GPS sentences proved the offset was exactly -21,600s (-6.0h). Applying the AI's code would have desynchronized all observations by 1 hour.

### Dead End 2: The Naive mph Anemometer Guess (Station S07)
* **Prompt to AI:** *"Station S07 wind speed dropped sharply after a volunteer replaced the cups with an unknown spare. What unit mismatch could cause this?"*
* **AI Output:** *"The spare is likely an American sensor measuring in mph rather than km/h. Multiply by 1.609."*
* **The Reality Check:** Cross-station ratio calculation against neighboring stations proved the speed dropped by a factor of 3.69x, which corresponds to m/s vs km/h ($1\text{ m/s} = 3.6\text{ km/h}$), NOT mph! Multiplying by 1.609 would have left the station under-reporting wind by over 50%.

### Dead End 3: Contaminated Reference Median in Peer Differencing
* **Prompt to AI:** *"Write a function to detect pressure jumps by subtracting the network median pressure."*
* **AI Output:** The initial code subtracted `all_stations.median()`. When S02 jumped by +7 hPa, it shifted the reference median, causing the code to falsely flag S01, S04, S05, and S06 as having dropped by 7 hPa.
* **The Correction:** Replaced simple median subtraction with **pairwise consensus voting** across all $(N \times (N-1)) / 2$ station pairs. S02 appeared in all 7 pairs involving S02, while peer pairs showed zero steps.

---

## 3. Submission Verification Checklist for Candidate

- [ ] Place any raw exported chat PDFs or JSON transcripts in this `ai_logs/` directory.
- [ ] Replace `[PLACEHOLDER_LINK_OR_PDF_SESSION_XX]` with your actual public chat share links (e.g. from ChatGPT or Gemini share button) or local filenames.
- [ ] Record your 3-minute screen recording walking through the evidence for S07 (wind scaling drop) and S04 (fence painting daytime warming vs microclimate).
