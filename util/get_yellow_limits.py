def get_yellow_limits():
    """
    Return predefined HSV limits for detecting yellow objects.

    These values are optimized to detect bright yellow objects
    (e.g., signs, highlighters) while excluding pale yellows
    and skin tones.

    Returns:
        lower (np.ndarray): Lower HSV bound for yellow.
        upper (np.ndarray): Upper HSV bound for yellow.
    """
    lower = np.array([23, 100, 150], dtype=np.uint8)
    upper = np.array([30, 255, 255], dtype=np.uint8)
    return lower, upper
