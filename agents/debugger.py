import ast
import re

def debug_code(code, language):
    errors = []

    if language == "Python":
        try:
            ast.parse(code)
        except SyntaxError as e:
            errors.append(f"Syntax Error at line {e.lineno}: {e.msg}")

        if re.search(r'while\s+True\s*:', code):
            if "break" not in code:
                errors.append("Possible infinite loop (while True without break)")

        assigned = re.findall(r'(\w+)\s*=', code)
        used = re.findall(r'\b([a-zA-Z_]\w*)\b', code)

        for var in used:
            if var not in assigned and var not in ['print', 'range', 'len', 'int', 'str', 'float', 'input']:
                if var.islower() and len(var) > 1:
                    errors.append(f"Variable '{var}' might be uninitialized")
                    break

    else:
        if re.search(r'while\s*\(1\)', code):
            if "break" not in code:
                errors.append("Possible infinite loop detected")

    if not errors:
        errors.append("No major errors found")

    return errors