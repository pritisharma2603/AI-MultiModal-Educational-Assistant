import spacy
nlp = spacy.load("en_core_web_sm")

def extract_key_concepts(text:str):
    """
    Extract pedagogically relevant concepts using spaCy.
    Uses:
    - noun chunks
    - lemmatization
    - POS (Parts of Speech) filtering
    """
    doc = nlp(text)
    concepts = set()
    # 1. noun_chunks = checking nouns
    for chunk in doc.noun_chunks :
        if len(chunk.text.split()) <= 3:
            concepts.add(chunk.lemma_.lower())
    
    # 2. key verbs related to processes
    for token in doc : 
        if token.pos_ == 'VERB' and token.lemma_ in {
              "convert", "absorb", "release", "flow",
            "produce", "transform", "generate"
        }: 
            concepts.add(token.lemma_)
    
    return list(concepts)

def compute_alignment_score(explanation: str, visual_type: str) -> float:
    concepts = extract_key_concepts(explanation)

    process_signals = {"process", "step", "cycle", "flow", "conversion", "reaction"}
    structure_signals = {"structure", "part", "layer", "component","architecture"}
    chart_signals = {"trend", "increase", "decrease", "comparison", "distribution"}

    concept_set = set(concepts)

    if visual_type == "no_visual":
        return 1.0 if len(concept_set) == 0 else 0.4

    if visual_type == "process_diagram":
        return 0.9 if concept_set and process_signals else 0.5

    if visual_type == "labeled_diagram":
        return 0.9 if concept_set and structure_signals else 0.5

    if visual_type == "chart":
        return 0.9 if concept_set and chart_signals else 0.5

    return 0.6

def should_display_visual(score: float) -> bool:
    return score >= 0.7

# text = """
# Photosynthesis is a process where plants convert light energy
# into chemical energy through multiple reactions.
# """

# print("Extracted concepts:", extract_key_concepts(text))
# print("Alignment score:", compute_alignment_score(text, "process_diagram"))


        
    