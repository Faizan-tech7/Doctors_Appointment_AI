import asyncio

from tools import (
    check_doctor_availability,
    book_appointment,
    cancel_appointment
)

from gemini_service import ask_gemini


conversation_state = {
    "phone": "",
    "doctor": "",
    "slot": ""
}


class DoctorVoiceAgent:

    async def process(self, text):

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
                "Which doctor would you like? "
                "Dr Sharma or Dr Khan?"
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
                f"Available slots: "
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
                f"Available slots: "
                f"{result['slots']}"
            )

        if "10" in text:

            conversation_state["slot"] = (
                "10:00 AM"
            )

            return (
                "I selected 10:00 AM. "
                "Say yes to confirm booking."
            )

        if "11" in text:

            conversation_state["slot"] = (
                "11:00 AM"
            )

            return (
                "I selected 11:00 AM. "
                "Say yes to confirm booking."
            )

        if "2" in text:

            conversation_state["slot"] = (
                "2:00 PM"
            )

            return (
                "I selected 2:00 PM. "
                "Say yes to confirm booking."
            )

        if "4" in text:

            conversation_state["slot"] = (
                "4:00 PM"
            )

            return (
                "I selected 4:00 PM. "
                "Say yes to confirm booking."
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

        if (
            "cancel" in text
            and conversation_state["phone"]
        ):

            result = cancel_appointment(
                conversation_state["phone"]
            )

            return result["message"]

        try:

            return ask_gemini(text)

        except Exception:

            return (
                "AI is temporarily busy."
            )


agent = DoctorVoiceAgent()


async def main():

    print(
        "Doctor Voice Agent Started"
    )

    while True:

        text = input("\nYou: ")

        if text.lower() == "exit":
            break

        response = (
            await agent.process(text)
        )

        print(
            f"\nAI: {response}"
        )


if __name__ == "__main__":
    asyncio.run(main())