# Bed Change Time Averaging

Python script that reads a sequence of bed-change snapshot files, computes time-averaged bed elevation and shear stress (`tau`) statistics, and writes the result in Tecplot format.

## What it does

For each time step in a configured range, the script reads `bed_change_XXXXX.dat` files and computes:

- **zbar** — time-averaged bed elevation at each node
- **zrms** — RMS deviation of elevation from the mean
- **tau_bar** — time-averaged shear stress at each element
- **tau_rms** — RMS deviation of shear stress from the mean

Mesh geometry (`x`, `y`), rigidity, and triangle connectivity are taken from the first snapshot and passed through unchanged.

## Requirements

- Python 3
- [NumPy](https://numpy.org/)

```bash
pip install numpy
```

## Configuration

Edit the parameters at the top of `tau_time_ave_code.py`:

| Parameter    | Default          | Description                          |
|--------------|------------------|--------------------------------------|
| `start_time` | `8000`           | First snapshot time index            |
| `end_time`   | `9300`           | Last snapshot time index (exclusive) |
| `time_step`  | `100`            | Interval between snapshots           |
| `namewrite`  | `bed_ch_ave.dat` | Output filename                      |

Input files are expected to be named `bed_change_08000.dat`, `bed_change_08100.dat`, etc. (5-digit zero-padded time index).

## Usage

Place the input `.dat` files in the same directory as the script, then run:

```bash
python tau_time_ave_code.py
```

Output is written to `bed_ch_ave.dat` and can be opened in Tecplot or other tools that support FEBLOCK triangle zones.

## Input / output format

**Input** (`bed_change_XXXXX.dat`): mesh snapshot with node coordinates, element connectivity, bed elevation (`z`), shear stress (`tau`), and rigidity.

**Output** (`bed_ch_ave.dat`): Tecplot FEBLOCK file with nodal variables `X`, `Y`, `Zbar`, `Zrms`, `tau_bar`, `tau_rms` and cell-centered `Rigidity` on triangular elements.
