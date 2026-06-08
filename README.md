# AI Workspace 🤖

My AI/LLM learning journey — building real projects
with LLMs, LangChain, RAG, and AI Agents.

## Projects

### 1. AI Incident Analyzer
Automatically analyzes error logs using LLM
and returns structured root cause analysis.

**Tech Stack:** Python, Groq API, LLaMA 3.3 70B

**What it does:**
- Accepts any error log as input
- Identifies issue and severity automatically
- Returns root cause and fix recommendations
- Estimated fix time included

**Example Output:**
```json
{
    "issue": "OutOfMemoryError",
    "severity": "CRITICAL",
    "root_cause": "Java heap space exceeded",
    "actions": ["Increase heap size", "Optimize code"],
    "estimated_fix_time": "2 hours"
}
```

## Tech Stack
- Python 3.12
- Groq API
- LLaMA 3.3 70B
- LangChain

## Setup
1. Clone this repo
2. Copy `.env.example` to `.env`
3. Add your Groq API key
4. Run the script
