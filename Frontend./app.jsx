import { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [doctors, setDoctors] = useState([]);
  const [appointments, setAppointments] =
    useState([]);

  const [message, setMessage] =
    useState("");

  const [transcript, setTranscript] =
    useState([]);

  const [phone, setPhone] = useState("");
  const [doctor, setDoctor] = useState("");
  const [slot, setSlot] = useState("");

  const [selectedDoctor, setSelectedDoctor] =
    useState(null);

  const [callStatus, setCallStatus] =
    useState("Disconnected");

  useEffect(() => {
    loadDoctors();
    loadAppointments();
  }, []);

  const loadDoctors = async () => {
    try {
      const res = await axios.get(
        "http://127.0.0.1:8000/doctors"
      );

      setDoctors(res.data);
    } catch (error) {
      console.error(error);
    }
  };

  const loadAppointments =
    async () => {
      try {
        const res = await axios.get(
          "http://127.0.0.1:8000/appointments"
        );

        setAppointments(res.data);
      } catch (error) {
        console.error(error);
      }
    };

  const handleDoctorChange = (
    doctorName
  ) => {
    setDoctor(doctorName);

    const doc = doctors.find(
      (d) => d.name === doctorName
    );

    setSelectedDoctor(doc);

    setSlot("");
  };

  const bookAppointment =
    async () => {
      if (
        !phone ||
        !doctor ||
        !slot
      ) {
        alert(
          "Please fill all fields"
        );

        return;
      }

      try {
        await axios.post(
          "http://127.0.0.1:8000/book",
          {
            phone,
            doctor,
            slot,
          }
        );

        setPhone("");
        setDoctor("");
        setSlot("");

        setSelectedDoctor(
          null
        );

        loadAppointments();
      } catch (error) {
        console.error(error);
      }
    };

  const cancelAppointment =
    async (phone) => {
      try {
        await axios.delete(
          `http://127.0.0.1:8000/cancel/${phone}`
        );

        loadAppointments();
      } catch (error) {
        console.error(error);
      }
    };

  const speak = (text) => {
    const speech =
      new SpeechSynthesisUtterance(
        text
      );

    speech.lang = "en-US";

    window.speechSynthesis.speak(
      speech
    );
  };

  const endCall = () => {
    window.speechSynthesis.cancel();

    setCallStatus(
      "Disconnected"
    );
  };

  const processMessage =
    async (userMessage) => {
      try {
        const res =
          await axios.post(
            "http://127.0.0.1:8000/chat",
            {
              message:
                userMessage,
            }
          );

        let aiReply = "";

        if (
          res.data.response
        ) {
          aiReply =
            res.data.response;
        } else if (
          res.data.message
        ) {
          aiReply =
            res.data.message;
        } else {
          aiReply =
            JSON.stringify(
              res.data
            );
        }

        setTranscript(
          (prev) => [
            ...prev,
            {
              role: "You",
              text: userMessage,
            },
            {
              role: "AI",
              text: aiReply,
            },
          ]
        );

        loadAppointments();

        speak(aiReply);
      } catch (error) {
        console.error(error);
      }
    };

  const startVoice = () => {
    const recognition =
      new window.webkitSpeechRecognition();

    recognition.lang =
      "en-US";

    recognition.onresult =
      async (event) => {
        const voiceText =
          event.results[0][0]
            .transcript;

        await processMessage(
          voiceText
        );
      };

    recognition.start();
  };

  const startCall =
    async () => {
      try {
        await axios.get(
          "http://127.0.0.1:8000/call/start"
        );

        setCallStatus(
          "Connected"
        );

        startVoice();
      } catch (error) {
        console.error(error);
      }
    };

  const sendMessage =
    async () => {
      if (!message) return;

      await processMessage(
        message
      );

      setMessage("");
    };

  return (
    <div className="container">
      <h1>
        🏥 Doctor AI Assistant
      </h1>

      <div className="actions">
        <button
          className="start-btn"
          onClick={startCall}
        >
          🎤 Start Call
        </button>

        <button
          className="end-btn"
          onClick={endCall}
        >
          End Call
        </button>
      </div>

      <p className="status">
        Status: {callStatus}
      </p>

      <div className="card">
        <h2>
          🎙 Live Transcript
        </h2>

        <div className="transcript-box">
          {transcript.length ===
          0 ? (
            <p>
              Waiting for
              conversation...
            </p>
          ) : (
            transcript.map(
              (
                item,
                index
              ) => (
                <div
                  key={index}
                  className={
                    item.role ===
                    "AI"
                      ? "ai-message"
                      : "user-message"
                  }
                >
                  <strong>
                    {
                      item.role
                    }
                  </strong>

                  <p>
                    {
                      item.text
                    }
                  </p>
                </div>
              )
            )
          )}
        </div>

        <input
          type="text"
          placeholder="Ask AI..."
          value={message}
          onChange={(e) =>
            setMessage(
              e.target.value
            )
          }
        />

        <button
          onClick={
            sendMessage
          }
        >
          Send
        </button>
      </div>

      <div className="card">
        <h2>
          📅 Book
          Appointment
        </h2>

        <input
          type="text"
          placeholder="Phone Number"
          value={phone}
          onChange={(e) =>
            setPhone(
              e.target.value
            )
          }
        />

        <select
          value={doctor}
          onChange={(e) =>
            handleDoctorChange(
              e.target.value
            )
          }
        >
          <option value="">
            Select Doctor
          </option>

          {doctors.map(
            (
              doc,
              index
            ) => (
              <option
                key={index}
                value={
                  doc.name
                }
              >
                {doc.name}
              </option>
            )
          )}
        </select>

        <select
          value={slot}
          onChange={(e) =>
            setSlot(
              e.target.value
            )
          }
        >
          <option value="">
            Select Slot
          </option>

          {selectedDoctor?.slots.map(
            (
              slotItem,
              index
            ) => (
              <option
                key={index}
                value={
                  slotItem
                }
              >
                {slotItem}
              </option>
            )
          )}
        </select>

        <button
          onClick={
            bookAppointment
          }
        >
          Book
          Appointment
        </button>
      </div>

      <div className="card">
        <h2>
          👨‍⚕️ Doctors &
          Available Slots
        </h2>

        {doctors.map(
          (
            doc,
            index
          ) => (
            <div
              key={index}
              className="doctor-card"
            >
              <h3>
                {doc.name}
              </h3>

              <p>
                {
                  doc.speciality
                }
              </p>

              <p>
                {doc.slots.join(
                  ", "
                )}
              </p>
            </div>
          )
        )}
      </div>

      <div className="card">
        <h2>
          ✅ Appointments
        </h2>

        {appointments.length ===
        0 ? (
          <p>
            No appointments
            yet
          </p>
        ) : (
          appointments.map(
            (
              appointment,
              index
            ) => (
              <div
                key={index}
                className="appointment-card"
              >
                <p>
                  📞{" "}
                  {
                    appointment.phone
                  }
                </p>

                <p>
                  👨‍⚕️{" "}
                  {
                    appointment.doctor
                  }
                </p>

                <p>
                  🕒{" "}
                  {
                    appointment.slot
                  }
                </p>

                <button
                  className="cancel-btn"
                  onClick={() =>
                    cancelAppointment(
                      appointment.phone
                    )
                  }
                >
                  Cancel
                  Appointment
                </button>
              </div>
            )
          )
        )}
      </div>
    </div>
  );
}

export default App;
