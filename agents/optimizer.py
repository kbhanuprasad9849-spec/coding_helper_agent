def estimate_optimization(patterns):
    complexity = "O(1)"
    suggestions = []

    if "Nested Loops" in patterns:
        complexity = "O(n^2)"
        suggestions.append("Reduce nested loops using better approach")

    elif "Recursion" in patterns:
        complexity = "O(n) or more"
        suggestions.append("Recursion may cause stack overflow")

    else:
        complexity = "O(n)"
        suggestions.append("Efficient for most inputs")

    return complexity, suggestions