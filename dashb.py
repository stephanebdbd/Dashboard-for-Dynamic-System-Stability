from taipy.gui import Gui

from scenarios.Analyse_Pharma import ModelePharma
from scenarios.Epidemic_flux import EpidemicModel
from scenarios.RC_circuit import CircuitRC
from visualisations.phase_portrait import PhasePortrait

scenarios_data = {
    "Pharma": [
        ModelePharma(0.5, 0.5, 0.5), 
        ModelePharma(0.9, 0.1, 0.5), 
        ModelePharma(0.1, 0.9, 0.5), 
        ModelePharma(0.5, 0.5, 0.9)  
    ],
    "Epidemic": [
        EpidemicModel(0.1, 0.1, 0.1, 0.1),
        EpidemicModel(0.5, 0.1, 0.1, 0.1),
        EpidemicModel(0.1, 0.5, 0.1, 0.1),
        EpidemicModel(0.9, 0.9, 0.9, 0.9)
    ],
    "RC Circuit": [
        CircuitRC(1000.0, 1000.0, 1000.0, 1e-6, 1e-6),
        CircuitRC(100.0, 1000.0, 1000.0, 1e-6, 1e-6),
        CircuitRC(1000.0, 1000.0, 1000.0, 10e-6, 1e-6),
        CircuitRC(5000.0, 5000.0, 5000.0, 1e-6, 1e-6)
    ]
}

selected_scenario = "Pharma"
scenario_selector = list(scenarios_data.keys())


img_1 = None
img_2 = None
img_3 = None
img_4 = None

def generate_plots(scenario_name):
    print(f"DEBUG: Generating plots for {scenario_name}")
    models = scenarios_data[scenario_name]
    images = []
    # Generate 4 plots
    for i in range(4):
        model = models[i]
        try:
            # Create PhasePortrait
            pp = PhasePortrait(model, xlim=10, ylim=10, title=f"Situation {i+1}")
            # Get Plotly figure
            images.append(pp.get_plotly_figure())
        except Exception as e:
            print(f"Error generating plot {i}: {e}")
            images.append(None)
    return images

_init_imgs = generate_plots(selected_scenario)
img_1 = _init_imgs[0]
img_2 = _init_imgs[1]
img_3 = _init_imgs[2]
img_4 = _init_imgs[3]


def on_change(state, var_name, var_value):
    if var_name == "selected_scenario":
        print(f"Switching to {var_value}...")
        imgs = generate_plots(var_value)
        state.img_1 = imgs[0]
        state.img_2 = imgs[1]
        state.img_3 = imgs[2]
        state.img_4 = imgs[3]

page = """
# Multi-Scenario **Simulator**

<|{selected_scenario}|selector|lov={scenario_selector}|dropdown=True|label=Select Scenario|>

<|layout|columns=1 1|
<|{img_1}|chart|>
<|{img_2}|chart|>

<|{img_3}|chart|>
<|{img_4}|chart|>
|>
"""

if __name__ == "__main__":
    Gui(page=page).run(dark_mode=True, port="auto")
