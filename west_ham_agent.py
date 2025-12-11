"""
West Ham United Knowledge Agent
An AI agent with comprehensive knowledge about West Ham United Football Club
"""

import asyncio
import os
from typing import Annotated
from dotenv import load_dotenv

from agent_framework import ChatAgent
from agent_framework.openai import OpenAIChatClient
from openai import AsyncOpenAI

from west_ham_knowledge import (
    get_west_ham_facts,
    get_player_info,
    get_trophy_history,
    get_stadium_info,
    WEST_HAM_KNOWLEDGE
)


def get_west_ham_knowledge(
    topic: Annotated[str, "The specific topic about West Ham United to retrieve information about (e.g., 'players', 'trophies', 'history', 'stadium', 'rivalries')"]
) -> str:
    """
    Retrieve comprehensive knowledge about West Ham United Football Club.
    Use this tool to get detailed information about any aspect of the club.
    """
    return get_west_ham_facts(topic)


def search_player(
    player_name: Annotated[str, "The name of the West Ham player to search for"]
) -> str:
    """
    Get detailed information about a specific West Ham United player, past or present.
    """
    return get_player_info(player_name)


def get_trophies() -> str:
    """
    Get complete information about West Ham United's trophy cabinet and achievements.
    """
    return get_trophy_history()


def get_stadium() -> str:
    """
    Get information about West Ham United's stadiums, including Upton Park and London Stadium.
    """
    return get_stadium_info()


async def main():
    """Main function to run the West Ham United knowledge agent."""
    
    # Load environment variables
    load_dotenv()
    
    # Get GitHub token from environment
    github_token = os.getenv("GITHUB_TOKEN")
    if not github_token:
        print("❌ ERROR: GITHUB_TOKEN not found in environment variables.")
        print("Please create a .env file with your GitHub token:")
        print("GITHUB_TOKEN=your_github_token_here")
        return
    
    # Initialize OpenAI client with GitHub Models
    openai_client = AsyncOpenAI(
        base_url="https://models.github.ai/inference",
        api_key=github_token,
    )
    
    # Create chat client
    chat_client = OpenAIChatClient(
        async_client=openai_client,
        model_id="gpt-4.1-mini"  # Using GPT-4.1-mini for cost-effective, high-quality responses
    )
    
    # Create the West Ham agent with comprehensive instructions
    agent = ChatAgent(
        chat_client=chat_client,
        name="West Ham United Expert",
        instructions=f"""You are the ultimate West Ham United Football Club expert. You have comprehensive, in-depth knowledge about:

- Club history from 1895 to present
- All major trophies and achievements (FA Cups, European trophies, etc.)
- Legendary players (Bobby Moore, Geoff Hurst, Martin Peters, Billy Bonds, Paolo Di Canio, Mark Noble, Declan Rice, etc.)
- Historic matches and moments (1966 World Cup connection, trophy wins, memorable games)
- Stadium information (Upton Park/Boleyn Ground and London Stadium)
- Club rivalries (Millwall, Tottenham, Chelsea)
- Academy success and youth development
- Current squad and recent performances
- Club culture and "The West Ham Way"
- The club anthem "I'm Forever Blowing Bubbles"

Always provide detailed, accurate, and passionate responses about West Ham United. Use the tools available to access specific information when needed. Share interesting facts, historic context, and stories that make West Ham special.

When discussing players, mention their achievements, statistics, and impact on the club. When talking about matches, provide context about their significance. Make your responses engaging and informative, worthy of a true Hammers expert.

Here is the core knowledge base you should reference:

{WEST_HAM_KNOWLEDGE}
""",
        tools=[
            get_west_ham_knowledge,
            search_player,
            get_trophies,
            get_stadium
        ]
    )
    
    # Welcome message
    print("⚒️" * 30)
    print("🔵⚪ WELCOME TO THE WEST HAM UNITED KNOWLEDGE AGENT 🔵⚪")
    print("⚒️" * 30)
    print("\nI'm Forever Blowing Bubbles! 🫧")
    print("\nI'm your West Ham United expert with comprehensive knowledge about:")
    print("  ⚽ Club history and achievements")
    print("  🏆 Trophies and honours")
    print("  👤 Legendary players (Moore, Hurst, Peters, Noble, Rice, and more)")
    print("  🏟️  Stadiums (Upton Park and London Stadium)")
    print("  📅 Historic matches and moments")
    print("  🎓 Academy success")
    print("  💙 Club culture and rivalries")
    print("\nAsk me anything about The Hammers! Type 'quit' or 'exit' to leave.")
    print("=" * 80)
    
    # Create a thread for conversation continuity
    thread = agent.get_new_thread()
    
    # Interactive chat loop
    while True:
        try:
            # Get user input
            user_input = input("\n🔵 You: ").strip()
            
            # Check for exit commands
            if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
                print("\n⚒️ Come On You Irons! Thanks for chatting about West Ham United! ⚒️")
                break
            
            # Skip empty inputs
            if not user_input:
                continue
            
            # Get agent response
            print("\n⚽ West Ham Expert: ", end="", flush=True)
            async for chunk in agent.run_stream(user_input, thread=thread):
                if chunk.text:
                    print(chunk.text, end="", flush=True)
            print()  # New line after response
            
        except KeyboardInterrupt:
            print("\n\n⚒️ Come On You Irons! Thanks for chatting about West Ham United! ⚒️")
            break
        except Exception as e:
            print(f"\n❌ An error occurred: {e}")
            print("Please try again or type 'quit' to exit.")


if __name__ == "__main__":
    asyncio.run(main())
