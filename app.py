from flask import Flask, render_template, request

app = Flask(__name__)

def hitung_bmi(berat, tinggi_m):
    return berat / (tinggi_m ** 2)

def kategori_bmi(bmi):
    if bmi < 18.5:
        return "Kurus", "red"
    elif 18.5 <= bmi < 25:
        return "Normal", "green"
    elif 25 <= bmi < 30:
        return "Gemuk", "yellow"
    else:
        return "Obesitas", "red"

@app.route("/", methods=["GET", "POST"])
def index():
    hasil = None
    error = None
    jenis_kelamin = None

    if request.method == "POST":
        try:
            jenis_kelamin = request.form["jenis_kelamin"]
            tinggi_cm = float(request.form["tinggi"])
            berat = float(request.form["berat"])

            if tinggi_cm <= 0 or berat <= 0:
                error = "Tinggi dan berat harus lebih dari 0."
            else:
                tinggi_m = tinggi_cm / 100
                bmi = hitung_bmi(berat, tinggi_m)
                kategori, warna = kategori_bmi(bmi)

                hasil = {
                    "bmi": round(bmi, 1),
                    "kategori": kategori,
                    "warna": warna,
                    "tinggi": tinggi_cm,
                    "berat": berat,
                    "jenis_kelamin": jenis_kelamin
                }
        except ValueError:
            error = "Masukkan angka yang valid."

    return render_template("index.html", hasil=hasil, error=error, jenis_kelamin=jenis_kelamin)

if __name__ == "__main__":
    app.run(debug=True)