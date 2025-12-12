from taipy.gui import Gui, notify

from scenarios.Analyse_Pharma import ModelePharma
from scenarios.Epidemic_flux import EpidemicModel
from scenarios.RC_circuit import CircuitRC
from visualisations.phase_portrait import PhasePortrait

# ==============================================================================
#                               GLOBAL STATE
# ==============================================================================

selected_scenario = "Pharma"
scenario_selector = ["Pharma", "Epidemic", "RC Circuit"]

# --- Current Display State ---
current_figure = None
current_analysis_md = ""

# --- Scenario Parameters (State Variables) ---
# PHARMA
pharma_trans_12 = 0.5
pharma_trans_21 = 0.5
pharma_elim = 0.5

# EPIDEMIC
epi_disp_1 = 0.1
epi_disp_2 = 0.1
epi_imp_21 = 0.1 # 2 vers 1
epi_imp_12 = 0.1 # 1 vers 2

# RC CIRCUIT
rc_r1 = 1000.0
rc_r2 = 1000.0
rc_rc = 1000.0
rc_c1 = 1e-6
rc_c2 = 1e-6


# ==============================================================================
#                               LOGIC & HELPERS
# ==============================================================================

def get_analysis_md(model):
    """Generates markdown string for model analysis."""
    A = model.get_matrix()
    eigvals = model.getValeurs_propres()
    stability = model.get_stability()
    eq_stability = model.get_PointEquilibre_stability()
    
    matrix_str = f"[ {A[0,0]:.2f}  {A[0,1]:.2f} ]\n[ {A[1,0]:.2f}  {A[1,1]:.2f} ]"
    eig_str = f"λ₁={eigvals[0]:.2f}, λ₂={eigvals[1]:.2f}"
    
    md = f"**System Stability:** {stability}<br/><br/>**Equilibrium:** {eq_stability}<br/><br/>**Eigenvalues:** {eig_str}<br/><br/>**Matrix A:**<br/>{matrix_str.replace(chr(10), '<br/>')}"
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
             pp = PhasePortrait(model, xlim=10, ylim=10, title=f"Real-time Simulation: {scenario}")
             state.current_figure = pp.get_plotly_figure()
             state.current_analysis_md = get_analysis_md(model)
             
    except Exception as e:
        print(f"Error updating simulation: {e}")
        notify(state, 'error', f"Simulation Error: {e}")


def load_preset(state, preset_id):
    """Loads values from the classic 4 situations."""
    scenario = state.selected_scenario
    print(f"Loading Preset {preset_id} for {scenario}")
    
    if scenario == "Pharma":
        vals = [
            (0.5, 0.5, 0.5), # Sit 1
            (0.9, 0.1, 0.5), # Sit 2
            (0.1, 0.9, 0.5), # Sit 3
            (0.5, 0.5, 0.9)  # Sit 4
        ][preset_id]
        state.pharma_trans_12 = vals[0]
        state.pharma_trans_21 = vals[1]
        state.pharma_elim = vals[2]

    elif scenario == "Epidemic":
        vals = [
             (0.1, 0.1, 0.1, 0.1),
             (0.5, 0.1, 0.1, 0.1),
             (0.1, 0.5, 0.1, 0.1),
             (0.9, 0.9, 0.9, 0.9)
        ][preset_id]
        state.epi_disp_1 = vals[0]
        state.epi_disp_2 = vals[1]
        state.epi_imp_21 = vals[2]
        state.epi_imp_12 = vals[3]
        
    elif scenario == "RC Circuit":
        # R1, R2, Rc, C1, C2
        vals = [
            (1000.0, 1000.0, 1000.0, 1e-6, 1e-6),
            (100.0, 1000.0, 1000.0, 1e-6, 1e-6),
            (1000.0, 1000.0, 1000.0, 10e-6, 1e-6),
            (5000.0, 5000.0, 5000.0, 1e-6, 1e-6)
        ][preset_id]
        state.rc_r1 = vals[0]
        state.rc_r2 = vals[1]
        state.rc_rc = vals[2]
        state.rc_c1 = vals[3]
        state.rc_c2 = vals[4]

    # Trigger update
    update_simulation(state)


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
# Multi-Scenario **Simulator** & Interactive Playground

<|layout|columns=350px 1|


<|part|class_name=sidebar-controls|
<|{selected_scenario}|selector|lov={scenario_selector}|dropdown=True|label=Select Scenario|class_name=full-width|>

### **Parameters**

<|part|visible={selected_scenario == 'Pharma'}|
**Transfert (1->2)**: <|{pharma_trans_12}|slider|min=0.0|max=2.0|step=0.05|>
**Transfert (2->1)**: <|{pharma_trans_21}|slider|min=0.0|max=2.0|step=0.05|>
**Elimination**: <|{pharma_elim}|slider|min=0.0|max=2.0|step=0.05|>
|>


<|part|visible={selected_scenario == 'Epidemic'}|
**Disparition V1**: <|{epi_disp_1}|slider|min=0.01|max=1.0|step=0.01|>
**Disparition V2**: <|{epi_disp_2}|slider|min=0.01|max=1.0|step=0.01|>
**Import (2->1)**: <|{epi_imp_21}|slider|min=0.0|max=1.0|step=0.01|>
**Import (1->2)**: <|{epi_imp_12}|slider|min=0.0|max=1.0|step=0.01|>
|>


<|part|visible={selected_scenario == 'RC Circuit'}|
**R1 (Ohms)**: <|{rc_r1}|slider|min=100|max=10000|step=100|>
**R2 (Ohms)**: <|{rc_r2}|slider|min=100|max=10000|step=100|>
**Rc (Couplage)**: <|{rc_rc}|slider|min=100|max=10000|step=100|>
**C1 (Farad)**: <|{rc_c1}|slider|min=1e-7|max=1e-5|step=1e-7|>
**C2 (Farad)**: <|{rc_c2}|slider|min=1e-7|max=1e-5|step=1e-7|>
|>

<br/>
### **Presets** (Classic Situations)
<|layout|columns=1 1|
<|Sit 1|button|on_action=load_preset|id=0|>
<|Sit 2|button|on_action=load_preset|id=1|>
<|Sit 3|button|on_action=load_preset|id=2|>
<|Sit 4|button|on_action=load_preset|id=3|>
|>

|> 

<|part|class_name=main-viz|

<|part|class_name=chart-card|
<|chart|figure={current_figure}|>

<|{current_analysis_md}|text|mode=md|>
|>

|>

|> 
"""

if __name__ == "__main__":
    Gui(page=page, css_file="dashb.css").run(dark_mode=True, port="auto")
