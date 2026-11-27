import os
import asyncio

from dotenv import load_dotenv

from tools import (
    check_doctor_availability,
    book_appointment,
    cancel_appointment
)

from gemini_service import ask_gemini

load_dotenv()

conversation_state = {
    "phone": "",
    "doctor": "",
    "slot": ""
}


async def process_message(text):

    text = text.lower()

    numbers = "".join(
        c for c in text
        if c.isdigit()
    )

    if len(numbers) >= 10:

        conversation_state["phone"] = (
            numbers
        )

        return (
            f"I heard {numbers}. "
            "Is that correct?"
        )

    if (
        text == "yes"
        and conversation_state["phone"]
        and not conversation_state["doctor"]
    ):

        return (
            "Which doctor would you like?"
        )

    if "sharma" in text:

        conversation_state["doctor"] = (
            "Dr Sharma"
        )

        result = (
            check_doctor_availability(
                "Dr Sharma"
            )
        )

        return (
            f"Available slots are "
            f"{result['slots']}"
        )

    if "khan" in text:

        conversation_state["doctor"] = (
            "Dr Khan"
        )

        result = (
            check_doctor_availability(
                "Dr Khan"
            )
        )

        return (
            f"Available slots are "
            f"{result['slots']}"
        )

    if "10" in text:

        conversation_state["slot"] = (
            "10:00 AM"
        )

        return (
            "Would you like me "
            "to book it?"
        )

    if (
        text == "yes"
        and conversation_state["phone"]
        and conversation_state["doctor"]
        and conversation_state["slot"]
    ):

        result = book_appointment(
            conversation_state["phone"],
            conversation_state["doctor"],
            conversation_state["slot"]
        )

        return result["message"]

    if "cancel" in text:

        result = cancel_appointment(
            conversation_state["phone"]
        )

        return result["message"]

    return ask_gemini(text)


async def main():

    print(
        "Doctor Voice Agent Started"
    )

    while True:

        user_input = input(
            "\nYou: "
        )

        if user_input == "exit":
            break

        response = (
            await process_message(
                user_input
            )
        )

        print(
            f"\nAI: {response}"
        )


if __name__ == "__main__":
    asyncio.run(main())