def summarize_reviews(outcomes):
    """Summarize completed and pending reviews in this QA fixture."""
    completed = sum(outcome == "complete" for outcome in outcomes)
    return {"completed": completed, "pending": len(outcomes) - completed}
