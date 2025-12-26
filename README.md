### The Starter Repo Structure

clone the repository:

```text
cmu_18787_assignment1_starter/
├── data/
│   ├── raw/                 
│   ├── processed/           
│   └── references/          
├── src/
│   ├── __init__.py
│   ├── ingestion.py         
│   ├── cleaning.py         
│   ├── database.py         
│   └── analytics.py        
├── sql/
│   └── schema.sql          
├── notebooks/
│   └── final_report.ipynb   
├── docker-compose.yml       
├── requirements.txt        
└── README.md                

```

---

## Submission process:

- **Clone + rename repo**: rename `cmu_18787_Assignment_1` → `cmu_18787_Assignment_1_<andrewId>` (example: `cmu_18787_Assignment_1_sisaacs`).
- **Make it private** and add these GitHub users as collaborators:
  - Phanuel Ndikumana (`phanuelnd`)
  - Mukama Francoise (`mukama`)
  - Simon Peter Ndizihiwe (`nomiso`)
  - Shedrack Eze (`eze`)
  - Isaacs Stewart (`stewarti`)
- **Two-phase submission**:
  - **Phase 1**: submit your **private GitHub repo URL** on Canvas (**due 3 days after assignment release**).
  - **Phase 2**: submit your **PDF report** on the final deadline.
- **Hard cutoff**: no commits are allowed after the deadline.



# Assignment 1: Urban Air Quality Analytics Pipeline

**Course:** 18-787: Data Analytics | **Duration:** 2 Weeks  
**Topic:** Data Engineering, Time-Series Storage, and Statistical Validation

## The Scenario

You are a Data Engineer at **ExactAQ**. The CTO needs to validate if low-cost sensors (PurpleAir) can reliably replace expensive government stations (AirNow) in urban environments.

You have **14 days** to build a pipeline that ingests, cleans, stores, and validates air quality data for **Pittsburgh, PA**.

##  Prerequisites

1. **Docker:** A working `docker-compose.yml` is provided. Run `docker-compose up -d` to spin up PostgreSQL (with TimescaleDB) and pgAdmin.
2. **Data Scope:**
* **Time Window:** Any 30 consecutive days in 2024–2025”.
* **Sensors:** You must programmatically identify and fetch data for the **5 PurpleAir sensors** closest to the Carnegie Mellon University campus (Zip: 15213).
* **Ground Truth:** Fetch hourly data for the **Pittsburgh (eval)** area from the US AirNow API.

---

## The 5 Milestones (20% Each)

### Question 1: Data Ingestion (`src/ingestion.py`)

**Goal:** Write a script to fetch data without crashing.

* **Task:** Retrieve the 30-day history for your 5 sensors.
* **Requirement A (Rate Limits):** You must implement "Exponential Backoff." If the API returns a `429` or `500` error, your script must sleep (e.g., 2s, 4s, 8s) and retry rather than crashing.
* **Requirement B (Raw Storage):** Save the raw API responses as JSON files in `data/raw/`.
* **Deliverable:** Your Python script and a screenshot of your `data/raw` folder populated with files.

### Question 2: Quality Assurance & Cleaning (`src/cleaning.py`)

**Goal:** Convert noisy sensor signals into trusted measurements.

* **Task:** Load your raw JSONs into Pandas and implement the following logic:
1. **Channel Check:** PurpleAir sensors have two laser counters (A and B). Discard any timestamp where the difference between A and B is **> 70% unless justified otherwise** (confidence check).
2. **Outlier Removal:** Remove physically impossible values (e.g., Temperature > 100°C, PM2.5 < 0).
3. **Time Standardization:** Convert all UTC timestamps to **America/New_York** time.


* **Deliverable:** A function `clean_data(df)` and a short block comment explaining how many rows were dropped and why.

### Question 3: Time-Series Database (`src/database.py`)

**Goal:** Design a schema and load data into a production-grade SQL engine.

* **Task:**
1. **Schema Design:** Write a `schema.sql` file to create a table optimized for time-series. You must use the TimescaleDB `create_hypertable()` command on your time column.
2. **Bulk Loading:** Write a Python script (using `SQLAlchemy` or `psycopg2`) to insert your cleaned data into the database.


