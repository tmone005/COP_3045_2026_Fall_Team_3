
import pandas as pd
import pytest

from crash_analysis.data_cleaning import (
    clean_crashes,
    clean_vehicles,
    merge_datasets,
)


def make_crashes():
    return pd.DataFrame({
        "CRASH_RECORD_ID": ["A", "B"],
        "INJURIES_TOTAL": [2, 0],
        "POSTED_SPEED_LIMIT": [30, 25],
        "WEATHER_CONDITION": ["CLEAR", "RAIN"],
        "LIGHTING_CONDITION": ["DAYLIGHT", "DARKNESS"],
        "FIRST_CRASH_TYPE": ["REAR END", "ANGLE"],
    })


# Test 1: Normal crash data
def test_clean_crashes_normal():
    result = clean_crashes(make_crashes())
    assert len(result) == 2
    assert result["TOTAL_INJURIES"].tolist() == [2, 0]


# Test 2: Missing required column
def test_clean_crashes_invalid():
    data = make_crashes().drop(columns=["INJURIES_TOTAL"])
    with pytest.raises(ValueError):
        clean_crashes(data)


# Test 3: Empty vehicle dataset
def test_clean_vehicles_empty():
    data = pd.DataFrame({"CRASH_RECORD_ID": []})
    result = clean_vehicles(data)
    assert result.empty


# Test 4: Normal vehicle data
def test_clean_vehicles_normal():
    data = pd.DataFrame({
        "CRASH_RECORD_ID": ["A", "A", "B"],
        "CRASH_UNIT_ID": [1, 2, 3],
    })
    result = clean_vehicles(data)
    assert result["NUM_VEHICLES"].tolist() == [2, 1]


# Test 5: Normal dataset merge
def test_merge_datasets_normal():
    crashes = pd.DataFrame({"CRASH_RECORD_ID": ["A", "B"]})
    vehicles = pd.DataFrame({
        "CRASH_RECORD_ID": ["A"],
        "NUM_VEHICLES": [2],
    })
    result = merge_datasets(crashes, vehicles)
    assert result["NUM_VEHICLES"].tolist() == [2, 0]


# Test 6: Invalid merge input
def test_merge_datasets_invalid():
    crashes = pd.DataFrame({"CRASH_RECORD_ID": ["A"]})
    vehicles = pd.DataFrame({"WRONG_COLUMN": ["A"]})
    with pytest.raises(KeyError):
        merge_datasets(crashes, vehicles)
