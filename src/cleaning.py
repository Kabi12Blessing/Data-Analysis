# src/cleaning.py

import pandas as pd
import numpy as np


# =========================================================
# 1. Channel Validation
# =========================================================
def channel_validation(df):
    """
    Removing rows where Channel A and Channel B disagree by >70%.
    If only one channel exists, keep the row.
    """

    df = df.copy()

    # Both channels present
    both_present = df["pm2.5_cf_1"].notna() & df["pm2.5_cf_1_b"].notna()

    # Relative difference
    rel_diff = (
        np.abs(df["pm2.5_cf_1"] - df["pm2.5_cf_1_b"])
        / ((df["pm2.5_cf_1"] + df["pm2.5_cf_1_b"]) / 2)
    )

    # Drop rows where disagreement > 70%
    df = df[~(both_present & (rel_diff > 0.70))]

    return df


# =========================================================
# 2. Barkjohn EPA Correction
# =========================================================
def apply_barkjohn_correction(df):
    """
    Apply EPA Barkjohn correction for PM2.5 < 250 µg/m³.
    """

    df = df.copy()

    # Average the channels when both exist
    df["pm2.5_cf1_avg"] = df[["pm2.5_cf_1", "pm2.5_cf_1_b"]].mean(axis=1, skipna=True)

    # Apply correction only for valid range
    df["pm2.5_corrected"] = np.where(
        df["pm2.5_cf1_avg"] < 250,
        0.524 * df["pm2.5_cf1_avg"] - 0.0862 * df["humidity"] + 5.75,
        np.nan
    )

    return df


# =========================================================
# 3. Physically Impossible Values
# =========================================================
def remove_physical_outliers(df):
    """
    Remove physically impossible measurements.
    """

    df = df.copy()

    df = df[
        (df["humidity"] <= 100) &
        (df["humidity"] >= 0) &
        (df["pm2.5_corrected"] >= 0)
    ]

    return df


# =========================================================
# 4. Stuck Sensor Detection
# =========================================================
def detect_stuck_values(df, window_hours=12):
    """
    Remove periods where BOTH PM2.5 and temperature
    show zero variance for >= window_hours.
    """

    df = df.sort_values("time_stamp").copy()

    # Rolling variance
    df["pm_var"] = (
        df["pm2.5_corrected"]
        .rolling(window=window_hours, min_periods=window_hours)
        .var()
    )

    df["temp_var"] = (
        df["temperature"]
        .rolling(window=window_hours, min_periods=window_hours)
        .var()
    )

    # Identify stuck periods
    stuck = (df["pm_var"] == 0) & (df["temp_var"] == 0)

    df = df[~stuck]

    # Cleanup
    df.drop(columns=["pm_var", "temp_var"], inplace=True)

    return df


# =========================================================
# 5. Full QC Pipeline
# =========================================================
def clean_sensor_data(df):
    """
    Full Quality Control pipeline.
    """

    raw_count = len(df)

    df = channel_validation(df)
    df = apply_barkjohn_correction(df)
    df = remove_physical_outliers(df)
    df = detect_stuck_values(df)

    df.attrs["raw_rows"] = raw_count
    df.attrs["valid_rows"] = len(df)
    df.attrs["percent_valid"] = 100 * len(df) / raw_count if raw_count > 0 else 0

    return df
