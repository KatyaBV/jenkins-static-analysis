def classify_risk(score):
    """Classify cybersecurity risk based on its score."""
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100")

    if score >= 75:
        return "High"

    if score >= 40:
        return "Medium"

    return "Low"


def main():
    """Run risk classification example."""
    score = 85
    print(classify_risk(score))


if __name__ == "__main__":
    main()