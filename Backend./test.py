from gemini_service import ask_gemini

try:
    response = ask_gemini(
        "Hello, introduce yourself in one sentence."
    )

    print("\nGemini Response:\n")
    print(response)

except Exception as error:

    print("\nError:\n")
    print(error)