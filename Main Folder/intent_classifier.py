def classify_intent(query:str)-> str:
    q = query.lower()
    if q.startswith(("what is","define")):
        return "DEFINE_TERM"
    if q.startswith(("explain","describe")):
        return "EXPLAIN_CONCEPT"
    
    if any(word in q for word in ["how does","how do","process"]):
        return "PROCESS"
    if any(word in q for word in ["structure","parts","diagram"]):
        return "STRUCTURE"
    if any(word in q for word in ["difference","compare","vs"]):
        return "COMPARE"
    if any(word in q for word in ["calculate","find","solve"]):
        return "NUMERICAL"
    return "FACTUAL"