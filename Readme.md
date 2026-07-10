# Computational Pharmacokinetics: IV Bolus Simulator

## Overview
This repository contains a computational pharmacology tool that models drug concentration over time. It calculates and visualizes a 24-hour decay profile for a single-compartment, first-order elimination open model following an Intravenous (IV) Bolus administration.

This project was built to translate core biopharmaceutics mathematics into functional software, serving as a foundational step toward advanced high-throughput screening and data science workflows in Python.

## Project Structure
To demonstrate the transition from basic scripting to modular software engineering, this repository includes two files:

* **`pk_simulator_01.py`**: The raw mathematical engine. It takes inputs and applies the integrated rate equation to generate the time-series profile.
* **`pk_simulator_02.py`**: The production-ready software version. This file introduces professional software engineering standards, including:
  * Separation of concerns (Input/Output handled separately from the math engine).
  * `try/except` error handling for robust user input validation.
  * Type hinting and comprehensive docstrings.
  * The `__name__ == "__main__"` execution guard for safe module importing.

## Pharmacological Theory Applied
* **Volume of Distribution (Vd)**: Used to calculate the instantaneous initial plasma concentration (C0).
* **Elimination Rate Constant (Ke)**: Derived computationally from the drug's half-life to determine first-order clearance.
* **Exponential Decay**: Modeled over a 24-hour looped time series.

## How to Run Locally
1. Ensure Python 3.x is installed on your system.
2. Clone this repository.
3. Run the professional simulator from your terminal:
   ```bash
   python pk_simulator_02.py
   '''