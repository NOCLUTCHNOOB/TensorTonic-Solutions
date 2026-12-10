def color_to_grayscale(image: list) -> list:
    """
    Returns the luminance value of every RGB pixel.
    """
    result = []
    for H in image:
        app = []
        for W in H:
            app.append(0.299*W[0] + 0.587*W[1] + 0.114*W[2])
        result.append(app)
    return result
            