# Ammeter Testing Framework

## Overview

This project implements a modular and configurable current measurement
testing framework based on ammeter emulators.

The system demonstrates:

-   Adapter Pattern
-   Factory Pattern
-   Configuration-driven architecture (YAML)
-   Sampling engine
-   Statistical analysis
-   Result persistence (JSON export)
-   Multi-threaded TCP emulation

------------------------------------------------------------------------

## Architecture Overview

Emulators (TCP Servers) ↓ Adapters (Unified API) ↓ Factory (Creates from
YAML) ↓ Sampler (Periodic Measurement Engine) ↓ Data Processing ↓
Statistical Analysis ↓ JSON Result Export

------------------------------------------------------------------------

## Project Structure

Ammeters/ Circutor_Ammeter.py Entes_Ammeter.py Greenlee_Ammeter.py
base_ammeter.py client.py

config/ config.yaml

ammeter_factory.py sampler.py main.py

------------------------------------------------------------------------

## Ammeter Emulators

Each ammeter runs as a TCP server in a separate daemon thread.

### Greenlee

-   Port: 5001
-   Command: MEASURE_GREENLEE -get_measurement
-   Method: Ohm's Law (I = V / R)

### ENTES

-   Port: 5002
-   Command: MEASURE_ENTES -get_data
-   Method: Hall Effect (I = B \* K)

### CIRCUTOR

-   Port: 5003
-   Command: MEASURE_CIRCUTOR -get_measurement -current
-   Method: Rogowski Coil Integration

------------------------------------------------------------------------

## Configuration (config.yaml)

Example:

testing: sampling: measurements_count: 10 sampling_frequency_hz: 2

ammeters: greenlee: port: 5001 command: "MEASURE_GREENLEE
-get_measurement"

entes: port: 5002 command: "MEASURE_ENTES -get_data"

circutor: port: 5003 command: "MEASURE_CIRCUTOR -get_measurement
-current"

------------------------------------------------------------------------

## Design Patterns Used

### Adapter Pattern

Each ammeter exposes a unified interface:

read_current()

This abstracts device-specific TCP communication.

### Factory Pattern

AmmeterFactory: - Reads configuration from YAML - Dynamically creates
ammeter instances - Removes hard-coded dependencies

------------------------------------------------------------------------

## Sampling Engine

The Sampler: - Reads sampling parameters from configuration - Executes
periodic measurements - Stores timestamped values

Sampling logic: sleep_time = 1 / sampling_frequency_hz

Each measurement: - Sends TCP command - Receives current value - Stores
value + timestamp

------------------------------------------------------------------------

## Statistical Analysis

After sampling completes, the system calculates:

-   count
-   mean
-   median
-   standard deviation
-   min
-   max

Statistics are calculated per ammeter.

------------------------------------------------------------------------

## Result Management

Each execution:

-   Generates unique run_id (timestamp-based)
-   Stores:
    -   Configuration used
    -   Raw measurement results
    -   Computed statistics
-   Saves everything to:

results\_`<run_id>`{=html}.json

This ensures traceability and reproducibility.

------------------------------------------------------------------------

## How To Run

1.  Make sure Python 3.8+ is installed.
2.  Install dependency:

pip install pyyaml

3.  Run:

python main.py

------------------------------------------------------------------------

## Execution Flow (Step-by-Step)

1.  Main starts emulator threads.
2.  Factory loads configuration from YAML.
3.  Factory creates ammeter adapter objects.
4.  Sampler reads sampling configuration.
5.  Sampler performs periodic measurements.
6.  Raw results are processed.
7.  Statistics are calculated.
8.  Results are exported to JSON file.

------------------------------------------------------------------------

## Key Improvements Implemented

-   Fixed client function to return received current value.
-   Implemented configuration-driven sampling.
-   Unified API for all ammeters.
-   Added structured statistical analysis.
-   Added persistent JSON output per run.
-   Clean separation of concerns.

------------------------------------------------------------------------

## Notes

-   Sampling strategy uses fixed measurement count and frequency.
-   The system is extensible: adding new ammeter types requires only a
    new adapter and configuration entry.
-   Designed for clarity, maintainability, and testability.
