import json

# Load doctors data

with open(
    "doctors.json",
    "r"
) as file:

    doctors = json.load(file)

# Store appointments

appointments = []


def check_doctor_availability(
    doctor_name
):
    """
    Return slots for a doctor
    """

    for doctor in doctors:

        if (
            doctor["name"].lower()
            == doctor_name.lower()
        ):

            return {
                "doctor": doctor["name"],
                "speciality": doctor["speciality"],
                "slots": doctor["slots"]
            }

    return {
        "message":
        "Doctor not found"
    }


def book_appointment(
    phone,
    doctor,
    slot
):
    """
    Book appointment
    """

    appointment = {
        "phone": phone,
        "doctor": doctor,
        "slot": slot
    }

    appointments.append(
        appointment
    )

    return {
        "status": "success",
        "message":
        "Appointment booked successfully",
        "appointment":
        appointment
    }


def cancel_appointment(
    phone
):
    """
    Cancel appointment
    """

    global appointments

    found = False

    updated = []

    for appointment in appointments:

        if (
            appointment["phone"]
            == phone
        ):
            found = True

        else:
            updated.append(
                appointment
            )

    appointments = updated

    if found:

        return {
            "status": "success",
            "message":
            "Appointment cancelled successfully"
        }

    return {
        "status": "failed",
        "message":
        "No appointment found"
    }


def get_all_appointments():
    """
    Get all appointments
    """

    return appointments

def handle_booking(
    phone,
    doctor,
    slot
):
    return book_appointment(
        phone,
        doctor,
        slot
    )
    
def handle_cancel(
    phone
):
    return cancel_appointment(
        phone
    )    