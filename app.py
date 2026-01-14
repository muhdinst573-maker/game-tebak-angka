from flask import Flask, render_template, request
import random

app = Flask(__name__)

angka = random.randint(1, 10)
percobaan = 0

@app.route("/", methods=["GET", "POST"])
def game():
    global angka, percobaan
    pesan = ""

    if request.method == "POST":
        tebakan = int(request.form["tebakan"])
        percobaan += 1

        if tebakan == angka:
            pesan = f"🎉 Benar! Kamu menang dalam {percobaan} percobaan!"
            angka = random.randint(1, 10)
            percobaan = 0
        elif tebakan < angka:
            pesan = f"⬆️ Terlalu kecil! Percobaan ke-{percobaan}"
        else:
            pesan = f"⬇️ Terlalu besar! Percobaan ke-{percobaan}"

    return render_template("index.html", pesan=pesan)

app.run(host="0.0.0.0", port=5000)
