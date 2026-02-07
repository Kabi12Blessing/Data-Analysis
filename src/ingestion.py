# src/ingestion.py

import requests
import pandas as pd
from io import StringIO

from datetime import datetime, timezone

# ============================================================
# Global PurpleAir API base
# ============================================================

PURPLEAIR_API_URL = "https://api.purpleair.com/v1/sensors"


# ============================================================
# Q1 – Cost Engineering
# ============================================================

def estimate_api_cost(
    num_sensors: int,
    num_days: int,
    num_fields: int,
    resolution: str = "hourly"
):
    """
    Estimate PurpleAir API point usage BEFORE executing queries.

    Assumes hourly resolution.
    """

    if resolution != "hourly":
        raise ValueError("PS1 only supports hourly resolution")

    hours_per_day = 24
    total_hours = num_days * hours_per_day

    estimated_points = num_sensors * total_hours * num_fields

    return {
        "num_sensors": num_sensors,
        "num_days": num_days,
        "num_fields": num_fields,
        "estimated_points": estimated_points
    }


# ============================================================
# Q1 – Sensor Metadata (cheap lookup)
# ============================================================

def fetch_sensor_metadata(sensor_indices, api_key):
    """
    Fetch metadata ONLY (cheap API call):
    - date_created
    - last_seen
    - latitude
    - longitude
    """

    if api_key is None:
        raise ValueError("PURPLEAIR_API_KEY not found")

    headers = {"X-API-Key": api_key}

    params = {
        "show_only": ",".join(str(s) for s in sensor_indices),
        "fields": "sensor_index,date_created,last_seen,latitude,longitude"
    }

    response = requests.get(
        PURPLEAIR_API_URL,
        headers=headers,
        params=params,
        timeout=30
    )
    response.raise_for_status()

    data = response.json()
    df = pd.DataFrame(data["data"], columns=data["fields"])

    return df


# ============================================================
# Q1 – Sensor Activity Validation
# ============================================================

def validate_sensor_activity(df, start_date, end_date):
    """
    Check if sensors were alive during study window.
    """

    start_ts = int(datetime(*start_date, tzinfo=timezone.utc).timestamp())
    end_ts = int(datetime(*end_date, tzinfo=timezone.utc).timestamp())

    df = df.copy()
    df["active_for_study"] = (
        (df["date_created"] <= start_ts) &
        (df["last_seen"] >= end_ts)
    )

    return df


# ============================================================
# Q1 – Dry Run (Single Sensor, 24 Hours)
# ============================================================

def dry_run_single_sensor(sensor_id: int, api_key: str):
    """
    Dry run: fetch 24 hours of hourly data for ONE sensor
    using the PurpleAir history CSV endpoint.
    """

    if api_key is None:
        raise ValueError("PURPLEAIR_API_KEY not found")

    start_ts = int(datetime(2023, 1, 10, tzinfo=timezone.utc).timestamp())
    end_ts   = int(datetime(2023, 1, 11, tzinfo=timezone.utc).timestamp())

    url = f"https://api.purpleair.com/v1/sensors/{sensor_id}/history/csv"

    params = {
        "start_timestamp": start_ts,
        "end_timestamp": end_ts,
        "average": 60,  # hourly
        "fields": (
            "pm2.5_cf_1,"
            "pm2.5_cf_1_b,"
            "pm2.5_atm,"
            "humidity,"
            "temperature,"
            "pressure"
        )
    }

    headers = {
        "X-API-Key": api_key
    }

    response = requests.get(url, params=params, headers=headers, timeout=30)
    response.raise_for_status()

    return response.text


def fetch_sensor_timeseries(sensor_id, api_key, start_ts, end_ts):
    """
    Fetch hourly PM2.5 time series for one sensor (CSV endpoint).
    Returns pandas DataFrame.
    """

    if api_key is None:
        raise ValueError("PURPLEAIR_API_KEY not found")

    url = f"https://api.purpleair.com/v1/sensors/{sensor_id}/history/csv"

    params = {
        "start_timestamp": start_ts,
        "end_timestamp": end_ts,
        "average": 60,  # hourly
        "fields": (
            "pm2.5_cf_1,"
            "pm2.5_cf_1_b,"
            "pm2.5_atm,"
            "humidity,"
            "temperature,"
            "pressure"
        )
    }

    headers = {"X-API-Key": api_key}

    r = requests.get(url, params=params, headers=headers, timeout=30)
    r.raise_for_status()

    df = pd.read_csv(StringIO(r.text))
    return df


