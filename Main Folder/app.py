import streamlit as st

from intent_classifier import classify_intent
from visual_reasoner import decide_visual_type
from alignment_scorer import compute_alignment_score,should_display_visual
from image_generator import generate_educational_image
from text_generator import generate_explanation


st.set_page_config(
    page_title="Educatonal Modal Assistant",
    layout= "centered"
)
st.title("Educational Modal Assistant")
st.write("Ask any Educational Questions (For Domains : Science , Computer , Geography) & get an Explanation with intelligent visuals.")

query = st.text_input ("Enter Your Question")

if query : 
    explanation = generate_explanation(query)
    intent = classify_intent(query)
    visual_type = decide_visual_type(query)
    alignment_score = compute_alignment_score(explanation,visual_type)
    show_visual = should_display_visual(alignment_score)
    
    st.subheader("NLP Understanding")
    st.write(f"Detected Intent: {intent}")
    st.write(f"Visual Type: {visual_type}")
    st.write(f"Alignment Score: {alignment_score:.2f}")
    
    st.subheader("Explanation")
    st.write(explanation)
    
    if show_visual:
        st.subheader(" Visual Aid ")
        img_path = generate_educational_image(query)
        st.image(img_path, caption="Generated Educational Visual")
    else:
        st.info("Visual skipped to avoid misleading representation.")
    