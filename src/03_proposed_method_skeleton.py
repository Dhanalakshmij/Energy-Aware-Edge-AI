def proposed_method(features, context):
    """
    Replace this skeleton with the repository-specific novelty.
    Context may include quality, uncertainty, latency, battery, or reliability.
    """
    score=sum(features)/len(features)
    adjustment=1.0 + 0.05*context
    return score*adjustment

print("Proposed output:",proposed_method([1.0,1.2,.9],0.5))
