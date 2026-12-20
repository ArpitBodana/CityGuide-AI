from cityguideai.ai.agent import ask_cityguide


response = ask_cityguide(
    city="Indore, Madhya Pradesh, India",
    question="Find tourist attractions and tell me the current weather. Suggest a one-day itinerary."
)

print("\n========== CITYGUIDE AI ==========\n")

print(response)

print("\n==================================")