import re

def detect_language(code):
    if re.search(r'^\s*def\s+\w+\s*\(', code):
        return "Python"
    if re.search(r'#include\s*<', code):
        return "C/C++"
    if re.search(r'public\s+static\s+void\s+main', code):
        return "Java"
    if re.search(r'console\.log', code):
        return "JavaScript"
    return "Unknown"