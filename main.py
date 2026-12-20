import sqlite3
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Mon API IA avec Mémoire SQL")

conn = sqlite3.connect("historique.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT,
        reponse TEXT
    )
""")
conn.commit()

class Question(BaseModel):
    texte: str

@app.post("/ask")
def poser_question(question: Question):
    reponse_ia = f"Simulation : j'ai bien analysé '{question.texte}'"
    cursor.execute(
        "INSERT INTO messages (question, reponse) VALUES (?, ?)",
        (question.texte, reponse_ia)
    )
    conn.commit()
    return {"question": question.texte, "reponse": reponse_ia}

@app.get("/historique")
def voir_historique():
    cursor.execute("SELECT id, question, reponse FROM messages")
    lignes = cursor.fetchall()
    return {"total": len(lignes), "conversations": lignes}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
