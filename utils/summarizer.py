def generate_summary(transcript):

    sentences = transcript.split(".")

    # Take first 3-5 sentences as a simple summary
    summary = ".".join(sentences[:5])

    return summary