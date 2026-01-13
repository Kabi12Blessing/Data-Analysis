# Problem Set 1: Local Air Quality Analytics and Exposure Assessment

**Course:** 18-787: Data Analytics  
**Instructor:** Prof. Stewart Isaacs  
**Duration:** 2 Weeks  

## 1. What You Are Building

The goal of this problem set is to analyze PM2.5 air quality in Los Angeles County using PurpleAir sensor data and to estimate population-weighted exposure using U.S. Census demographic information.

You are required to:

* Programmatically **fetch PurpleAir sensor data using the PurpleAir API**.
* Apply **quality control and bias correction** to raw sensor measurements.
* Validate corrected measurements against **reference-grade AirNow monitors**.
* Map sensors to Census Block Groups using the **Census Geocoder API**.
* Integrate **ACS 2019-2023 demographic data** using `pandas` to compute population-weighted exposure.
* Interpret exposure disparities in a policy-relevant context.

All analysis results, figures, and interpretations must be documented in a **separate PDF report** submitted on Canvas.

## 2. Submission Overview

You will submit **two separate items**:

1.  **A ZIP file** (named `<andrewID>.zip`) containing:
    * The Jupyter Notebook (named `<andrewID>_DA_PS1.ipynb`).
    * The `src/` folder with all your Python scripts.
    * All configuration files (e.g., `requirements.txt`).
    * The generated geocoding mapping file.
2.  **A PDF report** (named `<andrewID>_DA_PS1.pdf`) uploaded separately on Canvas.

**Note:** Do **not** submit a GitHub link. Similarity detection will be applied to submitted ZIP files.

## 3. Data Sources

### APIs (Student Implemented)

* **PurpleAir API:** You must retrieve sensor data programmatically using your own API key.
* **Census Geocoder API:** Accessed via the required script (`generate_geocoding.py`) to link sensor coordinates to Census geographies.

### Provided on Canvas

The following datasets are provided to ensure consistency across submissions. **Do not re-download** these independently:
* AirNow reference-grade PM2.5 data (Validation set).
* ACS 2019-2023 5-Year demographic estimates (Census Block Group level).

## 4. Project Structure and File Roles

```text
cmu_18787_ps1_starter/
├── data/
│   ├── raw/
│   │   └── Store raw PurpleAir API responses or intermediate files
│   │
│   ├── processed/
│       └── Cleaned and analysis-ready datasets derived from raw inputs
│
├── src/
│   ├── __init__.py
│   │   Makes the src directory a Python package
│   │
│   ├── ingestion.py
│   │   Contains logic for PurpleAir API interactions,
│   │   sensor selection, cost estimation, and data retrieval
│   │
│   ├── cleaning.py
│   │   Implements quality control, Channel A/B validation,
│   │   bias correction, timestamp handling, and sensor health checks
│   │
│   ├── analytics.py
│   │   Performs validation against AirNow monitors,
│   │   data merging with Census demographics,
│   │   population-weighted exposure calculations, and correlation analysis
│   │
│   └── generate_geocoding.py
│       Script to query the Census Geocoder API and map sensors to Block Groups
│
├── <your AndrewID>_DA_PS1.ipynb
│   The primary orchestration notebook. 
│   This notebook should call functions from src/, 
│   run the pipeline step by step, and generate figures used in the report.
│
├── requirements.txt
│   Lists all Python dependencies required to run the pipeline
│
└── README.md
    This file

```

## 5. How to Use This Repository

You should not write all of your logic directly inside `<your AndrewID>_DA_PS1.ipynb`. Instead:

1. Implement reusable logic inside the `src/` modules.
2. Use `<your AndrewID>_DA_PS1.ipynb` to:
* Call those functions.
* Show intermediate results.
* Generate plots and tables.
* Provide minimal narrative context.



## 6. API Keys and Configuration

### PurpleAir API

You will need a PurpleAir API Read Key to retrieve sensor data. Create a `.env` file in the project root containing your API key.

* **Do not** hard-code API keys inside scripts or notebooks.
* The `.env` file will be used during grading to run your code.

## 7. Reproducibility Expectations

Your submission should be runnable from a clean environment using only:

* The files included in your ZIP submission.
* The datasets provided on Canvas.
* A valid PurpleAir API key (in a `.env` file).

If graders cannot reproduce your results by running your code, points may be deducted even if the final figures appear correct.

## 8. Final Notes

This problem set emphasizes **data reasoning and methodological rigor**, not just code execution. Design decisions, assumptions, and limitations should be clearly explained in your PDF report.
If a step in the analysis requires an assumption, you should state it explicitly and discuss its implications in your report.
