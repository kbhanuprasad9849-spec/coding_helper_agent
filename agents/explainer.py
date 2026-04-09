import re

def explain_code(code, language):
    explanations = []

    lines = code.split('\n')

    for i, line in enumerate(lines, 1):
        stripped = line.strip()

        if not stripped:
            continue

        if language == "Python":
            if stripped.startswith('def '):
                func_name = stripped.split('(')[0].replace('def ', '')
                explanations.append(f"Line {i}: Defines function {func_name}")

            elif stripped.startswith('for '):
                explanations.append(f"Line {i}: Loop starts")

            elif stripped.startswith('while '):
                explanations.append(f"Line {i}: While loop runs until condition fails")

            elif stripped.startswith('if '):
                explanations.append(f"Line {i}: Condition check")

            elif stripped.startswith('elif '):
                explanations.append(f"Line {i}: Alternate condition check")

            elif stripped.startswith('else'):
                explanations.append(f"Line {i}: Default condition block")

            elif stripped.startswith('return'):
                explanations.append(f"Line {i}: Returns value")

            elif 'print(' in stripped:
                explanations.append(f"Line {i}: Prints output")

            elif '=' in stripped and '==' not in stripped:
                explanations.append(f"Line {i}: Variable assignment")

            else:
                explanations.append(f"Line {i}: Operation performed")

        else:
            if 'for(' in stripped or 'for (' in stripped:
                explanations.append(f"Line {i}: Loop starts")

            elif 'if(' in stripped or 'if (' in stripped:
                explanations.append(f"Line {i}: Condition check")

            elif 'printf' in stripped or 'cout' in stripped or 'console.log' in stripped:
                explanations.append(f"Line {i}: Output printed")

            else:
                explanations.append(f"Line {i}: Operation performed")

    return explanations