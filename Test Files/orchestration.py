from intent_classifier import classify_intent
from visual_reasoner  import decide_visual_type
from alignment_scorer import compute_alignment_score,should_display_visual

def handle_query(query: str, explanation: str):
    intent = classify_intent(query)

    visual_type = decide_visual_type(query)
    alignment_score = compute_alignment_score(explanation, visual_type)

    response = {
        "intent": intent,
        "visual_type": visual_type,
        "alignment_score": alignment_score,
        "show_visual": should_display_visual(alignment_score)
    }

    return response

queries = [
    "Explain photosynthesis",
    "Define democracy",
    "Structure of volcano",
    "How does respiration happen?",
    "Difference between AI and ML"
]

for q in queries:
    print(q)
    print(handle_query(q, "Sample explanation text"))
    print("-" * 40)
