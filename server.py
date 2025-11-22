from flask import Flask, request, jsonify

app = Flask(__name__)

# leaderboard globale (in memoria)
leaderboard = []

@app.route("/submit", methods=["POST"])
def submit_score():
    data = request.json
    name = data.get("name", "Anonimo")
    score = int(data.get("score", 0))
    lead = int(data.get("lead", 0))

    # aggiungi punteggio
    leaderboard.append({"name": name, "score": score, "lead": lead})
    # ordina per punteggio decrescente
    leaderboard.sort(key=lambda x: x["score"], reverse=True)

    return jsonify({"status": "ok", "leaderboard": leaderboard})

@app.route("/leaderboard", methods=["GET"])
def get_leaderboard():
    return jsonify(leaderboard)

if __name__ == "__main__":
    # avvia in locale (utile per test)
    app.run(host="0.0.0.0", port=5000)
