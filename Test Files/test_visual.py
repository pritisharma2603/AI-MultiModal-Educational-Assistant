from visual_decision import needs_visual_explanation
queries =[
    "Explain Photosyntheseis",
    "What is Newton's first law?",
    "Explain the structure of volcano",
    "Define Democracy"
]

for q in queries :
    print (q , "-> Visual Needed : ", needs_visual_explanation(q))