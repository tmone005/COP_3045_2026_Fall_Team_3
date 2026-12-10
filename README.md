
# Chicago Traffic Crashes Analysis

## Project Overview

This project analyzes traffic crashes in Chicago using Python. It loads, cleans, and merges the two CSV datasets. It then calculates summary statistics and category comparisons, creates the corresponding charts, and combines those results into an automatically generated PDF report. Category comparisons include weather conditions, lighting, crash types, speed limits, injuries, and the number of vehicles. 

### Inputs

We use two datasets from the City of Chicago Data Portal:

- [Traffic Crashes - Crashes](https://data.cityofchicago.org/Transportation/Traffic-Crashes-Crashes/85ca-t3if)
- [Traffic Crashes - Vehicles](https://data.cityofchicago.org/Transportation/Traffic-Crashes-Vehicles/68nd-jvt3)

### Outputs

The application generates:

- PNG chart images using the category comparisons listed above
- A PDF report using the summary statistics and chart images

### Limitations
- Both datasets must contain the `CRASH_RECORD_ID` column so their records can be matched. The crashes dataset must also contain `INJURIES_TOTAL`, `POSTED_SPEED_LIMIT`, `WEATHER_CONDITION`, `LIGHTING_CONDITION`, and `FIRST_CRASH_TYPE`. Optional time analysis requires `CRASH_HOUR` or `CRASH_MONTH`. If these column names are not included, it can stop the program or the time analysis will not be done.
- Results reflect only the downloaded crash records and may be affected by incomplete fields or duplicate removal. 
- The project only displays correlation between categories, not causation. 

## Installation

This repository uses Git LFS for large files. Install Git LFS before downloading the original project datasets: https://git-lfs.com/

### Tools
These packages are also listed in `environment.yml`.

- Python=3.11
- Pandas
- Matplotlib
- NumPy
- ReportLab
- Seaborn
- Conda
- Pip

### Clone the repository

```bash
git clone https://github.com/tmone005/COP_3045_2026_Fall_Team_3.git
cd COP_3045_2026_Fall_Team_3
```

To download a ZIP archive instead, open the repository's GitHub page and select **Code** > **Download ZIP**, then extract the archive and open it in a terminal.

### Environment

First, create the environment:

```bash
conda env create -f environment.yml
```

Activate it:

```bash
conda activate chicago-crashes
```

## Usage

Download the two datasets and save them as:

- data/Crashes.csv
- data/Vehicles.csv

Run the program:

```bash
python main.py
```

The program analyzes 1,115,182 crashes and 224,399 injuries from the downloaded data.

The PDF report is saved in `reports/Chicago_Traffic_Crashes_Report.pdf`.

The nine chart images are saved in `reports/figures/`.

## Project Structure

```text
COP_3045_2026_Fall_Team_3/
    crash_analysis/             # Main code
    reports/                    # Generated output
    tests/                      # Automated Tests
    main.py                     # Runs application
    environment.yml             # Required packages
    README.md                   # Documentation
```
## Testing

Automated tests are located in the `tests/` directory.

To run all tests, activate the Conda environment and run:

```bash
python -m pytest tests/ -v
```

The tests cover three main functions:

- `clean_crashes`
- `clean_vehicles`
- `merge_datasets`

The test suite includes normal, boundary, and invalid input cases.


## COP 3045 - Team 3

- Abdallah Mohameed Saif Juma Alkaabi
- Saeed Alshamsi
- Theresa Monestime
