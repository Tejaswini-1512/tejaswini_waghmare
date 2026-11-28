#!/usr/bin/env python3
"""
Generate a publication-grade, exactly 2-page A4 Network Health Report PDF
using fpdf2. Designed specifically for the Ridgeline Weather Network coordinator.
"""

import os
import warnings
warnings.filterwarnings('ignore', category=DeprecationWarning)
from fpdf import FPDF

class NetworkReportPDF(FPDF):
    def __init__(self):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.set_auto_page_break(auto=False)
        self.set_margins(12, 12, 12)

    def draw_header(self, page_num):
        self.set_y(10)
        # Title
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(15, 23, 42) # Slate-900
        if page_num == 1:
            self.cell(125, 6, "Ridgeline Weather Network", ln=0, align='L')
            self.set_font("Helvetica", "B", 8)
            self.set_text_color(100, 116, 139) # Slate-500
            self.cell(61, 4, "Author: Tejaswini Waghmare", ln=1, align='R')
            
            self.set_font("Helvetica", "B", 8.5)
            self.set_text_color(15, 118, 110) # Teal-700
            self.cell(125, 4, "Spring Data Quality Audit & Network Health Report (March 1 - April 11, 2025)", ln=0, align='L')
            self.set_font("Helvetica", "", 7.5)
            self.set_text_color(100, 116, 139)
            self.cell(61, 4, "AI Research Engineer Intern Evaluation", ln=1, align='R')
        else:
            self.cell(125, 6, "Field Operations & Diagnostic Deep-Dive", ln=0, align='L')
            self.set_font("Helvetica", "B", 8)
            self.set_text_color(100, 116, 139)
            self.cell(61, 4, "Target Visit: April 14-18, 2025", ln=1, align='R')
            
            self.set_font("Helvetica", "B", 8.5)
            self.set_text_color(15, 118, 110)
            self.cell(125, 4, "Technician Action Plan, Sensor Evidence & Coordinator Guidelines", ln=0, align='L')
            self.set_font("Helvetica", "", 7.5)
            self.set_text_color(100, 116, 139)
            self.cell(61, 4, "Volunteer Network Support", ln=1, align='R')

        # Line separator
        self.set_draw_color(15, 118, 110)
        self.set_line_width(0.6)
        self.line(12, self.get_y() + 2, 198, self.get_y() + 2)
        self.set_y(self.get_y() + 4)

    def draw_footer(self, page_num):
        self.set_y(285)
        self.set_draw_color(226, 232, 240)
        self.set_line_width(0.3)
        self.line(12, 284, 198, 284)
        self.set_font("Helvetica", "", 7)
        self.set_text_color(100, 116, 139)
        self.cell(130, 4, "Ridgeline Schools & Community Weather Network - Spring Climate Summary Assessment", ln=0, align='L')
        self.cell(56, 4, f"Page {page_num} of 2", ln=1, align='R')

