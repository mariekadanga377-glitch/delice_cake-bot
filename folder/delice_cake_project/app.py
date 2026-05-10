from flask import Flask, request, render_template_string
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

# 🤖 Assistant IA simple
def assistant(msg):
    msg = msg.lower()

    if "bonjour" in msg or "salut" in msg:
        return "Bonjour 😊 bienvenue chez Délice Cake 🍰"

    elif "prix" in msg:
        return "🍰 Prix:\n- Petit: 1000 FC\n- Moyen: 3000 FC\n- Grand: 5000 FC"

    elif "commande" in msg:
        return "📦 Envoie : type + taille + date 📅"

    elif "livraison" in msg:
        return "🚚 Livraison disponible à Kinshasa"

    elif "contact" in msg:
        return "📞 WhatsApp: +243 XXX XXX XXX"

    elif "merci" in msg:
        return "🙏 Avec plaisir 😊"

    else:
        return "🤖 Je peux aider avec : prix, commande, livraison, contact"

# 🌐 SITE WEB
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Délice Cake AI</title>
</head>
<body>
    <h1>🍰 Délice Cake Assistant</h1>

    <form method="POST">
        <input name="message" placeholder="Écris ici..." />
        <button type="submit">Envoyer</button>
    </form>

    {% if response %}
        <h3>🤖 Réponse :</h3>
        <p>{{ response }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    response = None
    if request.method == "POST":
        msg = request.form["message"]
        response = assistant(msg)

    return render_template_string(HTML, response=response)

# 📱 WHATSAPP BOT
@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    msg = request.form.get("Body")

    reply = assistant(msg)

    response = MessagingResponse()
    response.message(reply)

    return str(response)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)