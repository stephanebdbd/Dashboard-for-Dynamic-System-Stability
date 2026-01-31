# Dynamic System Stability Dashboard

This project is an interactive educational dashboard designed to visualize the stability of dynamic systems. It leverages **Python** and **Taipy** for the user interface, and **Plotly** for interactive visualizations.

## Modeled Scenarios

The dashboard allows for the exploration of three different physical scenarios:

1.  **Pharmacokinetics (Pharma)**: A two-compartment model showing the evolution of drug concentration in blood and tissues.
2.  **Epidemic Flux (Epidemic)**: Modeling of population fluxes between two cities.
3.  **RC Circuit**: Voltage behavior in an electrical circuit with resistors and capacitors.

## Features

* **Phase Portrait**: Visualization of system trajectories based on initial conditions, including flow vectors and isoclines.
* **Lyapunov Function**: 3D visualization of the associated Lyapunov function to analyze stability.
* **Interactive Parameters**: Real-time adjustment of system constants via sliders.
* **Theoretical Concepts**: Side panel explaining key concepts (eigenvalues, equilibrium points, stability).

---

## Installation

Follow these steps to install and run the project on your machine.

### Prerequisites

* **Python 3.8** or higher installed.

### Step 1: Clone or download the project

Ensure you have the project files in a local directory.

### Step 2: Create a virtual environment (Recommended)

It is recommended to use a virtual environment to isolate project dependencies.

**Mac/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate

```

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate

```

### Step 3: Install dependencies

Install all necessary libraries listed in `requirements.txt`:

```bash
pip install -r requirements.txt

```

*If the `requirements.txt` file is missing, manually install the following packages:*

```bash
pip install taipy numpy scipy matplotlib plotly sympy

```

---

## Usage

To launch the dashboard, execute the main file `dashb.py`:

```bash
python3 dashb.py

```

The Taipy server will start, and the application will be accessible in your browser (usually at `http://127.0.0.1:5000` or another port indicated in the terminal).

## Project Structure

* `dashb.py`: Application entry point (Interface and Main Logic).
* `scenarios/`: Folder containing mathematical modeling classes (`Analyse_Pharma.py`, `Epidemic_flux.py`, `RC_circuit.py`).
* `visualisations/`: Folder containing graph generation classes (`phase_portrait.py`, `lyapunov.py`).
* `linear_system.py`: Solver engine for linear differential systems.
* `concepts_modsim.md`: Markdown file containing the theoretical definitions displayed in the application.

## Authors

* Chris BADI BUDU
* Pietro NARCISI
* Nicolas NGANDO NGENA
