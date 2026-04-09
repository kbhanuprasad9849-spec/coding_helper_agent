def generate_hints(patterns, errors):
    hints = []

    for pattern in patterns:
        if pattern == "Nested Loops":
            hints.append("Try using hashmap to avoid nested loops")
            hints.append("Consider two-pointer approach")

        if pattern == "Recursion":
            hints.append("Try converting recursion to loop for efficiency")

        if pattern == "Stack Usage (List)":
            hints.append("Avoid linear search in stack")

    for error in errors:
        if "infinite" in error.lower():
            hints.append("Ensure loop has proper stopping condition")

        if "uninitialized" in error.lower():
            hints.append("Initialize variables before using them")

    if not hints:
        hints.append("Code looks good, try handling edge cases")

    return list(set(hints))