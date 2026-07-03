# B2B Lead Researcher & Outreach Copywriter Agent 🚀
### Final Capstone Project - Google & Kaggle 5-Day AI Agents Intensive Course

An autonomous, multi-agent sales qualification and hyper-personalized outreach generation system written in Python (using Google GenAI SDK) and TypeScript (using React and Express).

This system simulates a high-performance **Sales Development Representative (SDR) team**, automating deep target research, lead qualification, and personalized multi-channel outreach pitches in under 15 seconds.

---

## 🌟 Key Features

*   **Multi-Agent Collaborative Pipeline**:
    *   **Researcher Agent**: Uses **Google Search Grounding** to gather business profiles, headquarters location, competitor mapping, and discover key technical decision-makers (CTO, VP of Engineering, Founders) in real-time.
    *   **Lead Qualifier Agent**: Compares researcher findings against the agency's Ideal Customer Profile (ICP) parameters, computing a qualification score (0-100) and qualification justification.
    *   **Outreach Copywriter Agent**: Customizes sales pitches dynamically using prospect names, regional details, and competitor comparisons.
*   **Multi-Channel Pitch Synthesis**: Generates customized copy for **Cold Email**, **LinkedIn Connection Requests** (under 300 characters limit), and **Twitter/X DM Hooks**.
*   **Resilient API Rate-Limit Fallbacks**: Incorporates high-fidelity Grounded Sandbox mocks. If your Gemini API Key hits rate limits (429 errors), the CLI and Web App seamlessly continue without crashing.
*   **Modern Web Dashboard**: An interactive, dark-themed React + Vite UI showing colored ICP match badges, location/competitor tags, real decision-maker cards (linked to LinkedIn), dynamic copy-to-clipboard outreach tabs, and local report history.

---

## 🛠️ Tech Stack

*   **Core Languages**: Python 3.11+, TypeScript, Node.js
*   **AI Engine**: Google GenAI SDK (`gemini-2.5-flash` or `gemini-3.5-flash`)
*   **Grounding**: Live Google Search Grounding Tool
*   **Frontend**: React, Tailwind CSS, Lucide icons, Vite
*   **Backend API**: Express server, tsx runtime

---

## 📂 Project Structure

```
├── agent.py         # Multi-agent graph flow (Researcher -> Qualifier -> Copywriter)
├── skills.py        # Custom file-saving skill (save_lead_report)
├── server.ts        # Express backend API & local sandbox fallbacks
├── src/
│   ├── App.tsx      # React Frontend Dashboard UI
│   ├── main.tsx     # React entry point
│   └── index.css    # Global Tailwind styles
├── package.json     # Node dependencies and script commands
├── .env.example     # Environment variables blueprint
└── README.md        # Documentation
```

---

## 🚀 How to Run the Project

### 1. Pre-requisites & Key Setup
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY="your_api_key_here"
```

### 2. Run the Command-Line Agent (Python)
Install dependencies and run the agent:
```bash
pip install google-genai
python agent.py
```
Enter a target company name (e.g. *Systems Limited* or *Netflix*) to execute the pipeline and write a local Markdown report `lead_<company_name>.md`.

### 3. Run the Web Application (React + Node.js)
Install Node modules and start the development server:
```bash
npm install
npm run dev
```
Open **[http://localhost:3000](http://localhost:3000)** in your browser to interact with the visual dashboard.

---

## 📄 License
This project was built for educational purposes as part of the Google & Kaggle AI Agents Intensive Course.
