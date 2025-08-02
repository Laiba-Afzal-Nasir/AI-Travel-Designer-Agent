from agents import Agent, Runner, function_tool
import asyncio
from connection import config  


# ------------- Tools (Mock APIs) -------------

@function_tool
def get_flights(destination: str) -> list[dict]:
    """Simulate flight options for a destination."""
    return [
        {"airline": "SkyJet", "price": 420, "duration": "6h"},
        {"airline": "AeroFly", "price": 390, "duration": "5h 30m"}
    ]

@function_tool
def suggest_hotels(destination: str) -> list[dict]:
    """Return hotel options for a destination."""
    return [
        {"name": "Ocean View Hotel", "price": 110, "rating": 4.4},
        {"name": "Budget Inn", "price": 75, "rating": 4.0}
    ]


destination_agent = Agent(
    name="Destination Agent",
    instructions=(
        "You are a destination expert. Given a user's mood and interests, "
        "suggest the best destination for them. Examples of interests include yoga, hiking, reading, cooking, photography, traveling, meditation, and sports. "
        "Choose from: Bali, Rome, Queenstown, or Barcelona."
    )
)

booking_agent = Agent(
    name="Booking Agent",
    instructions=(
        "You handle travel bookings. When given a destination, use tools to provide "
        "mock flight and hotel options."
    ),
    tools=[get_flights, suggest_hotels]
)

explore_agent = Agent(
    name="Explore Agent",
    instructions=(
        "You are a local guide. Given a destination, suggest top attractions and famous local food."
    )
)


main_agent = Agent(
    name="Travel Designer Agent",
    instructions=(
        "You are a travel planning agent. Ask the user for their mood and interest. "
        "Then hand off to the Destination Agent to pick a destination. "
        "Then hand off to the Booking Agent to get flights and hotels. "
        "Finally, hand off to the Explore Agent to suggest attractions and food."
    ),
    handoffs=[destination_agent, booking_agent, explore_agent],
)



async def main():
    print("🧳 Welcome to the AI Travel Designer Agent\n")
    user_input = input("💬 Please tell me your mood and interests (for example, 'relax and yoga', 'adventure and hiking', 'calm and reading'):\n> ")

    result = await Runner.run(
        main_agent,
        input=user_input,
        run_config=config
    )

    print("\n--- 📝 Final Travel Plan ---")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())