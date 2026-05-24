Features
🧠 Multi-Agent Team:
Therapist Agent: Offers empathetic support and coping strategies.
Closure Agent: Writes emotional messages users shouldn't send for catharsis.
Routine Planner Agent: Suggests daily routines for emotional recovery.
Brutal Honesty Agent: Provides direct, no-nonsense feedback on the breakup.

⚡ Parallel Execution:
Agents process inputs in coordination mode for comprehensive results.
✅ User-Friendly Interface:
Simple, intuitive UI with easy interaction and display of agent responses.
🛠️ Tech Stack
Frontend: Streamlit (Python)
AI Models: Gemini 3.0 Flash (Google Vision Model)
Text Extraction: Google's Gemini Vision model to analyze chat screenshots
Environment Variables: API keys managed with st.session_state in Streamlit

📦 Installation
Clone the Repository:
cd ai_breakup_recovery_agent
Install Dependencies:

pip install -r requirements.txt
Run the Streamlit App:

streamlit run ai_breakup_recovery_agent.py
🔑 Environment Variables

🛠️ Usage
Enter Your Feelings:
Describe how you're feeling in the text area.
Execute Agents:
Click "Get Recovery Support" to run the multi-agent team.
View Results:
Individual agent responses are displayed.
A final summary is provided by the Team Leader.
🧑‍💻 Agents Overview
Therapist Agent

Provides empathetic support and coping strategies.
Uses Gemini 3.0 Flash (Google Vision Model)
Closure Agent

Generates unsent emotional messages for emotional release.
Ensures heartfelt and authentic messages.
Routine Planner Agent

Creates a daily recovery routine with balanced activities.
Includes self-reflection, social interaction, and healthy distractions.
Brutal Honesty Agent

Offers direct, objective feedback on the breakup.
Uses factual language with no sugar-coating.
