Multimodal Educational Assistant

An AI-powered educational assistant that generates structured explanations and dynamic visuals based on user queries.

The system intelligently decides whether a visual is needed using NLP-based concept extraction and alignment scoring, ensuring meaningful and relevant diagrams.
# ----------------------------------------------------------------------------------------------------------

🚀 Features : 

🧠 NLP processing using spaCy (lemmatization, POS tagging)

📝 Text generation via Pollinations API

🎨 Dynamic image generation using Stable Diffusion

📊 Rule-based intent detection (structure / process / conceptual)

✅ Alignment scoring to control visual display

🖥 Interactive Streamlit interface
# ----------------------------------------------------------------------------------------------------------


🏗 How It Works : 

1] User enters a query

2] NLP extracts key concepts

3] Intent is classified

4] Explanation is generated

5] Alignment score is computed

6] Visual is generated only if score ≥ threshold

7]bOutput displayed in Streamlit
# ----------------------------------------------------------------------------------------------------------

🛠 Tech Stack : 

1] Python

2] spaCy

3] Stable Diffusion (Diffusers)

4] Pollinations Text API

5] Streamlit
# ----------------------------------------------------------------------------------------------------------

⚙ Installation
git clone <repo-link>
cd <project-folder>
pip install -r requirements.txt
python -m spacy download en_core_web_sm
streamlit run app.py  

# ----------------------------------------------------------------------------------------------------------
⚠ Limitations :

Image generation may take time

Visual labels may not always be precise

Rule-based alignment may miss complex intent
# ----------------------------------------------------------------------------------------------------------

📌 Project Goal

To build a lightweight, explainable multimodal educational assistant that improves learning clarity through intelligent text + visual generation.

