import streamlit as st
from utils import detect_language
from agents.analyzer import analyze_code
from agents.debugger import debug_code
from agents.explainer import explain_code
from agents.hint_generator import generate_hints
from agents.optimizer import estimate_optimization

st.set_page_config(page_title="Coding Helper Agent", layout="wide")
st.title("🤖 Coding Helper Agent")
st.markdown("Paste your code below to get patterns, bugs, explanations, hints, and optimizations.")

code_input = st.text_area("Your Code Here", height=300, placeholder="def example():\n    pass")

if st.button("Analyze Code", type="primary"):
    if not code_input.strip():
        st.warning("Please enter some code first.")
    else:
        language = detect_language(code_input)
        patterns = analyze_code(code_input, language)
        errors = debug_code(code_input, language)
        explanations = explain_code(code_input, language)
        hints = generate_hints(patterns, errors)
        complexity, opt_suggestions = estimate_optimization(patterns)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader(f"Detected Language: {language}")
            st.success("✔ Detected Patterns")
            for p in patterns:
                st.write(f"- {p}")
                
            st.error("✔ Errors")
            for e in errors:
                st.write(f"- {e}")
                
        with col2:
            st.info("✔ Explanation")
            for ex in explanations:
                st.write(f"- {ex}")
                
            st.warning("✔ Hints")
            for h in hints:
                st.write(f"- {h}")
                
            st.success("✔ Optimization")
            st.write(f"**Complexity:** {complexity}")
            for s in opt_suggestions:
                st.write(f"- {s}")