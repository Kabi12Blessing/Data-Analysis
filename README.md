# Assignment 1: Local Air Quality Analytics and Exposure Assessment

**Course:** 18-787: Data Analytics
**Instructor:** Prof. Stewart Isaacs
**Duration:** 2 Weeks

This repository is intended to support **modular, production-style development**. Code organization, clarity, and reproducibility are part of the evaluation.

## 1. What You Are Building
The goal of this assignment is to analyze PM₂.₅ air quality in Los Angeles County using PurpleAir sensor data and to estimate population-weighted exposure using U.S. Census demographic information.

You are required to:

* Programmatically **fetch PurpleAir sensor data using the PurpleAir API**
* Apply **quality control and bias correction** to raw sensor measurements
* Validate corrected measurements against **reference-grade AirNow monitors**
* Integrate **ACS 2024 census data** to compute population-weighted exposure
* Interpret exposure disparities in a policy-relevant context

All analysis results, figures, and interpretations must be documented in a **separate PDF report** submitted on Canvas.

## 2. Submission Overview

You will submit **two separate items**:

1. **A ZIP file** containing:

   * All code
   * All configuration files
   * Any intermediate outputs required to reproduce your results

2. **A PDF report** uploaded separately on Canvas.

Do **not** submit a GitHub link. Similarity detection will be applied to submitted ZIP files.

## 3. Data Sources

### PurpleAir (API – REQUIRED)

You must retrieve PurpleAir data programmatically using the PurpleAir API and your own API key. Only PurpleAir data must be fetched via API calls.

### Provided on Canvas

The following datasets are provided to ensure consistency across submissions:

* AirNow reference-grade PM₂.₅ data
* ACS 2024 one-year demographic estimates
* Census Geocoder outputs linking sensor locations to census block groups

You should **not** re-download or re-scrape these datasets independently.


## 4. Project Structure and File Roles

```
cmu_18787_assignment1_starter/
├── data/
│   ├── raw/
│   │   └── (Optional) Store raw PurpleAir API responses or intermediate files
│   │
│   ├── processed/
│       └── Cleaned and analysis-ready datasets derived from raw inputs
│
├── src/
│   ├── __init__.py
│   │   Makes the src directory a Python package
│   │
│   ├── ingestion.py
│   │   Contains all logic related to PurpleAir API interactions,
│   │   including sensor selection, API cost estimation, and data retrieval
│   │
│   ├── cleaning.py
│   │   Implements quality control, Channel A/B validation,
│   │   bias correction, timestamp handling, and sensor health checks
│   │
│   ├── database.py
│   │   storage and data handling utilities
│   │
│   └── analytics.py
│       Performs validation against AirNow monitors,
│       population-weighted exposure calculations,
│       and demographic correlation analysis
│
├── sql/
│   └── schema.sql
│       Defines database schemas if a relational or time-series
│       database.
│
├── main.ipynb               # THE ORCHESTRATOR. Run this notebook to execute the pipeline step-by-step and visualize results.
├── docker-compose.yml       # Infrastructure as Code. Defines the PostgreSQL + TimescaleDB container service.
├── requirements.txt         # Python dependencies.
└── README.md                # This documentation.

```

---

## 3. Setup & Installation

### Step 1: Clone and Environment

Clone the repository and create a virtual environment to keep your dependencies clean.

### Step 2: Database Setup (Docker - REQUIRED)

To ensure a consistent environment across all operating systems (Mac/Windows/Linux), we use **Docker**. You do **not** need to install PostgreSQL locally.

1. **Install Docker Desktop:** [Download here](https://www.docker.com/products/docker-desktop/).
2. **Spin up the database:**
```bash
docker-compose up -d

```

3. **Verify it is running:**
```bash
docker ps

```

### Step 3: API Credentials

1. Create a file named `.env` in the root directory. (commit it to git)
2. To help us run your codes, please provide your PurpleAir API Read Key.

---

## 4. Usage Guide (The Pipeline)

Open `main.ipynb`. This notebook calls the functions defined in `src/`.
This assignment has 5 milestones (20% each). 

### Milestone 1: Ingestion

* **Module:** `src/ingestion.py`
* **TODO:** Fetches sensor metadata for the US Bounding Box and selects 1 representative sensor per region. You selected 1 sensor per region. What criteria did you use?.

* **WARNING:** The API call to fetch history for Jan–June 2025 costs ~303,000 points. **Do not put this inside an infinite loop.** Test your code on **one** sensor for **one** day before running the full extraction.

### Milestone 2: Cleaning

* **Module:** `src/cleaning.py`
  * **TODO:**
    1. You discarded data where Channel A and Channel B disagreed by >70%. What are the risks of this aggressive filtering? Did you notice a pattern in where or when these disagreements occurred (e.g., specific regions, wildfire, high humidity events)?

    2. For one sensor, plot the distribution of relative differences between Channel A and B. At what PM2.5 ranges do disagreements spike? Why do you think this happens physically?

    3. Explain your strategy for handling UTC-to-Local conversion across different state lines. Why is storing data in UTC and converting at the View layer generally preferred over storing in Local Time? What goes wrong if DST is ignored.

### Milestone 3: Storage

* **Module:** `src/database.py` & `sql/schema.sql`
  * **TODO:** Creates the hypertable in the Docker container and bulk-inserts the cleaned Pandas DataFrame. You used a specialized time-series database. Explain specifically why a standard Relational Database (like vanilla PostgreSQL) or a NoSQL store (like MongoDB) would struggle with this specific dataset if we scaled from 10 sensors to 100,000 sensors. You used TimescaleDB and Hypertables instead of a standard PostgreSQL table. Defend this architectural choice. Explain the concept of "Chunking" and why it matters for time-series performance. List **3 critical assumptions** you made during the pipeline design, discuss the risk if these assumptions are wrong.

### Milestone 4: Visualization

* **Module:** `src/analytics.py`
  * **TODO:** Plots must be observed in the notebook. Interpret the results.
### Milestone 5: Forecasting

* **Module:** `src/forecasting.py`
  * **TODO:** Trains a model (XGBoost/LSTM/TimeGPT (optional)) on Jan–June data to predict July–August 2025. Explain exactly how you prevented data leakage when forecasting July–August. Identify one common leakage mistake that would artificially inflate performance.

---

## 5. Submission Guidelines
- **Clone + rename repo**: rename `cmu_18787_Assignment_1` → `cmu_18787_Assignment_1_<andrewId>` (example: `cmu_18787_Assignment_1_sisaacs`).
- **Make it private** and add these GitHub users as collaborators:
  - Phanuel Ndikumana (`phanuelnd`)
  - Mukama Francois (`MUKAMAFrancois`)
  - Simon Peter Ndizihiwe (`nomiso`)
  - Shedrack Eze (`eze`)
  - Isaacs Stewart (`stewarti`)
- **Two-phase submission**:
  - **Phase 1**: submit your **private GitHub repo URL** on Canvas (**due 3 days after assignment release**).
  - **Phase 2**: submit your **PDF report** on the final deadline. Minimum 6 pages, Maximum 9 pages.
- **Hard cutoff**: no commits are allowed after the deadline.


