from tools import (
    check_doctor_availability,
    handle_booking,
    handle_cancel
)

TOOLS = {
    "availability":
      check_doctor_availability,

    "book":
      handle_booking,

    "cancel":
      handle_cancel
}