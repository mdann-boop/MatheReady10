"use client"

import { useEffect, useState } from "react"

type Task = {
  id: number
  topic: string
  question: string
  hint: string
}

export default function Home() {
  const [task, setTask] = useState<Task | null>(null)
  const [answer, setAnswer] = useState("")
  const [feedback, setFeedback] = useState("")
  const [loading, setLoading] = useState(false)

  const [xp, setXp] = useState(0)
  const [streak, setStreak] = useState(0)
  const [level, setLevel] = useState(1)

  async function loadTask() {
    try {
      setLoading(true)

      const res = await fetch("http://127.0.0.1:8010/task")
      const data = await res.json()

      setTask(data)
      setAnswer("")
      setFeedback("")
    } catch (error) {
      console.error(error)
      setFeedback("Serverfehler")
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadTask()
  }, [])

  async function checkAnswer() {
    if (!task) return

    try {
      const res = await fetch("http://127.0.0.1:8010/check", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          task_id: task.id,
          user_answer: answer,
        }),
      })

      const data = await res.json()

      if (data.correct) {
        setFeedback("✅ Richtig!")

        const newXp = xp + 10
        setXp(newXp)

        setStreak(streak + 1)

        setLevel(Math.floor(newXp / 50) + 1)

        setTimeout(() => {
          loadTask()
        }, 1200)
      } else {
        setFeedback("❌ Falsch — Tipp: " + data.hint)
      }
    } catch (error) {
      console.error(error)
      setFeedback("Fehler beim Prüfen")
    }
  }

  return (
    <main
      style={{
        minHeight: "100vh",
        background: "#0f172a",
        color: "white",
        padding: "40px",
        fontFamily: "Arial",
      }}
    >
      <div
        style={{
          maxWidth: "700px",
          margin: "0 auto",
        }}
      >
        <h1
          style={{
            fontSize: "42px",
            fontWeight: "bold",
            marginBottom: "10px",
          }}
        >
          📘 Mathe Ready 10
        </h1>

        <p
          style={{
            color: "#94a3b8",
            marginBottom: "30px",
          }}
        >
          Dein KI-Mathetrainer
        </p>

        <div
          style={{
            display: "flex",
            gap: "15px",
            marginBottom: "30px",
            flexWrap: "wrap",
          }}
        >
          <div
            style={{
              background: "#1e293b",
              padding: "15px",
              borderRadius: "14px",
              minWidth: "120px",
            }}
          >
            <div style={{ color: "#94a3b8", fontSize: "14px" }}>XP</div>
            <div style={{ fontSize: "24px", fontWeight: "bold" }}>
              {xp}
            </div>
          </div>

          <div
            style={{
              background: "#1e293b",
              padding: "15px",
              borderRadius: "14px",
              minWidth: "120px",
            }}
          >
            <div style={{ color: "#94a3b8", fontSize: "14px" }}>
              Streak
            </div>
            <div style={{ fontSize: "24px", fontWeight: "bold" }}>
              🔥 {streak}
            </div>
          </div>

          <div
            style={{
              background: "#1e293b",
              padding: "15px",
              borderRadius: "14px",
              minWidth: "120px",
            }}
          >
            <div style={{ color: "#94a3b8", fontSize: "14px" }}>
              Level
            </div>
            <div style={{ fontSize: "24px", fontWeight: "bold" }}>
              {level}
            </div>
          </div>
        </div>

        <div
          style={{
            background: "#1e293b",
            borderRadius: "20px",
            padding: "30px",
            boxShadow: "0 0 20px rgba(0,0,0,0.3)",
          }}
        >
          {loading ? (
            <h2>Lade Aufgabe...</h2>
          ) : (
            <>
              <div
                style={{
                  marginBottom: "15px",
                  color: "#38bdf8",
                  fontWeight: "bold",
                }}
              >
                {task?.topic}
              </div>

              <h2
                style={{
                  fontSize: "30px",
                  marginBottom: "25px",
                }}
              >
                {task?.question}
              </h2>

              <input
                type="text"
                value={answer}
                onChange={(e) => setAnswer(e.target.value)}
                placeholder="Deine Antwort..."
                style={{
                  width: "100%",
                  padding: "16px",
                  borderRadius: "12px",
                  border: "none",
                  fontSize: "18px",
                  marginBottom: "20px",
                  outline: "none",
                  background: "#334155",
                  color: "white",
                }}
              />

              <button
                onClick={checkAnswer}
                style={{
                  width: "100%",
                  padding: "16px",
                  borderRadius: "12px",
                  border: "none",
                  background: "#22c55e",
                  color: "white",
                  fontSize: "18px",
                  fontWeight: "bold",
                  cursor: "pointer",
                }}
              >
                Antwort prüfen
              </button>

              {feedback && (
                <div
                  style={{
                    marginTop: "20px",
                    background: "#334155",
                    padding: "15px",
                    borderRadius: "12px",
                    fontSize: "18px",
                  }}
                >
                  {feedback}
                </div>
              )}

              <div
                style={{
                  marginTop: "25px",
                  color: "#94a3b8",
                  fontSize: "15px",
                }}
              >
                💡 Strategischer Hinweis:
                <br />
                {task?.hint}
              </div>
            </>
          )}
        </div>
      </div>
    </main>
  )
}