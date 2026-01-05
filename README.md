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
├── main.ipynb
│   The primary orchestration notebook.
│   This notebook should call functions from src/,
│   run the pipeline step by step, and generate figures used in the report
│
├── requirements.txt
│   Lists all Python dependencies required to run the pipeline
│
└── README.md
    This file
```


## 5. How to Use This Repository

You should not write all of your logic directly inside `main.ipynb`. Instead:

* Implement reusable logic inside the `src/` modules
* Use `main.ipynb` to:

  * Call those functions
  * Show intermediate results
  * Generate plots and tables
  * Provide minimal narrative context


## 6. API Keys and Configuration

You will need a PurpleAir API Read Key to retrieve sensor data.

Create a `.env` file in the project root containing your API key. This file will be used during grading to run your code. Do not hard-code API keys inside scripts or notebooks.

## 7. Reproducibility Expectations

Your submission should be runnable from a clean environment using only:

* The files included in your ZIP submission
* The datasets provided on Canvas
* A valid PurpleAir API key

If graders cannot reproduce your results by running your code, points may be deducted even if the final figures appear correct.

## 8. Final Notes

This assignment emphasizes **data reasoning and methodological rigor**, not just code execution. Design decisions, assumptions, and limitations should be clearly explained in your PDF report.

If a step in the analysis requires an assumption, you should state it explicitly and discuss its implications.


