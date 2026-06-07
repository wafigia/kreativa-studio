from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "ganti-dengan-secret-key-kamu"

SERVICES = [
    {
        "id": 1,
        "icon": "🌐",
        "title": "Pembuatan Website",
        "desc": "Website profesional, responsif, dan cepat untuk bisnis kamu. Landing page, toko online, company profile — semua bisa.",
        "price": "Mulai Rp 500.000",
        "features": ["Desain custom", "Mobile-friendly", "Domain & hosting support", "Revisi hingga puas"]
    },
    {
        "id": 2,
        "icon": "✏️",
        "title": "Desain Logo",
        "desc": "Logo unik yang mencerminkan identitas brand kamu. Dikirim dalam format PNG, SVG, dan PDF siap cetak.",
        "price": "Mulai Rp 150.000",
        "features": ["3 konsep awal", "Format lengkap", "Hak cipta penuh", "Revisi 3x"]
    },
    {
        "id": 3,
        "icon": "📸",
        "title": "Feed Instagram",
        "desc": "Tampilan feed Instagram yang estetik dan konsisten. Konten visual yang bikin followers betah scroll.",
        "price": "Mulai Rp 200.000",
        "features": ["Tema konsisten", "9–12 template post", "Caption copywriting", "Story template bonus"]
    },
    {
        "id": 4,
        "icon": "🎨",
        "title": "Branding Package",
        "desc": "Paket lengkap identitas brand: logo, warna, tipografi, dan panduan penggunaan brand.",
        "price": "Mulai Rp 750.000",
        "features": ["Logo + variasi", "Brand guideline", "Color palette", "Font pairing"]
    },
]


PORTFOLIO = [
    {"title": "Toko Online Hijab", "category": "Website", "img": "porto1.jpg"},
    {"title": "Logo Cafe Kopi Lokal", "category": "Logo", "img": "porto2.jpg"},
    {"title": "Feed UMKM Kuliner", "category": "Instagram", "img": "porto3.jpg"},
    {"title": "Landing Page Kursus", "category": "Website", "img": "porto4.jpg"},
    {"title": "Brand Identity Skincare", "category": "Branding", "img": "porto5.jpg"},
    {"title": "Feed Fashion Store", "category": "Instagram", "img": "porto6.jpg"},
]

@app.route("/")
def index():
    return render_template("index.html", services=SERVICES, portfolio=PORTFOLIO)

@app.route("/layanan")
def layanan():
    return render_template("layanan.html", services=SERVICES)

@app.route("/portofolio")
def portofolio():
    return render_template("portofolio.html", portfolio=PORTFOLIO)

@app.route("/kontak", methods=["GET", "POST"])
def kontak():
    if request.method == "POST":
        nama = request.form.get("nama")
        pesan = request.form.get("pesan")
        layanan_dipilih = request.form.get("layanan")
        wa_number = "6281234567890"  # Ganti dengan nomormu
        wa_text = f"Halo! Saya {nama} ingin tanya tentang layanan {layanan_dipilih}. {pesan}"
        import urllib.parse
        wa_url = f"https://wa.me/{wa_number}?text={urllib.parse.quote(wa_text)}"
        return redirect(wa_url)
    return render_template("kontak.html", services=SERVICES)

if __name__ == "__main__":
    app.run(debug=True)