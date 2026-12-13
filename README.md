<<<<<<< HEAD
# CSPC-Project: Tabular data analysis (Participant 1)

Course project for Computer Science for Physics and Chemistry (UFAZ).
This part analyses two catalogues: MAGIC Gamma Telescope (gamma vs hadron showers) and GWTC-1 (gravitational-wave events).

## Data
- MAGIC Gamma Telescope (UCI): https://archive.ics.uci.edu/dataset/159/magic+gamma+telescope
  File: `data/telescope_data.csv` (19,020 rows, 10 features + class g/h)
- GWTC-1 confident events (GWOSC): https://www.gwosc.org/eventapi/html/GWTC-1-confident/
  File: `data/GWTC-1-confident.csv` (11 events)

## Setup
    conda env create -f environment.yml
    conda activate cspc

## Run
    snakemake --cores 1      # full pipeline
    pytest -v                # tests

Outputs go to `results/` and `data/processed/` (generated, not tracked by git).

## Author
Participant 1 (tabular data). Teammate: Participant 2 (signals, GW150914).
=======
Report of the project
>>>>>>> a967e78 (Reading the file)
