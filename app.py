from flask import Flask, render_template

app = Flask(__name__)

dosen = [
    {"nama": "Nazuarsyah, ST, MT"},
    {"nama": "Oktalia Triananda Lovita, S.ST. MT"},
    {"nama": "Atha Irrahman, S.Si., M.T"}
]

mahasiswa = [
    {"nama": "Cut Mutia", "status": "Aktif"},
    {"nama": "Dewi Ratna Sari", "status": "Aktif"},
    {"nama": "Haikal", "status": "Cuti"},
    {"nama": "Sahbudin", "status": "Aktif"},
    {"nama": "Agus Salim", "status": "Nonaktif"},
    {"nama": "Revatul Maghfirah", "status": "Aktif"},
    {"nama": "Wesy Puspita", "status": "Cuti"},
    {"nama": "Jefry Rika Nandar", "status": "Aktif"},
    {"nama": "Muhammad Yafi Azka", "status": "Aktif"},
    {"nama": "muhammad Alfarizi", "status": "Aktif"}
]

@app.route("/")
def home():
    return render_template("home.html", prodi="Ilmu Komputer")

@app.route("/profil")
def profil():
    visi = "Menjadi program studi unggul dalam bidang teknologi informasi."
    misi = [
        "Menyelenggarakan pendidikan berkualitas.",
        "Melakukan penelitian di bidang ilmu komputer.",
        "Melaksanakan pengabdian kepada masyarakat."
    ]
    return render_template("profil.html", visi=visi, misi=misi)

@app.route("/dosen")
def daftar_dosen():
    return render_template("dosen.html", dosen=dosen)

@app.route("/mahasiswa")
def daftar_mahasiswa():
    return render_template("mahasiswa.html", mahasiswa=mahasiswa)

if __name__ == "__main__":
    app.run(debug=True)
