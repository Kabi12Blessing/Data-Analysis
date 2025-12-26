# Assignment 1: Local Air Quality Analytics Pipeline

**Course:** 18-787: Data Analytics  | **Duration**: 2 Weeks
**Instructor:** Prof. Isaacs Stewart  

---

## 1. Overview
**ExactAQ** is currently vetting candidates for a Data Analyst position. As part of this evaluation, you must build a production-grade analytics pipeline to identify active outdoor sensors within the Continental United States and extract high-fidelity historical data.

You must:
1.  **Extract** live data from the [PurpleAir API](https://develop.purpleair.com) (handling rate limits and costs).
2.  **Clean** the data using industry-standard formulas (Barkjohn correction, Channel A/B validation).
3.  **Store** the results in a dockerized **TimescaleDB** (PostgreSQL extension for time-series).
4.  **Forecast** future air quality using Machine Learning.

---

## 2. Project Structure
You are **not** writing all of your code in a single notebook cells. Your logic must be modular, defined in the `src/` directory, and imported into `main.ipynb` for execution and storytelling.

```text
cmu_18787_assignment1_starter/
├── data/
│   ├── raw/                 # Store raw JSON responses here (do not commit to git)
│   ├── processed/           # Store cleaned CSVs here (intermediate steps)
│
├── src/                     # SOURCE CODE MODULES
│   ├── __init__.py          # Makes src a Python package
│   ├── ingestion.py         # API interactions.
│   ├── cleaning.py          # QA/QC logic.
│   ├── database.py          # Database Engineering.
│   ├── analytics.py         # Statistical tests.
│   └── forecasting.py       # ML Models.
│
├── sql/
│   └── schema.sql           # SQL DDL.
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


