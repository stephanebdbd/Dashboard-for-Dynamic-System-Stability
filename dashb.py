from taipy.gui import Gui, notify

from scenarios.Analyse_Pharma import ModelePharma
from scenarios.Epidemic_flux import EpidemicModel
from scenarios.RC_circuit import CircuitRC
from visualisations.phase_portrait import PhasePortrait
from visualisations.lyapunov import LyapunovVisualizer

# ==============================================================================
#                               GLOBAL STATE
# ==============================================================================

selected_scenario = "Pharma"
scenario_selector = ["Pharma", "Epidemic", "RC Circuit"]

# --- Current Display State ---
current_figure = None
current_lyapunov_figure = None
current_analysis_md = ""

# --- Scenario Parameters (State Variables) ---
# PHARMA
pharma_trans_12 = 0.5
pharma_trans_21 = 0.1
pharma_elim = 0.2

# EPIDEMIC
epi_disp_1 = 0.2
epi_disp_2 = 0.5
epi_imp_21 = 0.1 # 2 vers 1
epi_imp_12 = 0.05 # 1 vers 2

# RC CIRCUIT
rc_r1 = 2000.0
rc_r2 = 2000.0
rc_rc = 2000.0
rc_c1 = 1e-3 # 1 mF
rc_c2 = 1e-3 # 1 mF


show_concepts = False
concepts_md = ""
try:
    with open("concepts_modsim.md", "r", encoding="utf-8") as f:
        concepts_md = f.read()
except Exception as e:
    concepts_md = f"Error loading definitions: {e}"

def open_concepts(state):
    state.show_concepts = True

def close_concepts(state):
    state.show_concepts = False

# ==============================================================================
#                               LOGIC & HELPERS
# ==============================================================================

def get_analysis_md(model):
    """Generates markdown string for model analysis."""
    A = model.get_matrix()
    eigvals = model.getValeurs_propres()
    stability = model.get_stability()
    eq_stability = model.get_PointEquilibre_stability()
    
    eig_str = f"λ₁={eigvals[0]:.2f}, λ₂={eigvals[1]:.2f}"
    
    md = f"**System Stability:** {stability}\n\n**Equilibrium:** {eq_stability}\n\n**Eigenvalues:** {eig_str}\n\n"
    return md


def update_simulation(state):
    """Re-calculates the model based on current slider values and updates valid plots."""
    scenario = state.selected_scenario
    model = None
    
    try:
        if scenario == "Pharma":
            model = ModelePharma(
                const_transfert_comp1_vers_comp2=state.pharma_trans_12,
                const_transfert_comp2_vers_comp1=state.pharma_trans_21,
                const_elimination_comp1=state.pharma_elim
            )
        elif scenario == "Epidemic":
            model = EpidemicModel(
                disparition_v1=state.epi_disp_1,
                disparition_v2=state.epi_disp_2,
                importation_v2_vers_v1=state.epi_imp_21,
                importation_v1_vers_v2=state.epi_imp_12
            )
        elif scenario == "RC Circuit":
             model = CircuitRC(
                r1=state.rc_r1,
                r2=state.rc_r2,
                r_couplage=state.rc_rc,
                c1=state.rc_c1,
                c2=state.rc_c2
             )

        if model:
             # Generate Plot
             pp = PhasePortrait(model, xlim=10, ylim=10, title=f"Phase Portrait: {scenario}")
             ly = LyapunovVisualizer(model)
             state.current_figure = pp.get_plotly_figure()
             state.current_lyapunov_figure = ly.get_plotly_figure()
             state.current_analysis_md = get_analysis_md(model)
             
    except Exception as e:
        print(f"Error updating simulation: {e}")
        notify(state, 'error', f"Simulation Error: {e}")


def on_init(state):
    update_simulation(state)

def on_change(state, var_name, var_value):
    # If the user changes any slider or the scenario selector
    if var_name in [
        "selected_scenario", 
        "pharma_trans_12", "pharma_trans_21", "pharma_elim",
        "epi_disp_1", "epi_disp_2", "epi_imp_21", "epi_imp_12",
        "rc_r1", "rc_r2", "rc_rc", "rc_c1", "rc_c2"
    ]:
        update_simulation(state)

# ==============================================================================
#                                     LAYOUT
# ==============================================================================

page = """
# **Visualizing Stability: Educational Dashboard**

<|layout|columns=350px 1|

<|part|class_name=sidebar-controls|
<|{selected_scenario}|selector|lov={scenario_selector}|dropdown=True|label=Select Scenario|class_name=full-width|>

### **Parameters**

<|part|render={selected_scenario == 'Pharma'}|
**Transfert (1->2)**: <|{pharma_trans_12}|slider|min=0.0|max=2.0|step=0.05|>
**Transfert (2->1)**: <|{pharma_trans_21}|slider|min=0.0|max=2.0|step=0.05|>
**Elimination**: <|{pharma_elim}|slider|min=0.0|max=2.0|step=0.05|>
|>

<|part|render={selected_scenario == 'Epidemic'}|
**Disparition V1**: <|{epi_disp_1}|slider|min=0.01|max=1.0|step=0.01|>
**Disparition V2**: <|{epi_disp_2}|slider|min=0.01|max=1.0|step=0.01|>
**Import (2->1)**: <|{epi_imp_21}|slider|min=0.0|max=1.0|step=0.01|>
**Import (1->2)**: <|{epi_imp_12}|slider|min=0.0|max=1.0|step=0.01|>
|>

<|part|render={selected_scenario == 'RC Circuit'}|
**R1 (Ohms)**: <|{rc_r1}|slider|min=100|max=10000|step=100|>
**R2 (Ohms)**: <|{rc_r2}|slider|min=100|max=10000|step=100|>
**Rc (Couplage)**: <|{rc_rc}|slider|min=100|max=10000|step=100|>
**C1 (Farad)**: <|{rc_c1}|slider|min=1e-5|max=5e-3|step=1e-4|>
**C2 (Farad)**: <|{rc_c2}|slider|min=1e-5|max=5e-3|step=1e-4|>
|>

<br/>
<|Concepts|button|on_action=open_concepts|class_name=full-width|>
|> 

<|part|class_name=main-viz|
<|layout|columns=1 1|
<|part|class_name=chart-card|
<|chart|figure={current_figure}|>
<|{current_analysis_md}|text|mode=md|>
|>
<|part|class_name=chart-card|
<|chart|figure={current_lyapunov_figure}|>
|>
|>
|>

|> 

<|{show_concepts}|pane|anchor=right|width=30%|
<|Concepts & Définitions|text|class_name=h2|>
<|{concepts_md}|text|mode=md|>
|>
"""

if __name__ == "__main__":
    Gui(page=page).run(dark_mode=True, port="auto")