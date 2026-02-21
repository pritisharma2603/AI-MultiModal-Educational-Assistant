
def needs_visual_explanation(query: str) -> bool:
    """
    decides where a visual representation is required or not 
    based on the user query and if the visual explanation is needed the system decides and makes it
    """
    visual_keywords =[
        "diagram",
        "process",
        "architecture",
        "structure",
        "steps",
        "flow",
        "how does",
        "system",
        "layers",
        "working",
        "Illustrate",
        "figure",
        "blueprint",
        "layout" ,
        "visual",
        "explain"
    ]
    
    query_lower = query.lower()
    return any(keyword in query_lower for keyword in visual_keywords)