def generate_pdf(output_path="report.pdf"):
    pdf = NetworkReportPDF()

    # ================= PAGE 1 =================
    pdf.add_page()
    pdf.draw_header(1)

    # Executive Answers Callout Box
    pdf.set_fill_color(248, 250, 252) # Slate-50
    pdf.set_draw_color(15, 118, 110)  # Teal border
    pdf.set_line_width(0.5)
    pdf.rect(12, pdf.get_y(), 186, 36, style='DF')
    
    start_y = pdf.get_y() + 2
    pdf.set_xy(15, start_y)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(180, 4, "Executive Summary: Immediate Answers to the Coordinator's Key Decisions", ln=1)

    # Left Box: Q1
    pdf.set_xy(15, pdf.get_y() + 1)
    pdf.set_fill_color(255, 255, 255)
    pdf.set_draw_color(203, 213, 225)
    pdf.rect(15, pdf.get_y(), 88, 26, style='DF')
    pdf.set_xy(17, pdf.get_y() + 1)
    pdf.set_font("Helvetica", "B", 7.8)
    pdf.set_text_color(15, 118, 110)
    pdf.cell(84, 3.5, "Q1: What Data is Good for the Spring Summary?", ln=1)
    pdf.set_xy(17, pdf.get_y() + 0.5)
    pdf.set_font("Helvetica", "", 6.8)
    pdf.set_text_color(51, 65, 85)
    q1_text = (
        "94.6% of network records are valid and usable. Five stations (S01, S02, S03, S06, S08) "
        "provide reliable full-season series after simple desk adjustments (subtract 7 hPa for S02 "
        "pressure, drop 4 spike minutes in S03, add 6h to S06 to restore UTC, and drop S08 duplicate day). "
        "S04, S05, S07 need specific exclusions: exclude S04 rain (clogged funnel) and qualify daytime temps; "
        "exclude S05 humidity from March 7-10 (waterlogged sensor); exclude/scale S07 wind after March 26."
    )
    pdf.multi_cell(84, 2.9, q1_text)

    # Right Box: Q2
    pdf.set_xy(107, start_y + 5)
    pdf.rect(107, pdf.get_y(), 88, 26, style='DF')
    pdf.set_xy(109, pdf.get_y() + 1)
    pdf.set_font("Helvetica", "B", 7.8)
    pdf.set_text_color(185, 28, 28) # Red-700
    pdf.cell(84, 3.5, "Q2: Where to Send the Volunteer Technician?", ln=1)
    pdf.set_xy(109, pdf.get_y() + 0.5)
    pdf.set_font("Helvetica", "", 6.8)
    pdf.set_text_color(51, 65, 85)
    q2_text = (
        "Send the technician urgently to Station S07 (Riverbend Farm). On March 26, a volunteer fitted an "
        "uncalibrated replacement anemometer from the spares box that under-reports wind speeds by ~3.6x "
        "(m/s vs km/h pulse mismatch). This active hardware defect corrupts every incoming reading. All other "
        "station issues (S06 clock shift, S02 pressure jump, S05 metadata) can be cleanly rectified in software "
        "from the coordinator's desk. S07 is the only station requiring hands-on physical calibration."
    )
    pdf.multi_cell(84, 2.9, q2_text)

    pdf.set_y(start_y + 39)

    # KPI Summary Row
    kpis = [
        ("8 / 8", "Stations Audited"),
        ("94.6%", "Network Usability"),
        ("Station S07", "Priority Field Visit"),
        ("15 Flags", "Documented Anomalies")
    ]
    kpi_w = 44
    for i, (val, lbl) in enumerate(kpis):
        x = 12 + i * 47.3
        pdf.set_fill_color(241, 245, 249)
        pdf.set_draw_color(226, 232, 240)
        pdf.rect(x, pdf.get_y(), kpi_w, 11, style='DF')
        pdf.set_xy(x, pdf.get_y() + 1)
        pdf.set_font("Helvetica", "B", 10.5)
        pdf.set_text_color(15, 118, 110)
        pdf.cell(kpi_w, 4.5, val, ln=1, align='C')
        pdf.set_xy(x, pdf.get_y())
        pdf.set_font("Helvetica", "B", 6.2)
        pdf.set_text_color(100, 116, 139)
        pdf.cell(kpi_w, 3.5, lbl.upper(), ln=1, align='C')

    pdf.set_y(pdf.get_y() + 4)

    # Station Health Table
    pdf.set_font("Helvetica", "B", 8.5)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(186, 4.5, "Station-by-Station Operational Status & Usability Matrix", ln=1)

    # Table Header
    headers = [("ID", 10), ("Station Name", 38), ("Elev.", 14), ("Status", 20), ("Climate Usability", 40), ("Action / Remediation Required", 64)]
    pdf.set_fill_color(15, 118, 110)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 7)
    for title, w in headers:
        pdf.cell(w, 4.5, title, border=0, ln=0, align='L', fill=True)
    pdf.ln()

    # Table Rows
    rows = [
        ("S01", "Saddle Ridge Hut", "2913m", "RELIABLE", "100% Usable. Alpine benchmark.", "Keep all records. Min -18.7°C and 60 km/h winds are valid mountain weather.", (220, 252, 231), (22, 101, 52)),
        ("S02", "North Mesa School", "1623m", "CORRECTABLE", "100% Usable after -7hPa shift.", "Subtract 7.0 hPa from pressure starting March 21 (17:00 UTC) transducer swap.", (219, 234, 254), (30, 64, 175)),
        ("S03", "Valley Library", "1523m", "RELIABLE", "99.9% Usable. Key reference.", "Exclude exactly 4 isolated 10-min digital fault spikes (-40°C/+85°C); rest pristine.", (220, 252, 231), (22, 101, 52)),
        ("S04", "Foothills Garden", "1763m", "QUALIFIED", "Temp/Wind valid. Rain excluded.", "Exclude rain before Apr 2 (clogged nest) & 33.4mm dump. Qualify daytime temps (+1.1°C).", (254, 243, 199), (146, 64, 14)),
        ("S05", "Eastside Rec", "1644m", "QUALIFIED", "Usable except Mar 7-10 humidity.", "Exclude saturated RH (Mar 7-10). Correct install sheet metadata lat to 39.7540°.", (254, 243, 199), (146, 64, 14)),
        ("S06", "South Hills Fire", "1891m", "CORRECTABLE", "100% Usable after +6h shift.", "Shift timestamps +6h to restore UTC after Mar 24 battery swap; resolve 36 dups.", (219, 234, 254), (30, 64, 175)),
        ("S07", "Riverbend Farm", "1525m", "NEEDS VISIT", "Temp/Rain valid. Wind suspect.", "Scale wind by 3.6x provisionally or exclude wind post-Mar 26 pending technician visit.", (254, 226, 226), (159, 18, 57)),
        ("S08", "Plains Grange", "1437m", "CORRECTABLE", "99.2% Usable. Gaps documented.", "Exclude 35.8h SIM outage (Mar 16-18); delete 144 identical duplicate rows on Apr 5.", (219, 234, 254), (30, 64, 175)),
    ]

    for idx, (sid, sname, elev, st, usab, act, bg, fg) in enumerate(rows):
        pdf.set_fill_color(248, 250, 252) if idx % 2 == 1 else pdf.set_fill_color(255, 255, 255)
        pdf.rect(12, pdf.get_y(), 186, 4.6, style='F')
        
        pdf.set_font("Helvetica", "B", 6.8)
        pdf.set_text_color(15, 23, 42)
        pdf.cell(10, 4.6, sid, ln=0)
        pdf.set_font("Helvetica", "", 6.8)
        pdf.cell(38, 4.6, sname, ln=0)
        pdf.cell(14, 4.6, elev, ln=0)
        
        # Badge
        badge_x = pdf.get_x()
        badge_y = pdf.get_y() + 0.8
        pdf.set_fill_color(*bg)
        pdf.set_draw_color(*fg)
        pdf.rect(badge_x, badge_y, 18, 3.0, style='DF')
        pdf.set_font("Helvetica", "B", 5.5)
        pdf.set_text_color(*fg)
        pdf.set_xy(badge_x, badge_y - 0.2)
        pdf.cell(18, 3.2, st, align='C', ln=0)
        pdf.set_xy(badge_x + 20, badge_y - 0.8)

        pdf.set_font("Helvetica", "", 6.6)
        pdf.set_text_color(51, 65, 85)
        pdf.cell(40, 4.6, usab, ln=0)
        pdf.cell(64, 4.6, act, ln=1)

    pdf.set_y(pdf.get_y() + 2)

    # Figure 1 Sparklines
    fig1_path = "report_assets/network_sparklines.png"
    if os.path.exists(fig1_path):
        pdf.image(fig1_path, x=12, y=pdf.get_y(), w=186)
        pdf.set_y(pdf.get_y() + 90)
        pdf.set_font("Helvetica", "I", 6.5)
        pdf.set_text_color(100, 116, 139)
        pdf.cell(186, 3, "Figure 1: Continuous six-week network temperature traces. Colored overlays delineate specific sensor faults, clock shifts, and intervention windows.", align='C', ln=1)

    pdf.draw_footer(1)

    # ================= PAGE 2 =================
    pdf.add_page()
    pdf.draw_header(2)

    # Section 1: Technician Visit Recommendation
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(186, 4.5, "Recommended Technician Visit: Station S07 (Riverbend Farm)", ln=1)
    
    pdf.set_font("Helvetica", "", 7.2)
    pdf.set_text_color(51, 65, 85)
    visit_rationale = (
        "Why S07 is the top priority: When the cracked anemometer was replaced on March 26, a spare from a different manufacturer was fitted. "
        "Because its internal pulse multiplier does not match logger firmware, wind speed collapsed by a factor of ~3.6x (recording in m/s "
        "rather than km/h). This active, continuous hardware failure corrupts every reading. Unlike S06 (clock shift corrected in software), "
        "S02 (pressure offset corrected by -7 hPa), or S05 (office metadata typo), S07 has an unknown sensor model that requires on-mast verification.\n"
        "Why not S05? S05's humidity sensor dried out and recovered, and its 20.4 km latitude error is an install sheet typo fixed at your desk."
    )
    pdf.multi_cell(186, 3.2, visit_rationale)
    pdf.set_y(pdf.get_y() + 1.5)

    # 1-Hour Checklist Cards
    steps = [
        ("Step 1 (10 min)", "Inspect Hardware", "Climb mast; inspect replacement anemometer body. Record exact make, model, and pulse rating. Check connector pins."),
        ("Step 2 (15 min)", "Mechanical Check", "Verify cup alignment, leveling, and spin freedom. Ensure bearings spin smoothly without friction or binding."),
        ("Step 3 (20 min)", "Side-by-Side Calib.", "Hold handheld digital anemometer at cup height for 10 min. Log simultaneous readings to confirm the 3.6x multiplier."),
        ("Step 4 (15 min)", "Logger Update", "Configure correct pulse rate in logger menu or install standard replacement cups. Confirm status LED blinks normally.")
    ]
    card_w = 44.5
    start_step_y = pdf.get_y()
    for i, (s_num, s_title, s_desc) in enumerate(steps):
        cx = 12 + i * 47.1
        pdf.set_fill_color(248, 250, 252)
        pdf.set_draw_color(15, 118, 110)
        pdf.rect(cx, start_step_y, card_w, 18, style='DF')
        pdf.set_xy(cx + 2, start_step_y + 1.2)
        pdf.set_font("Helvetica", "B", 6.8)
        pdf.set_text_color(15, 118, 110)
        pdf.cell(card_w - 4, 3, s_num, ln=1)
        pdf.set_xy(cx + 2, pdf.get_y())
        pdf.set_font("Helvetica", "B", 6.8)
        pdf.set_text_color(15, 23, 42)
        pdf.cell(card_w - 4, 3, s_title, ln=1)
        pdf.set_xy(cx + 2, pdf.get_y() + 0.5)
        pdf.set_font("Helvetica", "", 5.8)
        pdf.set_text_color(71, 85, 105)
        pdf.multi_cell(card_w - 4, 2.5, s_desc)

    pdf.set_y(start_step_y + 20)

    # Figure 2 Diagnostic Deep Dives
    fig2_path = "report_assets/diagnostic_deep_dives.png"
    if os.path.exists(fig2_path):
        pdf.image(fig2_path, x=12, y=pdf.get_y(), w=186)
        pdf.set_y(pdf.get_y() + 92)
        pdf.set_font("Helvetica", "I", 6.5)
        pdf.set_text_color(100, 116, 139)
        pdf.cell(186, 3, "Figure 2: Empirical sensor evidence: (Top-Left) S02 +7.0 hPa pressure jump; (Top-Right) S07 3.6x wind drop; (Bottom-Left) S04 33.4 mm rain cleaning burst; (Bottom-Right) S05 RH condensation lockup.", align='C', ln=1)

    pdf.set_y(pdf.get_y() + 1)

    # Exclusions Table for Coordinator
    pdf.set_font("Helvetica", "B", 8.2)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(186, 4, "Data Exclusions & Adjustments Guide for Spring Climate Summary", ln=1)

    ex_headers = [("Station", 14), ("Channel", 16), ("Time Span (UTC)", 36), ("Issue Identified", 48), ("Action for Coordinator", 72)]
    pdf.set_fill_color(15, 118, 110)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 6.5)
    for t, w in ex_headers:
        pdf.cell(w, 4, t, border=0, ln=0, fill=True)
    pdf.ln()

    ex_rows = [
        ("S02", "Pressure", "2025-03-21 17:00 to End", "Transducer swap baseline jump (+7.0 hPa)", "Correct: Subtract 7.0 hPa from all records post-swap. Fully restored."),
        ("S03", "Temp", "4 isolated 10-min timestamps", "Hardware open/short circuit codes (-40°C/+85°C)", "Exclude: Omit the 4 bad points. Interpolate from adjacent readings."),
        ("S04", "Rain", "2025-03-01 to 2025-04-02 16:30", "Clogged funnel (21.2mm total) & 33.4mm dump", "Exclude: Omit S04 rainfall from summary; label 'Gauge Obstructed'."),
        ("S04", "Temp", "2025-03-15 12:00 to End", "White fence albedo daytime heating (+1.1°C)", "Keep with note: Afternoon maximums elevated by local fence reflection."),
        ("S05", "Humidity", "2025-03-07 12:10 to 03-11 00:00", "Sensor cap condensation saturation (100-105%)", "Exclude: Remove 84-hour saturated block; use S03/S06 for regional RH."),
        ("S06", "All", "2025-03-24 10:10 to End", "Clock set to local MDT (UTC-6) after battery swap", "Correct: Add 6 hours to timestamps; resolve 36 duplicate intervals."),
        ("S07", "Wind", "2025-03-26 15:40 to End", "Spare anemometer pulse mismatch (~3.6x drop)", "Qualify: Scale wind speeds by 3.6x provisionally or mark provisional."),
        ("S08", "All", "2025-03-16 13:50-18 01:40 / 04-05", "35.8h cellular gap; 144 identical duplicate rows", "Exclude: Treat gap as missing; delete 144 duplicate rows on April 5.")
    ]

    for idx, (sid, ch, span, iss, act) in enumerate(ex_rows):
        pdf.set_fill_color(248, 250, 252) if idx % 2 == 1 else pdf.set_fill_color(255, 255, 255)
        pdf.rect(12, pdf.get_y(), 186, 3.8, style='F')
        pdf.set_font("Helvetica", "B", 6.2)
        pdf.set_text_color(15, 23, 42)
        pdf.cell(14, 3.8, sid, ln=0)
        pdf.set_font("Helvetica", "", 6.2)
        pdf.cell(16, 3.8, ch, ln=0)
        pdf.cell(36, 3.8, span, ln=0)
        pdf.cell(48, 3.8, iss, ln=0)
        pdf.set_font("Helvetica", "B" if "Correct" in act or "Exclude" in act else "", 6.2)
        pdf.cell(72, 3.8, act, ln=1)

    pdf.set_y(pdf.get_y() + 1.5)

    # Limitations & Volunteer Best Practices
    pdf.set_font("Helvetica", "B", 7.8)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(186, 3.5, "Important Limitations & Field Guidelines for School Volunteers", ln=1)
    
    pdf.set_font("Helvetica", "", 6.4)
    pdf.set_text_color(71, 85, 105)
    guidelines = (
        "1. Unheated Rain Gauges: Sub-zero snow accumulation melts with delay; storm totals are preserved but precipitation timing lags ambient snowfall.\n"
        "2. Logger Clocks: Ensure volunteers always set logger time to UTC (GMT), never local Mountain Time, following battery replacement or resets.\n"
        "3. Spares Labeling: Mark all spare sensor boards and anemometer cups with their exact calibration multipliers before storing in spares boxes."
    )
    pdf.multi_cell(186, 2.7, guidelines)

    pdf.draw_footer(2)

    pdf.output(output_path)
    print(f"[SUCCESS] High-quality 2-page A4 PDF successfully generated at {output_path}")

if __name__ == '__main__':
    generate_pdf("report.pdf")
