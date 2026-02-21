def generate_educational_image(topic: str) -> str:
    """
    Fallback image generator (mocked).
    this will be Replaced with real API when billing is enabled.
    """

    print(f"[INFO] Image generation requested for: {topic}")

    placeholder_images = {
        "photosynthesis": "https://upload.wikimedia.org/wikipedia/commons/5/55/Photosynthesis_en.svg",
        "volcano": "https://upload.wikimedia.org/wikipedia/commons/6/6e/Volcano_scheme.svg"
    }

    for key in placeholder_images:
        if key in topic.lower():
            return placeholder_images[key]

    return "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ac/No_image_available.svg/480px-No_image_available.svg.png"
