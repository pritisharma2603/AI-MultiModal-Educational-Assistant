def decide_visual_type (topic:str)-> str :
    '''
    Decide what kind of visual is best suitable for the concept
    '''
    topic = topic.lower()
    if any(word in topic for word in ["process","cycle","steps","how","Explain"]):
        return "process_diagram"
    if any(word in topic for word in ["structure","architecture","parts","anatomy"]):
        return "labeled_diagram"
    if any(word in topic for word in ["graph","trend","comparison"]):
        return "chart"
    return "no_visual"

# topics = [
#     "photosynthesis process",
#     "structure of volcano",
#     "what is democracy",
#     "population growth graph"
# ]

# for t in topics:
#     print(t, "->", decide_visual_type(t))
