from tools import (
    check_doctor_availability,
    book_appointment,
    cancel_appointment
)
from gemini_service import ask_gemini
class VoiceAgent:

    def __init__(self):

        self.phone = None

        self.doctor = None

        self.slot = None

    def process(self, text):

        text = text.lower()

        digits = "".join(
            c for c in text
            if c.isdigit()
        )

        if len(digits) >= 10:

            self.phone = digits

            return (
                f"I heard {digits}. "
                "Is that correct?"
            )

        if (
            text == "yes"
            and self.phone
            and not self.doctor
        ):

            return (
                "Which doctor would you like to book?"
            )

        if "sharma" in text:

            self.doctor = "Dr Sharma"

            return str(
                check_doctor_availability(
                    "Dr Sharma"
                )
            )

        if "khan" in text:

            self.doctor = "Dr Khan"

            return str(
                check_doctor_availability(
                    "Dr Khan"
                )
            )

        return ask_gemini(text)


voice_agent = VoiceAgent()