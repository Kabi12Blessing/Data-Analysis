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

### Question 5: The Report (PDF)

**Goal:** Communicate your findings.

* **Task:** Submit a report (min 5 pages, max 8 pages, ideally written in LaTeX format. You can use web versions of LaTeX like Overleaf to write your report) covering:

1. **Data Quality Audit:** What percentage of data did you throw away in Q2? Was the sensor hardware reliable?
2. **Validation Results:** Based on your stats in Q4, would you recommend the city use PurpleAir sensors? Why or why not?
3. **Assumptions:** List 3 critical assumptions you made (e.g., "I assumed the AirNow station never has errors").

---

## Bonus (Optional, +10%)

**NASA Validation:** Download **AERONET** AOD (Aerosol Optical Depth) data for Pittsburgh. Perform a correlation analysis between Satellite AOD and Ground PM2.5. Note: This requires non-trivial data cleaning.

Partial implementations with correct assumptions, clean design, and clear reasoning will receive substantial credit.

---