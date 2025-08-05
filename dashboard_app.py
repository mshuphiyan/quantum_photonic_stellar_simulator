import dash
from dash import html
import base64
import os

# Initialize the Dash app
app = dash.Dash(__name__)
server = app.server

# List of output image filenames
image_files = [
    "casimir_pressure_curve.png",
    "squeezed_vacuum_wigner.png",
    "shkadov_thruster_trajectory.png",
    "quantum_clock_beacon_fidelity.png",
    "negative_energy_shell_stabilizer.png",
    "stress_energy_tensor.png",
    "wormhole_embedding_diagram.png",
    "exotic_matter_density_map.png",
    "quantum_beacon_fidelity_echo.png",
    "stabilization_bubble_energy.png",
    "casimir_wormhole_balance.png",
    "earth_wormhole_transfer.png",
    "entanglement_drift.png",
    "time_echo_consistency.png",
    "entanglement_collapse.png",
    "cosmic_brain_map.png",
    "wormhole_geometry_distortion.png",
    "earth_wormhole_transit_energy_chart.png",
    "collapse_vs_signal_echo.png",
    "wormhole_lifecycle_timeline.png"

]

# Path to output folder
OUTPUT_DIR = "output"

# Helper to base64 encode image
def encode_image(image_path):
    try:
        with open(image_path, 'rb') as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        print(f"[WARN] Image not found: {image_path}")
        return None

# Build layout with image cards
app.layout = html.Div([
    html.H1("🚀 Quantum-Photonic Stellar Propulsion Simulator", style={"textAlign": "center"}),

    html.Div([
        html.Div([
            html.H3(img_file.replace("_", " ").replace(".png", "").title(), style={"textAlign": "center"}),
            html.Img(
                src=f"data:image/png;base64,{encode_image(os.path.join(OUTPUT_DIR, img_file))}",
                style={'width': '100%', 'height': 'auto', 'border': '1px solid #ccc'}
            ) if encode_image(os.path.join(OUTPUT_DIR, img_file)) else html.P("Image missing.")
        ],
        style={
            'padding': '20px',
            'width': '45%',
            'display': 'inline-block',
            'verticalAlign': 'top'
        })
        for img_file in image_files
    ])
])

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
