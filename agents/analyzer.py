import ast
import re

def analyze_code(code, language):
    patterns = []

    if language == "Python":
        try:
            tree = ast.parse(code)

            for node in ast.walk(tree):

                if isinstance(node, ast.For):
                    for child in ast.walk(node):
                        if isinstance(child, (ast.For, ast.While)) and child != node:
                            patterns.append("Nested Loops")

                if isinstance(node, ast.While):
                    for child in ast.walk(node):
                        if isinstance(child, (ast.For, ast.While)) and child != node:
                            patterns.append("Nested Loops")

                if isinstance(node, ast.FunctionDef):
                    for child_node in ast.walk(node):
                        if isinstance(child_node, ast.Call):
                            if hasattr(child_node.func, 'id') and child_node.func.id == node.name:
                                patterns.append("Recursion")

                if isinstance(node, ast.Call):
                    if hasattr(node.func, 'attr') and node.func.attr in ['append', 'pop']:
                        patterns.append("Stack Usage (List)")

        except Exception:
            patterns.append("Code parsing error")

    else:
        if re.search(r'for\s*\(.*\).*\{[^}]*for\s*\(.*\)', code, re.DOTALL):
            patterns.append("Nested Loops")

        if re.search(r'push|pop', code):
            patterns.append("Stack Usage")

    if not patterns:
        return ["Basic sequential logic"]

    return list(set(patterns))