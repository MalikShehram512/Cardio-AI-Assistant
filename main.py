import gradio as gr
import os
from dotenv import load_dotenv

# Load API keys
load_dotenv()
from visualization import generate_visualizations
from backend import evaluate_audio

# ==========================================
# 🎨 CUSTOM CSS FOR MULTI-WINDOW UI
# ==========================================
custom_css = """
/* Global Background */
body {
    background-color: #f8fafc !important; 
    font-family: 'Inter', sans-serif !important;
}

/* 1. INPUT WINDOW (Clinical Blue) */
.input-window {
    background: linear-gradient(135deg, #f0f9ff, #e0f2fe) !important;
    border: 1px solid #bae6fd !important;
    border-radius: 16px !important;
    padding: 20px !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05) !important;
    transition: transform 0.3s ease, box-shadow 0.3s ease !important;
}
.input-window:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(186, 230, 253, 0.4) !important;
}

/* 2. VISUALIZATION WINDOW (Crisp White) */
.viz-window {
    background: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 16px !important;
    padding: 20px !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05) !important;
    transition: transform 0.3s ease !important;
}
.viz-window:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.08) !important;
}

/* 3. RESULTS WINDOW (Diagnostic Mint) */
.results-window {
    background: linear-gradient(135deg, #f0fdf4, #dcfce7) !important;
    border: 1px solid #bbf7d0 !important;
    border-radius: 16px !important;
    padding: 25px !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05) !important;
    margin-top: 10px !important;
}

/* Stylize Headings inside the panels */
h3 {
    color: #1e293b !important;
    border-bottom: 2px solid rgba(0,0,0,0.05);
    padding-bottom: 8px;
    margin-top: 0 !important;
}

/* Primary Button Upgrades */
button.primary {
    background: linear-gradient(90deg, #2563eb, #3b82f6) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    box-shadow: 0 4px 10px rgba(37, 99, 235, 0.3) !important;
    transition: all 0.2s ease !important;
}
button.primary:hover {
    background: linear-gradient(90deg, #1d4ed8, #2563eb) !important;
    box-shadow: 0 6px 15px rgba(37, 99, 235, 0.5) !important;
    transform: scale(1.02) !important;
}
"""

# ==========================================
# 🏗️ APPLICATION LAYOUT
# ==========================================
# Applying the CSS to the Blocks
with gr.Blocks(css=custom_css, title="Cardio AI Dashboard") as app:
    
    # App Header
    gr.HTML("""
        <div style="text-align: center; padding: 20px 0; margin-bottom: 10px;">
            <h1 style="color: #0f172a; font-size: 2.8em; margin: 0;">🫀 Cardio AI Analytics</h1>
            <p style="color: #64748b; font-size: 1.2em; margin-top: 5px;">Intelligent Phonocardiogram Screening & Diagnostics</p>
        </div>
    """)
    
    with gr.Row():
        
        # --- LEFT PANEL: Inputs (Blue Window) ---
        with gr.Column(scale=1, elem_classes=["input-window"]):
            gr.Markdown("### 📡 1. Signal Acquisition")
            audio_input = gr.Audio(type="filepath", label="Upload PCG Audio File")
            
            gr.HTML("<br>") # Spacing
            
            gr.Markdown("### ⚙️ 2. Execution Engine")
            btn_visualize = gr.Button("📊 1. Render Spectrograms")
            btn_evaluate = gr.Button("🧠 2. Run AI Diagnosis", variant="primary")
                
        # --- RIGHT PANEL: Visualizations (White Window) ---
        with gr.Column(scale=2, elem_classes=["viz-window"]):
            gr.Markdown("### 🔬 Spectro-Temporal Analysis")
            with gr.Tabs():
                with gr.TabItem("Time-Domain (PCG)"):
                    plot_pcg = gr.Plot(label="Amplitude vs Time", show_label=False)
                with gr.TabItem("Frequency-Domain (Mel)"):
                    plot_spectrogram = gr.Plot(label="Acoustic Energy Distribution", show_label=False)
    
    # --- BOTTOM PANEL: Results (Mint Green Window) ---
    with gr.Row():
        with gr.Column(elem_classes=["results-window"]):
            gr.Markdown("### 🩺 Llama Vision Diagnostic Report")
            with gr.Row():
                with gr.Column(scale=2):
                    text_output = gr.Textbox(
                        label="Clinical Summary & Recommendations", 
                        lines=7, 
                        interactive=False
                    )
                with gr.Column(scale=1):
                    audio_output = gr.Audio(label="Voice Synthesized Report", interactive=False)

    # --- Event Listeners (Wiring up the buttons) ---
    btn_visualize.click(
        fn=generate_visualizations, 
        inputs=audio_input, 
        outputs=[plot_pcg, plot_spectrogram]
    )
    
    btn_evaluate.click(
        fn=evaluate_audio, 
        inputs=audio_input, 
        outputs=[text_output, audio_output]
    )

if __name__ == "__main__":
    # Launch with a soft base theme, but our custom CSS will override the panel colors
    app.launch(server_name="0.0.0.0", server_port=7860, theme=gr.themes.Soft())
