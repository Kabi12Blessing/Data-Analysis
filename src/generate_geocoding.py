# src/generate_geocoding.py

import requests
import pandas as pd
import time

GEOCODER_URL = "https://geocoding.geo.census.gov/geocoder/geographies/coordinates"


def get_block_group_geoid(lat, lon):
    """
    Query Census Geocoder and return 12-digit Census Block Group GEOID
    """
    params = {
        "x": lon,
        "y": lat,
        "benchmark": "Public_AR_Current",
        "vintage": "Current_Current",
        "format": "json"
    }

    r = requests.get(GEOCODER_URL, params=params, timeout=10)
    r.raise_for_status()
    geo = r.json()

    try:
        block_geoid = geo["result"]["geographies"]["2020 Census Blocks"][0]["GEOID"]
        block_group_geoid = block_geoid[:12]  # <-- CRITICAL LINE
        return block_group_geoid
    except (KeyError, IndexError, TypeError):
        return None


def attach_geoids(df, sleep=0.5):
    """
    Attach Census Block Group GEOID to a dataframe with latitude & longitude
    """
    df = df.copy()
    geoids = []

    for _, row in df.iterrows():
        geoid = get_block_group_geoid(row["latitude"], row["longitude"])
        geoids.append(geoid)
        time.sleep(sleep)  # be nice to Census API

    df["GEOID"] = geoids
    return df
