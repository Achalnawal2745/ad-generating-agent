# CrowdWisdomTrading: Autonomous AI Ad Factory 🚀

An end-to-end multi-agent system that researches, scripts, designs, and produces high-converting Meta Ads automatically.

## 🌟 Key Features
- **Multi-Agent Orchestration**: Powered by **CrewAI** with 4 specialized agents (Researcher, Analyst, Scriptwriter, Producer).
- **Live Market Research**: Scrapes real-time winning ads from Meta using **Apify**.
- **Dynamic Content**: Integrates unique institutional data (Google Drive) to write authoritative scripts.
- **Premium Asset Generation**:
  - **Visuals**: High-end DSLR-style photography via Pollinations AI.
  - **Voice**: Dual-provider TTS (ElevenLabs with automatic **gTTS Fallback** for 100% uptime).
- **Pro Video Rendering**: Built with **Remotion**, featuring:
  - **Dynamic Zoom (Ken Burns Effect)** for visual engagement.
  - **Synchronized Captions** (Hormozi-style) for high social media conversion.
  - **Portrait Optimization** (1080x1920) ready for Reels/TikTok/Meta.

## 🛠️ Setup & Execution

### 1. Backend Setup
```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
```

### 2. Configure Environment
Create a `.env` file with:
- `OPENROUTER_API_KEY`
- `APIFY_API_TOKEN`
- `ELEVENLABS_API_KEY`

### 3. Run the Production Pipeline
```bash
python main.py
```

### 4. Render the Final Video
```bash
cd remotion-ad-engine
npm install
npx remotion render AdVideo out/final_ad.mp4
```

## 📂 Project Structure
- `main.py`: Workflow entry point.
- `agents.py` / `tasks.py`: AI logic and agent definitions.
- `tools.py`: Custom integrations for Scraping, Image Gen, and TTS.
- `remotion-ad-engine/`: React-based video rendering engine.

---
*Created as part of the CrowdWisdomTrading AI Engineering Assignment.*
