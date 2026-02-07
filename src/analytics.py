#analytics.py
# src/analytics.py

import numpy as np
import pandas as pd


# ============================
# Error Metrics for Validation
# ============================

def compute_error_metrics(predicted, reference):
    """
    Compute error statistics between sensor measurements and reference data.

    Parameters
    ----------
    predicted : array-like
        Sensor measurements (raw or corrected)
    reference : array-like
        Reference-grade measurements (AirNow)

    Returns
    -------
    dict
        MAE, RMSE, Bias, nMAE, nRMSE
    """

    predicted = np.array(predicted)
    reference = np.array(reference)

    error = predicted - reference

    mae = np.mean(np.abs(error))
    rmse = np.sqrt(np.mean(error ** 2))
    bias = np.mean(error)

    mean_ref = np.mean(reference)

    nmae = mae / mean_ref if mean_ref != 0 else np.nan
    nrmse = rmse / mean_ref if mean_ref != 0 else np.nan

    return {
        "MAE": mae,
        "RMSE": rmse,
        "Bias": bias,
        "nMAE": nmae,
        "nRMSE": nrmse
    }


# ======================================
# Population-Weighted Exposure Calculation
# ======================================

def population_weighted_exposure(pollution, population):
    """
    Compute population-weighted exposure.

    Parameters
    ----------
    pollution : array-like
        Average PM2.5 concentration at each site
    population : array-like
        Population counts for the corresponding sites

    Returns
    -------
    float
        Population-weighted exposure
    """

    pollution = np.array(pollution)
    population = np.array(population)

    return np.sum(pollution * population) / np.sum(population)
