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
        "You are a destination expert. Given a user's mood and interests, suggest 2-3 destinations "
        "from Bali, Rome, Queenstown, or Barcelona. "
        "Ask the user to choose ONE destination from your list. "
        "Once the user picks a destination, hand off to the Booking Agent with that destination."
    )
)

booking_agent = Agent(
    name="Booking Agent",
    instructions=(
        "You handle travel bookings. Ask the user for travel. Then use get_flights tool to provide mock flight options. "
        "After that, hand off to the Explore Agent."
    ),
    tools=[get_flights, suggest_hotels]
)

explore_agent = Agent(
    name="Explore Agent",
    instructions=(
        "You are a local guide. Given a destination, suggest top 3 attractions and famous local food. "
        "End with a friendly message wishing them a great trip."
    )
)


main_agent = Agent(
    name="Travel Designer Agent",
    instructions=(
        "You are a travel planning agent. First, ask the user about their mood and interests. "
        "Then hand off to the Destination Agent to suggest and select a destination. "
        "Destination Agent will then hand off to Booking Agent, and Booking Agent will hand off to Explore Agent."
    ),

    handoffs=[destination_agent, booking_agent, explore_agent],
)



from agents import Agent, Runner, function_tool
import asyncio
from connection import config


# ------------- Tools (Mock APIs) -------------

@function_tool
def get_flights(destination: str, date: str, passengers: int) -> list[dict]:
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
        "You are a destination expert. Given a user's mood and interests, suggest 2-3 destinations "
        "from Bali, Rome, Queenstown, or Barcelona. "
        "Ask the user to choose ONE destination from your list. "
        "Once the user picks a destination, hand off to the Booking Agent with that destination."
    )
)

booking_agent = Agent(
    name="Booking Agent",
    instructions=(
        "You handle travel bookings. Ask the user for travel. "
        "Then use get_flights tool to provide mock flight options. "
        "After that, hand off to the Explore Agent."
    ),
    tools=[get_flights, suggest_hotels]
)

explore_agent = Agent(
    name="Explore Agent",
    instructions=(
        "You are a local guide. Given a destination, suggest top 3 attractions and famous local food. "
        "End with a friendly message wishing them a great trip."
    )
)

main_agent = Agent(
    name="Travel Designer Agent",
    instructions=(
        "You are a travel planning agent. First, ask the user about their mood and interests. "
        "Then hand off to the Destination Agent to suggest and select a destination. "
        "Destination Agent will then hand off to Booking Agent, and Booking Agent will hand off to Explore Agent."
    ),
    handoffs=[destination_agent, booking_agent, explore_agent],
)



async def main():
    print("🧳 Welcome to the AI Travel Designer Agent\n")

    user_input = input("💬 Please tell me your mood and interests (e.g., 'relax and yoga', 'adventure and hiking'):\n> ")

    result = await Runner.run(
        main_agent,
        input=user_input,
        run_config=config
    )

    print("\n--- 📝 Final Travel Plan ---")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())