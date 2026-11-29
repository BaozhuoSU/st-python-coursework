def size_band(quantity: int) -> str:
    """Classify 0–4 as small and 5 or more as large."""
    if quantity < 0:
        raise ValueError("quantity must be nonnegative")
    return "small" if quantity < 5 else "large"
