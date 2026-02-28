# 🫀 Cardio AI Analytics Dashboard

[![Python](https://img.shields.io/badge/Python-3.10-blue.svg)](https://python.org)
[![Gradio](https://img.shields.io/badge/UI-Gradio_4.0+-orange.svg)](https://gradio.app)
[![Groq](https://img.shields.io/badge/API-Groq_Fast_Inference-black.svg)](https://groq.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

> **🚀 Live Demo Available!** > Test the application directly in your browser:  
> 👉 **[Click here to try Cardio AI on Hugging Face Spaces](https://huggingface.co/spaces/MalikShehram/Cardio-AI_Assistant)**

## 📖 Project Overview
Cardio AI Analytics is an advanced multimodal screening engine that analyzes Phonocardiogram (PCG) audio signals to detect potential cardiovascular abnormalities. By combining Digital Signal Processing (DSP) with cutting-edge Vision-Language Models (Llama 4 Scout), it provides rapid, visual, and acoustic heart health assessments.

---

## ✨ Key Features
* **Spectro-Temporal Analysis:** Automatically generates Time-Domain PCG Waveforms and Frequency-Domain Mel-Spectrograms from raw audio.
* **Multimodal AI Diagnostics:** Feeds visual spectrogram data to Llama 4 Scout Vision for advanced pattern recognition and anomaly detection.
* [cite_start]**Voice-Synthesized Reports:** Automatically converts the AI's clinical summary into playable audio using Google Text-to-Speech (gTTS)[cite: 3].
* **Clinical-Grade UI:** A beautifully customized, responsive Gradio interface segmented into logical workflow panels (Signal Acquisition, Visualizations, Results).

---

## 🧠 Architecture & Tech Stack

### 1. Frontend Interface (Gradio)
The user interface is built using **Gradio** and enhanced with custom CSS injection. It features a modern, multi-window design utilizing color psychology:
* **Input Window (Clinical Blue):** For secure audio file uploads.
* **Visualization Window (Crisp White):** High-contrast background for rendering dynamic matplotlib graphs.
* **Results Window (Diagnostic Mint):** Calming presentation of the AI's clinical summary and audio report.

### 2. Backend Processing (Python & Librosa)
[cite_start]The signal processing engine relies on `librosa` and `numpy`  to process `.wav` and `.mp3` files. The audio is converted into a Mel-Spectrogram (capped at 2000Hz, optimal for heart sounds), highly compressed to bypass API payload limits, and encoded into Base64 formats. 

### 3. AI & Evaluation Model (Llama 4 Scout Vision via Groq)
Rather than using basic audio classification, this project uses **Visual AI Reasoning**. 
1. The Base64 Spectrogram image is sent to the **meta-llama/llama-4-scout-17b-16e-instruct** model via the Groq API.
2. **Evaluation Pipeline:** The Llama Vision model acts as an expert cardiologist, "looking" at the acoustic energy distribution to identify normal vs. abnormal patterns.
3. It outputs an estimated diagnosis, lifestyle recommendations, and related medical contexts in under 2 seconds.

---

## ⚙️ Local Installation & Setup

### Prerequisites
* [cite_start]Python 3.10+ [cite: 4]
* [cite_start]FFmpeg and Libsndfile1 installed on your system[cite: 4].
* A free [Groq API Key](https://console.groq.com/).

### Method 1: Using Docker (Recommended)
[cite_start]This repository includes a `Dockerfile` optimized for audio processing[cite: 4, 5, 6].
```bash
# 1. Clone the repository
git clone [https://github.com/YOUR_USERNAME/CardioLens-AI.git](https://github.com/YOUR_USERNAME/CardioLens-AI.git)
cd CardioLens-AI

# 2. Add your API key
echo "GROQ_API_KEY=your_actual_api_key_here" > .env

# 3. Build and run the container
docker build -t cardio-ai .
docker run -p 7860:7860 --env-file .env cardio-ai
