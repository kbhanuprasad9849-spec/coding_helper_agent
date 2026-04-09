import sys
from utils import detect_language
from agents.analyzer import analyze_code
from agents.debugger import debug_code
from agents.explainer import explain_code
from agents.hint_generator import generate_hints
from agents.optimizer import estimate_optimization

def run_agent_pipeline(code):
    language = detect_language(code)
    
    patterns = analyze_code(code, language)
    errors = debug_code(code, language)
    explanations = explain_code(code, language)
    hints = generate_hints(patterns, errors)
    complexity, opt_suggestions = estimate_optimization(patterns)
    
    print(f"Detected Language: {language}\n")
    print("✔ Detected Patterns:")
    for p in patterns:
        print(f"  - {p}")
        
    print("\n✔ Errors:")
    for e in errors:
        print(f"  - {e}")
        
    print("\n✔ Explanation:")
    for ex in explanations:
        print(f"  - {ex}")
        
    print("\n✔ Hint:")
    for h in hints:
        print(f"  - {h}")
        
    print("\n✔ Optimization:")
    print(f"  - Estimated Time Complexity: {complexity}")
    for s in opt_suggestions:
        print(f"  - {s}")

if __name__ == "__main__":
    print("--- Coding Helper Agent ---")
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        with open(file_path, 'r') as f:
            code = f.read()
        run_agent_pipeline(code)
    else:
        print("Enter your code below (Press CTRL+D on Linux/Mac or CTRL+Z on Windows to run):\n")
        code = sys.stdin.read()
        run_agent_pipeline(code)