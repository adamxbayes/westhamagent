# ⚒️ West Ham United Knowledge Agent ⚒️

An AI-powered expert agent with comprehensive, in-depth knowledge about West Ham United Football Club. The agent can answer questions about the club's history, players, trophies, matches, stadium, rivalries, and more!

## 🔵⚪ Features

- **Comprehensive Knowledge**: Deep knowledge of West Ham's 125+ year history
- **Player Information**: Details about legendary players from Bobby Moore to Declan Rice
- **Trophy History**: Complete records of all major honors and achievements
- **Historic Matches**: Memorable moments including the 1966 World Cup connection
- **Stadium Details**: Information about both Upton Park and London Stadium
- **Interactive Chat**: Natural conversation with context retention
- **Powered by AI**: Uses Microsoft Agent Framework with GitHub Models

## 📋 Prerequisites

- Python 3.8 or higher
- GitHub Personal Access Token (PAT) with access to GitHub Models
- Internet connection

## 🚀 Setup Instructions

### 1. Create a GitHub Personal Access Token

1. Go to [GitHub Settings > Developer Settings > Personal Access Tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Give it a descriptive name (e.g., "West Ham Agent")
4. Select scopes: You need access to GitHub Models (typically read:packages scope)
5. Generate and **copy your token** (you won't see it again!)

### 2. Install Dependencies

Navigate to the project directory and install required packages:

```bash
cd west-ham-agent
pip install -r requirements.txt
```

**Important**: The `--pre` flag is required as the Agent Framework is currently in preview.

The requirements.txt includes:
- `agent-framework-azure-ai` (with --pre flag) - Microsoft Agent Framework
- `python-dotenv` - Environment variable management

### 3. Configure Environment Variables

Create a `.env` file in the `west-ham-agent` directory:

```bash
echo "GITHUB_TOKEN=your_github_token_here" > .env
```

Replace `your_github_token_here` with your actual GitHub token.

**Example `.env` file:**
```
GITHUB_TOKEN=ghp_abc123xyz456def789ghi012jkl345mno678
```

## ▶️ Running the Agent

Run the agent with:

```bash
python west_ham_agent.py
```

You'll see a welcome message and can start asking questions about West Ham United!

## 💬 Example Questions

Try asking the agent about:

- "Tell me about Bobby Moore"
- "What trophies has West Ham won?"
- "Tell me about the 1966 World Cup connection"
- "What's the history of Upton Park?"
- "Who are West Ham's biggest rivals?"
- "Tell me about the 2023 Europa Conference League victory"
- "What is 'I'm Forever Blowing Bubbles'?"
- "Who is West Ham's all-time top scorer?"
- "Tell me about Declan Rice's time at West Ham"
- "What is The West Ham Way?"

## 🏗️ Project Structure

```
west-ham-agent/
├── west_ham_agent.py          # Main agent application
├── west_ham_knowledge.py      # Comprehensive knowledge base
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (create this)
└── README.md                  # This file
```

## 🧠 How It Works

1. **Knowledge Base**: The agent has a comprehensive knowledge base covering all aspects of West Ham United
2. **Tools**: Four specialized tools for retrieving specific information:
   - `get_west_ham_knowledge()` - General club knowledge
   - `search_player()` - Player-specific information
   - `get_trophies()` - Trophy and achievement history
   - `get_stadium()` - Stadium information

3. **AI Model**: Uses GitHub Models (GPT-4.1-mini) for intelligent, contextual responses
4. **Agent Framework**: Built with Microsoft Agent Framework for robust conversation handling

## 🎯 Technical Details

- **Model**: GPT-4.1-mini via GitHub Models (free tier available)
- **Framework**: Microsoft Agent Framework (Python)
- **API**: OpenAI-compatible API via models.github.ai
- **Context**: Maintains conversation thread for follow-up questions

## ⚙️ Configuration

You can modify the agent's behavior in `west_ham_agent.py`:

- **Model Selection**: Change `model_id` to use different GitHub Models (e.g., `gpt-4.1`, `gpt-5-mini`)
- **Agent Instructions**: Customize the personality and knowledge focus
- **Tools**: Add more specialized tools for specific queries

## 🛠️ Troubleshooting

### "GITHUB_TOKEN not found" error
- Make sure you created the `.env` file in the correct directory
- Verify your token is correctly formatted in the `.env` file
- Check that your token hasn't expired

### Installation errors
- Ensure you're using the `--pre` flag when installing agent-framework-azure-ai
- Try upgrading pip: `pip install --upgrade pip`
- Use a virtual environment to avoid conflicts

### Rate limiting
- GitHub Models free tier has rate limits
- If you hit limits, wait a few minutes or consider upgrading your access

## 📝 Notes

- The agent has knowledge up to its training data cutoff
- For the most current match results and player transfers, the agent may need updates
- The knowledge base can be extended in `west_ham_knowledge.py`

## 🤝 Contributing

Feel free to extend the knowledge base or add new tools! To add more information:

1. Edit `west_ham_knowledge.py` to add facts
2. Create new tool functions for specific queries
3. Update the agent's instructions to reflect new capabilities

## ⚽ Come On You Irons! ⚒️

Enjoy chatting with your West Ham United expert agent! Whether you're a lifelong Hammers fan or just learning about the club, this agent has the knowledge to help you explore the rich history of West Ham United Football Club.

**I'm Forever Blowing Bubbles!** 🫧
# westhamagent
