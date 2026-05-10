from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Délice Cake 🍰</title>
    <style>
        body {
            font-family: Arial;
            text-align: center;
            background: #fff5f5;
        }
        h1 {
            color: #d63384;
        }
        .gallery img {
            width: 250px;
            margin: 10px;
            border-radius: 15px;
        }
        .btn {
            display: inline-block;
            padding: 12px 20px;
            background: #25D366;
            color: white;
            text-decoration: none;
            border-radius: 8px;
            margin-top: 20px;
        }
    </style>
</head>
<body>

    <h1>🍰 Délice Cake</h1>
    <p>Gâteaux faits maison pour toutes vos occasions 🎉</p>

    <h2>📸 Nos créations</h2>

    <div class="gallery">
        <img src="/static/images/cake1.jpg">
        <img src="/static/images/cake2.jpg">
        <img src="/static/images/cupcake1.jpg">
    </div>

    <h2>📋 Services</h2>
    <p>✔ Gâteaux d’anniversaire</p>
    <p>✔ Mariage</p>
    <p>✔ Cupcakes personnalisés</p>

    <h2>📱 Commander</h2>
    <a class="btn" href="https://wa.me/243000000000" target="_blank">
        Commander sur WhatsApp
    </a>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)