# Road-pulse-design-thinking
Real time hazard detection Design Thinking Project(KPRIET CSE,AY 2026) with open CV baseline prototype and alert logging
# Road Pulse — Real-Time Road Hazard Detection

A Design Thinking project report and baseline prototype developed at **KPR Institute of Engineering and Technology (KPRIET)** to detect road hazards—potholes, unclosed utility digs, and debris—and alert road maintenance authorities for faster repair.

- **Course:** Design Thinking (B.E. CSE, Year 1, AY 2026)
- **Faculty Guide:** Dr. R. Senthil Kumar
- **Team Members:**
  - Sowbarnika S (`26cs370`)
  - Raja Rajeshvaree S (`26cs287`)
  - Hirtic Prasath S.K (`26cs149`)
  - Madhujith A.J (`26cs199`)
  - Sachin K (`26cs313`)

## Workflow
1. **Capture:** Dashcams and city cameras record road surfaces.
2. **Detect:** Identify potholes, unclosed digs, and road debris.
3. **Record:** Geo-tag hazards and estimate severity based on affected road area.
4. **Alert:** Generate structured JSON/CSV logs for maintenance teams.
5. **Repair:** Enable faster response and turnaround to reduce accidents.

## Repository Contents
- `detect_hazards.py` — Baseline OpenCV contour/ROI detection script that annotates candidate hazards and exports `road_pulse_alert.json` and `road_pulse_log.csv`.
- `Road_Hazard_Detection.pptx` — Project presentation deck.
- `road safety hazards poster.jpeg` — Visual poster summarizing the problem, workflow, and impact.

## Note on Prototype Scope
`detect_hazards.py` serves as a **baseline computer-vision prototype** using adaptive thresholding and contour area ratios. For full-scale deployment, this pipeline can be upgraded with a fine-tuned **YOLOv8** pothole detection model and authenticated authority webhook alerts.
