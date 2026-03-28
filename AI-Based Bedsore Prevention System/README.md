# 🏥 AI-Based Bedsore Prevention System — VertX

A healthcare AI system designed to prevent bedsores (pressure ulcers) in ICU and elderly care patients by monitoring immobility duration and providing real-time risk assessments to caregivers.

**Project Status**: Hackathon Prototype (NHH 2.0 - National Healthcare Hackathon)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Dashboard Guide](#dashboard-guide)
- [Risk Scoring Logic](#risk-scoring-logic)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)

---

## 🎯 Overview

Bedsores (pressure ulcers) are a serious problem in healthcare settings, especially for:

- ICU patients on ventilators
- Elderly care residents with limited mobility
- Long-term hospitalized patients

This system uses **rule-based AI** (Braden Scale inspired) to:

- ✅ Monitor patient immobility in real-time
- ✅ Assess multi-factor risk using clinical scoring
- ✅ Alert nurses when intervention is needed
- ✅ Provide actionable recommendations

**Simple by design**: Every line of code is commented and explainable—no black-box ML.

---

## ✨ Features

### Core Functionality

- **10 Patient Monitoring**: Simulates real ICU/elderly care ward with diverse patient profiles
- **Real-Time Risk Assessment**: Braden Scale-inspired scoring (0-11 points)
- **Multi-Factor Analysis**:
  - Hours in position
  - Patient age
  - Skin moisture level
  - Mobility status
- **Risk Levels**: LOW (green) | MEDIUM (orange) | HIGH (red)
- **Actionable Alerts**: Specific nursing recommendations per patient
- **Ward Breakdown**: ICU, General Ward, Elderly Care

### Dashboard Features

- **Project Controlling Style Design**: Professional analytics dashboard
- **Key Metrics Panel**: Total patients, high/medium/low risk counts
- **Ward Overview**: Risk distribution across care units
- **Progress Indicators**: Completion % and Safety Index
- **Detailed Patient Table**: Sortable by risk score, color-coded
- **Visual Charts**: Ward distribution and risk breakdown
- **Theme Toggle**: Light/Dark mode support
- **One-Click Refresh**: Simulate real-time sensor data updates

---

## 📦 Prerequisites

### System Requirements

- **Python**: 3.8 or higher
- **OS**: Windows, macOS, or Linux
- **Memory**: Minimum 2GB RAM recommended
- **Internet**: Not required (offline capable)

### Required Software

- Git (for cloning)
- Python 3.8+

---

## 🚀 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/bedsore-prevention-system.git
cd "AI-Based Bedsore Prevention System"
```

### Step 2: Create Python Virtual Environment (Optional but Recommended)

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:

- `streamlit==1.28.1` - Web dashboard framework
- `pandas==2.0.3` - Data manipulation
- `numpy==1.24.3` - Numerical operations

---

## ⚡ Quick Start

### Run the Dashboard

```bash
streamlit run app.py
```

The application will start and automatically open in your browser at:

```
http://localhost:8501
```

### What You'll See

1. **Top Metrics**: Total patients, high/medium/low risk counts
2. **Ward Overview**: Patient distribution across ICU, General, Elderly Care
3. **Progress Charts**: Visual representation of risk distribution
4. **Detailed Table**: All patient details sorted by risk score
5. **Refresh Button**: Click to simulate new sensor readings

---

## 📁 Project Structure

```
AI-Based Bedsore Prevention System/
├── app.py                    # Main Streamlit dashboard (run this!)
├── data_simulator.py         # Generates patient data
├── risk_engine.py            # Braden Scale scoring logic
├── alert_system.py           # Alert generation system
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

### File Descriptions

**`app.py`** (Main Dashboard)

- Streamlit web interface
- Professional dashboard layout
- Real-time data visualization
- Theme toggle support
- Patient monitoring interface

**`data_simulator.py`** (Data Generation)

- Generates 10 patient profiles
- Realistic health metrics
- Real-time data refresh simulation

**`risk_engine.py`** (Risk Calculation)

- Braden Scale-inspired scoring
- Four risk factors: hours, age, moisture, mobility
- Risk level classification (LOW/MEDIUM/HIGH)
- Nursing recommendations

**`alert_system.py`** (Alert Management)

- Patient risk checking
- Alert generation for HIGH/MEDIUM risk
- Summary statistics
- Actionable messages for nurses

---

## 🧠 How It Works

### Risk Scoring System

The system calculates risk using four clinical factors:

#### 1. **Hours in Position** (0-3 points)

```
0-1 hours    → 0 points (safe)
1-2 hours    → 1 point  (low risk)
2-3 hours    → 2 points (medium risk)
3+ hours     → 3 points (HIGH RISK)
```

#### 2. **Patient Age** (0-2 points)

```
< 60 years   → 0 points (lower risk)
60-75 years  → 1 point  (moderate risk)
> 75 years   → 2 points (higher risk)
```

#### 3. **Skin Moisture** (0-2 points)

```
Dry          → 0 points (healthy)
Moist        → 1 point  (concerning)
Wet          → 2 points (high risk)
```

#### 4. **Mobility Level** (0-3 points)

```
Normal       → 0 points (can move)
Limited      → 2 points (assistance needed)
None         → 3 points (immobile)
```

### Total Score → Risk Level

```
0-2 points   → LOW    (✓ Safe, routine care)
3-5 points   → MEDIUM (⚠️ Monitor closely)
6+ points    → HIGH   (🚨 URGENT intervention)
```

---

## 📊 Dashboard Guide

### Main Dashboard Sections

#### **Top Metrics Row** (Left to Right)

- **Ward Overview**: Patient counts per ward
- **Key Metrics**: Total patients, risk distribution percentages
- **Progress**: Completion % (low-risk patients) and Safety Index

#### **Middle Charts**

- **Left Chart**: Stacked bar chart showing risk distribution by ward
- **Right Chart**: Summary table of risk breakdown with percentages

#### **Bottom Section**

- **Detailed Patient Report**:
  - Patient ID, Name, Ward, Age
  - Hours in position, Skin moisture, Mobility
  - Risk level and score (0-11)
  - Color-coded rows for quick identification

#### **Theme Toggle** (Top Right)

- Click 🌓 button to switch between Light/Dark themes

#### **Refresh Button**

- Updates all patient data to simulate real-time monitoring

---

## 🔧 Usage Examples

### Example Patient Data

```
Patient: Alice Chen (P002)
Ward: General Ward
Age: 80 years
Hours in Position: 2.5h
Skin Moisture: Moist
Mobility: Limited

Risk Calculation:
- Hours Score: 2 points (2-3 hour range)
- Age Score: 2 points (75+ age range)
- Moisture Score: 1 point (moist)
- Mobility Score: 2 points (limited)
─────────────────────────
Total Score: 7/11 → HIGH RISK ⚠️

Recommendation:
"⚠️ URGENT: Reposition patient immediately (every 1-2 hours).
Assist with position changes. Use pressure relief surfaces
(air mattress/foam). Monitor skin closely."
```

---

## 📝 Risk Scoring Logic

### Why These Factors?

Bedsores develop from prolonged pressure on skin. Risk increases when:

1. **Patient immobilized too long** → Pressure buildup
2. **Elderly patients** → Skin more fragile
3. **Skin already wet** → Faster tissue breakdown
4. **Cannot move independently** → Cannot relieve pressure

This system combines these factors into a single explainable score.

### Example Scenarios

**SCENARIO 1: Young, Mobile Patient**

```
Patient: James (Age 55, Normal mobility, 1.5h in position, Dry skin)
Score: 0+0+0+0 = 0 → LOW RISK ✓
→ Continue routine care, reposition every 3 hours
```

**SCENARIO 2: Elderly, Limited Mobility**

```
Patient: Maria (Age 78, Limited mobility, 3.5h in position, Moist skin)
Score: 3+2+1+2 = 8 → HIGH RISK 🚨
→ URGENT: Reposition NOW, use pressure relief surfaces
```

**SCENARIO 3: Moderate Risk**

```
Patient: Robert (Age 72, Limited mobility, 2h in position, Dry skin)
Score: 2+1+0+2 = 5 → MEDIUM RISK ⚠️
→ Monitor closely, reposition every 2 hours
```

---

## 🛠️ Technologies Used

### Backend

- **Python 3.8+**: Core programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical operations
- **Datetime**: Timestamp management

### Frontend

- **Streamlit 1.28.1**: Web framework for data apps
- **Native Streamlit Components**: Charts, metrics, tables

### Architecture

- **Modular Design**: Separate concerns (data, risk, alerts, UI)
- **Rule-Based Logic**: No ML/AI (explainable by design)
- **Stateless Processing**: Easy to test and debug
- **Session Management**: Real-time data updates

---

## 📖 Files Breakdown

### `data_simulator.py`

```python
generate_patient_data()     # Creates 10 patients
refresh_patient_data()      # Updates values each refresh
```

### `risk_engine.py`

```python
get_hours_risk_score()      # Score based on immobility
get_age_risk_score()        # Score based on age
get_moisture_risk_score()   # Score based on skin moisture
get_mobility_risk_score()   # Score based on mobility
get_risk_score()            # Total combined score
get_risk_level()            # LOW/MEDIUM/HIGH
get_recommendation()        # Nursing action items
```

### `alert_system.py`

```python
check_patient_risk()        # Analyze single patient
generate_alerts()           # Create alerts for high/medium risk
generate_alert_message()    # Format alert text
get_summary_stats()         # Population statistics
```

### `app.py`

```python
# Streamlit Dashboard
st.set_page_config()        # Page setup
# Layout sections
# Metrics display
# Charts and tables
# Theme toggle
# Refresh button
```

---

## 🖥️ Dashboard Walkthrough

### 1. **Start the App**

```bash
streamlit run app.py
```

### 2. **View Main Dashboard**

- Left panel: Ward overview (ICU, General, Elderly Care)
- Center panel: Key metrics and statistics
- Right panel: Completion % and Safety Index

### 3. **Check Patient Details**

- Scroll down to see colored table
- Red rows = HIGH risk, Orange = MEDIUM, Green = LOW
- Click column headers to sort by any field

### 4. **Review Risk Distribution**

- See stacked bar chart by ward
- View risk breakdown summary table
- Understand patient distribution

### 5. **Simulate Updates**

- Click "🔄 Refresh Data" button
- Watch metrics update in real-time
- Monitor changing patient conditions

### 6. **Toggle Theme**

- Click "🌓 Toggle Theme" in top-right
- Switch between Light and Dark modes
- Preferences persist during session

---

## 🔑 Key Features for Nurses

✅ **Quick Overview**: See all patients at a glance
✅ **Instant Alerts**: HIGH risk patients marked in red
✅ **Specific Actions**: "Do this NOW" recommendations
✅ **Patient Context**: Full patient details available
✅ **Ward Management**: Organize by care unit
✅ **Real-Time Updates**: Simulate 24/7 monitoring

---

## 🚀 Deployment Options

### Option 1: Local Machine

```bash
streamlit run app.py
```

Access at: `http://localhost:8501`

### Option 2: Streamlit Cloud

```bash
# Push to GitHub, connect to Streamlit Cloud
# Auto-deploys on git push
```

### Option 3: Docker

```bash
docker build -t bedsore-prevention .
docker run -p 8501:8501 bedsore-prevention
```

---

## 📋 System Requirements

| Component | Requirement                   |
| --------- | ----------------------------- |
| Python    | 3.8 or higher                 |
| RAM       | 2GB minimum                   |
| Storage   | 500MB                         |
| Browser   | Chrome, Firefox, Safari, Edge |
| Internet  | Not required                  |

---

## 🐛 Troubleshooting

### Issue: "Module not found" error

```bash
# Solution: Install dependencies
pip install -r requirements.txt
```

### Issue: Dashboard won't start

```bash
# Solution: Check Python version
python --version  # Should be 3.8+

# Or try:
py -m streamlit run app.py
```

### Issue: Port 8501 already in use

```bash
# Solution: Use different port
streamlit run app.py --server.port 8502
```

### Issue: Data not refreshing

```bash
# Solution: Click "🔄 Refresh Data" button in dashboard
# Or restart app with: streamlit run app.py
```

---

## 📚 Learning Resources

### Understanding Bedsores

- [Braden Scale](https://www.bradenscale.com/) - Clinical assessment tool
- [Pressure Ulcers](https://www.ncbi.nlm.nih.gov/books/NBK395460/) - NIH resource
- [Prevention Guidelines](https://www.wocn.org/) - WOCN Society

### Streamlit Documentation

- [Streamlit Docs](https://docs.streamlit.io/)
- [Streamlit Gallery](https://streamlit.io/gallery)

### Python Healthcare Data

- [Pandas Documentation](https://pandas.pydata.org/)
- [NumPy Basics](https://numpy.org/learn/)

---

## 🤝 Contributing

### Code Guidelines

1. Keep functions under 20 lines
2. Comment every line
3. Add docstrings to all functions
4. Maintain explainability (no black-box logic)
5. Test before committing

### How to Contribute

1. **Fork** the repository
2. **Clone** your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/bedsore-prevention-system.git
   ```
3. **Create** a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. **Make** your changes
5. **Test** thoroughly
6. **Commit** with clear messages:
   ```bash
   git commit -m "Add: Brief description of changes"
   ```
7. **Push** to your branch:
   ```bash
   git push origin feature/your-feature-name
   ```
8. **Create** a Pull Request on GitHub

### Contribution Areas

- UI/UX improvements
- Risk calculation refinements
- Alert system enhancements
- Documentation improvements
- Bug fixes and performance optimization

---

## 📄 License

This project is open source and available under the **MIT License**.

---

## 👥 Team

**Project**: AI-Based Bedsore Prevention System
**Version**: 1.0 (Hackathon Prototype)
**Status**: NHH 2.0 Submission

---

## 📞 Support

### Having Issues?

1. **Read** this README thoroughly
2. **Check** Troubleshooting section
3. **Review** code comments for logic explanation
4. **Create** an Issue on GitHub with:
   - Error message
   - Steps to reproduce
   - Screenshots if applicable
   - Your Python version

---

## 🎯 Future Enhancements

- [ ] Real IoT sensor integration
- [ ] Patient historical data tracking
- [ ] ML-based predictions
- [ ] Mobile app support
- [ ] Multi-ward management
- [ ] Staff scheduling integration
- [ ] Email/SMS alerts
- [ ] Database backend
- [ ] User authentication
- [ ] Compliance reporting

---

## ✅ Verification Checklist

Before deployment, verify:

- [x] All modules import correctly
- [x] Dashboard starts without errors
- [x] Patient data generates successfully
- [x] Risk scoring logic is accurate
- [x] All patient details display correctly
- [x] Charts render properly
- [x] Theme toggle works
- [x] Refresh button updates data
- [x] README is complete
- [x] Code is commented

---

## 🏥 Healthcare Compliance

**Important Note**: This is a **prototype for educational/hackathon purposes**.

For production healthcare use:

- Conduct proper clinical validation
- Obtain regulatory approvals (FDA if US)
- Perform security/HIPAA audits
- Implement proper data protection
- Get organizational approval
- Train staff thoroughly

---

## 📞 Questions?

![Questions](../assets/question-mark.png)

Refer to:

1. Code comments (every line explained)
2. Docstrings (function documentation)
3. This README
4. GitHub Issues section

---

## 🎓 Educational Value

This system demonstrates:

- ✅ Healthcare AI design principles
- ✅ Rule-based (explainable) logic
- ✅ Data-driven decision making
- ✅ Clinical workflow integration
- ✅ Real-time monitoring concepts
- ✅ Python healthcare applications
- ✅ Streamlit dashboard development
- ✅ Data processing pipelines

**Perfect for**: Healthcare students, healthcare IT professionals, AI ethics discussions, hackathon projects

---

**Last Updated**: March 28, 2026
**Version**: 1.0
**Status**: Hackathon Ready ✅
