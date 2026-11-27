from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from voice_service import (voice_agent)
from gemini_service import ask_gemini
from tools import (
    doctors,
    appointments,
    check_doctor_availability,
    book_appointment,
    cancel_appointment
)

from tools import (
    doctors,
    appointments,
    check_doctor_availability,
    book_appointment,
    cancel_appointment
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Booking(BaseModel):
    phone: str
    doctor: str
    slot: str


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message":
        "Backend Running"
    }


@app.get("/doctors")
def get_doctors():
    return doctors


@app.get("/appointments")
def get_appointments():
    return appointments


@app.get("/call/start")
def start_call():

    return {
        "status": "connected",
        "message": "Voice agent ready"
    }


@app.post("/book")
def book(data: Booking):

    return book_appointment(
        data.phone,
        data.doctor,
        data.slot
    )


@app.delete("/cancel/{phone}")
def cancel(phone: str):

    return cancel_appointment(
        phone
    )


caller_phone = ""

conversation_state = {
    "phone": "",
    "doctor": "",
    "slot": ""
}
@app.post("/voice")
def voice(data: ChatRequest):

    response = voice_agent.process(
        data.message
    )

    return {
        "response": response
    }

@app.post("/chat")
def chat(data: ChatRequest):

    global caller_phone
    global conversation_state

    text = data.message.lower()

    # Phone Number

    numbers = "".join(
        c for c in text
        if c.isdigit()
    )

    if len(numbers) >= 10:

        conversation_state["phone"] = (
            numbers
        )

        caller_phone = numbers

        return {
            "response":
            f"I heard {numbers}. Is that correct?"
        }

    # Confirmation

    if (
        text == "yes"
        and conversation_state["phone"]
    ):

        return {
            "response":
            "Which doctor would you like to book? Dr Sharma or Dr Khan?"
        }

    # Doctor Selection

    if "sharma" in text:

        conversation_state["doctor"] = (
            "Dr Sharma"
        )

        available = (
            check_doctor_availability(
                "Dr Sharma"
            )
        )

        return {
            "response":
            f"Available slots: {available['slots']}"
        }

    if "khan" in text:

        conversation_state["doctor"] = (
            "Dr Khan"
        )

        available = (
            check_doctor_availability(
                "Dr Khan"
            )
        )

        return {
            "response":
            f"Available slots: {available['slots']}"
        }

    # Slot Selection

    if "10" in text:
        conversation_state["slot"] = (
            "10:00 AM"
        )

        return {
            "response":
            "Would you like me to book this appointment?"
        }

    if "11" in text:
        conversation_state["slot"] = (
            "11:00 AM"
        )

        return {
            "response":
            "Would you like me to book this appointment?"
        }

    if "2" in text:
        conversation_state["slot"] = (
            "2:00 PM"
        )

        return {
            "response":
            "Would you like me to book this appointment?"
        }

    if "4" in text:
        conversation_state["slot"] = (
            "4:00 PM"
        )

        return {
            "response":
            "Would you like me to book this appointment?"
        }

    # Booking
    print("BOOKING STATE:")
    print(conversation_state)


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

        return {
            "response":
            result["message"]
        }

    # Cancellation

    if (
        "cancel" in text
        and conversation_state["phone"]
    ):

        result = cancel_appointment(
            conversation_state["phone"]
        )

        return {
            "response":
            result["message"]
        }

    # Gemini Fallback

    try:

        response = ask_gemini(
            data.message
        )

        return {
            "response":
            response
        }

    except Exception as error:

        error_text = str(error)

        if "429" in error_text:

            return {
                "response":
                "AI is temporarily busy. Please wait a minute and try again."
            }

        return {
            "response":
            f"Error: {error_text}"
        }
        
        
