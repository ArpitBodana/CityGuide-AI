from cityguideai.ai.llms import get_llm


def test_llm(provider: str):

    print(f"\nTesting {provider}...")

    try:
        llm = get_llm(provider)

        response = llm.invoke(
            "Say hello and introduce yourself in one sentence."
        )

        print("SUCCESS!")
        print("Response:", response.content)

    except Exception as e:
        print("FAILED:", str(e))


if __name__ == "__main__":

    test_llm("groq")

    test_llm("gemini")

    test_llm("ollama")