* **Deliverable:** A screenshot of a SQL query running in pgAdmin as well as description of the schema in the report.

### Question 4: Statistical Validation (`src/analytics.py`)

**Goal:** Prove the reliability of the data.

* **Task:**
1. **The Join:** Query your database to join PurpleAir data with the AirNow (Ground Truth) data on the nearest hour.
2. **The Comparison:** Calculate the **RMSE (Root Mean Square Error)** and **Bias** between the PurpleAir sensors and the AirNow station.
3. **The Physics Correction:** Use the EPA linear PM2.5 correction for PurpleAir sensors documented in the references folder. and recalculate the RMSE. Does error decrease?


* **Deliverable:** A table showing RMSE before and after correction.

### Question 5: The Executive Report (PDF)

**Goal:** Synthesize your technical findings into a professional engineering defense.

* **Format:** A single PDF document.
* **Length:** Minimum 5 pages, Maximum 8 pages.
* **Tools:** Ideally written in **LaTeX**. (We recommend using [Overleaf](https://www.overleaf.com/) for professional formatting).
* **Strict Rule:** Any claim made in the report without a supporting graph, metric, or SQL query snippet will receive **zero credit** for that section.

**Task:** Your report must include the following five sections:

#### 1. Data Quality Forensics

* **The Audit:** What specific percentage of the raw data did you discard in Phase 2?
* **The "Ghost" Analysis:** Analyze the timestamps where the "70% Channel Confidence" rule was triggered. Did these errors happen randomly, or did specific sensors fail at specific times of day?
* **Required Evidence:**
  * A **"Sensor Health Heatmap"** (Time on X-axis, Sensor ID on Y-axis, Color = Error Flag).
* **Hypothesis:** Provide a physical explanation for why Channel A and B might disagree (e.g., condensation, spider webs, sensor age).

#### 2. The Physics of Correction (Barkjohn Analysis)

* **The Analysis:** You applied the EPA Barkjohn correction formula. Quantify the exact impact of Humidity on the Raw PM2.5 readings.
* **Required Evidence:**
  * A **Scatter Plot:** X-axis = Relative Humidity, Y-axis = (Raw PM2.5 - AirNow Ground Truth).
* **Interpretation:** Does the error increase linearly with humidity? At what humidity threshold (? ?) does the low-cost sensor become unreliable without correction?

#### 3. Database Architecture & Assumptions

* **The Defense:** You used TimescaleDB and Hypertables instead of a standard PostgreSQL table. Defend this architectural choice. Explain the concept of "Chunking" and why it matters for time-series performance.
* **The Assumptions:** List **3 critical assumptions** you made during the pipeline design (e.g., *"I assumed the AirNow station never has downtime"* or *"I assumed the sensor clock is perfectly synced to UTC"*). Discuss the risk if these assumptions are wrong.

#### 4. The "Ground Truth" Critique

* **The Problem:** You calculated RMSE against the US AirNow station. However, the AirNow station is located kilometers away from your PurpleAir sensors.
* **Required Evidence:**
  * Calculate the **Haversine Distance** between your 5 PurpleAir sensors and the AirNow station.
* **Discussion:** Discuss the **Spatial Error** introduced by this distance. If the RMSE is high, is the sensor bad, or is the pollution just different 5km away? Use wind direction or topography (from your own research) to support your argument.

#### 5. Operational Recommendation (Go/No-Go)

* **The Verdict:** ExactAQ has a budget to deploy 50 more sensors. Based on your 30-day analysis, is the PurpleAir hardware reliable enough for official city monitoring?
* **Required Evidence:**
  * **Data Availability Metric:** .
* **Final Decision:** Provide a clear **YES** or **NO**. You may include a strict condition (e.g., *"Yes, but only if humidity is < 90%"*).

---

## Bonus (Optional, +10%)

**NASA Validation:** Download **AERONET** AOD (Aerosol Optical Depth) data for Pittsburgh. Perform a correlation analysis between Satellite AOD and Ground PM2.5. Note: This requires non-trivial data cleaning.

Partial implementations with correct assumptions, clean design, and clear reasoning will receive substantial credit.

---