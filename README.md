#Code Analyze Agent

1. Business Problem
Developers often struggle to understand large codebases quickly. Reviewing code manually for bugs, improvements, and structure is time-consuming and inefficient.

3. Possible Solution

We can manually review code or use automated tools. A smarter solution is to build an AI-powered agent that analyzes code and provides insights like bugs, suggestions, and explanations

3. Implemented Solution

I created a Code Analyze Agent using Streamlit that allows users to upload or paste code.
The agent analyzes the code and provides:

Code explanation
Bug detection
Improvement suggestions
Best practices recommendations

4. Tech Stack Used

-> Language: Python
-> Framework: Streamlit
-> Libraries: OpenAI / LLM APIs, os
-> Tools: VS Code, GitHub

5. Architecture Diagram
+----------------------+
                |      User (Browser)  |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |   Streamlit Frontend |
                | (Input + Display UI) |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |   Backend Logic      |
                | (Python Processing)  |
                +----------+-----------+
                           |
        +------------------+------------------+
        |                                     |
        v                                     v
+---------------------+           +------------------------+
| Code Parser Module  |           |   AI Model (LLM API)   |
| (AST / Regex)       |           | (OpenAI / Gemini etc.) |
+----------+----------+           +-----------+------------+
           |                                  |
           +---------------+------------------+
                           |
                           v
                +----------------------+
                |   Analysis Engine    |
                | (Combine Results)    |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |  Output Generator    |
                | (Suggestions + Score)|
                +----------+-----------+
                           |
                           v
                +----------------------+
                | Streamlit UI Display |
                +----------------------+

6. How to Run Locally:
git clone <https://github.com/kbhanuprasad9849-spec/coding_helper_agent.git>
cd file-organizer-agent
pip install -r requirements.txt
streamlit run app.py

7. References and Resources Used

-> Python Official Documentation – https://docs.python.org/3/

-> Streamlit Documentation – https://docs.streamlit.io/

-> OpenAI / LLM Documentation
-> YouTube Tutorials on AI Agents
-> ChatGPT (for guidance and debugging)

8. Recording:
[Watch Demo Video](https://youtu.be/vC9kYnFLvMw)

9. Screenshots
🔹 User Interface
<img width="1857" height="844" alt="Screenshot 2026-04-09 154307" src="https://github.com/user-attachments/assets/af3520b3-3bc8-4099-b769-3383a58f08b9" />

🔹 Output
<img width="1647" height="841" alt="Screenshot 2026-04-09 154149" src="https://github.com/user-attachments/assets/0e27baa6-5345-414e-9ca5-7a8ec63d731d" />


10. Problems Faced & Solutions
Problem: API key not working or authentication errors
Solution: Properly configured environment variables and verified API key
Problem: Code analysis responses were too generic
Solution: Improved prompt engineering for better and specific outputs
Problem: Streamlit UI not updating dynamically
Solution: Used proper state management and refresh handling
Problem: Handling multiple programming languages
Solution: Added flexible input handling and generalized prompts
Problem: Slow response from AI model
Solution: Optimized prompt size and reduced unnecessary context
Problem: Deployment issues
Solution: Ensured correct dependencies in requirements.txt and tested locally before deployment
