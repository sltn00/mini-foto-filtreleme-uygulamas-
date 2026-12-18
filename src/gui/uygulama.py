import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageEnhance

from src.core import islemler


orijinal_gorsel = None
aktif_gorsel = None
parlaklik_kaynagi = None

orijinal_onizleme = None
sonuc_onizleme = None

orijinal_alan = None
sonuc_alan = None
durum = None
pencere = None
parlaklik_cubugu = None
filigran_girdisi = None


def fotograf_sec():

    global orijinal_gorsel
    global aktif_gorsel
    global parlaklik_kaynagi

    dosya_yolu = filedialog.askopenfilename(
        title="Fotoğraf Seç",
        filetypes=[
            ("Görüntü Dosyaları", "*.png *.jpg *.jpeg *.bmp"),
            ("Tüm Dosyalar", "*.*")
        ]
    )

    if not dosya_yolu:
        return

    try:
        orijinal_gorsel = Image.open(dosya_yolu).convert("RGB")

        aktif_gorsel = orijinal_gorsel.copy()
        parlaklik_kaynagi = aktif_gorsel.copy()

        gorsel_goster(orijinal_gorsel, orijinal_alan)
        gorsel_goster(aktif_gorsel, sonuc_alan)

        parlaklik_cubugu.set(0)

        durum.config(
            text=f"Fotoğraf yüklendi: {orijinal_gorsel.width}x{orijinal_gorsel.height}"
        )

    except Exception as hata:
        messagebox.showerror("Hata", str(hata))


def gorsel_goster(gorsel, alan):

    global orijinal_onizleme
    global sonuc_onizleme

    onizleme = gorsel.copy()
    onizleme.thumbnail((420, 330))

    fotograf = ImageTk.PhotoImage(onizleme)

    alan.config(image=fotograf, text="")

    if alan == orijinal_alan:
        orijinal_onizleme = fotograf
    else:
        sonuc_onizleme = fotograf


def guncelle(gorsel):

    global aktif_gorsel
    global parlaklik_kaynagi

    aktif_gorsel = gorsel.copy()
    parlaklik_kaynagi = aktif_gorsel.copy()

    gorsel_goster(aktif_gorsel, sonuc_alan)

    parlaklik_cubugu.set(0)

    durum.config(text="İşlem başarıyla uygulandı.")


def filtre_uygula(fonksiyon):

    if aktif_gorsel is None:
        messagebox.showwarning(
            "Uyarı",
            "Önce bir fotoğraf seçmelisin."
        )
        return

    try:
        sonuc = fonksiyon(aktif_gorsel)
        guncelle(sonuc)

    except Exception as hata:
        messagebox.showerror("İşlem Hatası", str(hata))


def sobel_uygula():

    filtre_uygula(islemler.sobel_kenar_algilama)


def fotograf_sifirla():

    if orijinal_gorsel is None:
        messagebox.showwarning("Uyarı", "Önce fotoğraf seçmelisin.")
        return

    guncelle(orijinal_gorsel.copy())

    durum.config(text="Fotoğraf sıfırlandı.")


def parlaklik_degistir(deger):

    global aktif_gorsel

    if parlaklik_kaynagi is None:
        return

    oran = 1 + (float(deger) / 100)

    yeni_gorsel = ImageEnhance.Brightness(
        parlaklik_kaynagi
    ).enhance(oran)

    aktif_gorsel = yeni_gorsel

    gorsel_goster(aktif_gorsel, sonuc_alan)

    durum.config(text=f"Parlaklık: %{int(float(deger))}")


def filigran_uygula():

    if aktif_gorsel is None:
        messagebox.showwarning("Uyarı", "Önce fotoğraf seçmelisin.")
        return

    yazi = filigran_girdisi.get().strip()

    if not yazi:
        messagebox.showwarning("Uyarı", "Filigran yazısı gir.")
        return

    sonuc = islemler.filigran_ekle(aktif_gorsel, yazi)

    guncelle(sonuc)


def fotograf_kaydet():

    if aktif_gorsel is None:
        messagebox.showwarning("Uyarı", "Kaydedilecek fotoğraf yok.")
        return

    dosya_yolu = filedialog.asksaveasfilename(
        title="Fotoğrafı Kaydet",
        defaultextension=".png",
        filetypes=[
            ("PNG", "*.png"),
            ("JPEG", "*.jpg"),
            ("BMP", "*.bmp")
        ]
    )

    if dosya_yolu:

        try:
            aktif_gorsel.save(dosya_yolu)
            durum.config(text="Fotoğraf başarıyla kaydedildi.")

        except Exception as hata:
            messagebox.showerror("Kaydetme Hatası", str(hata))


def buton_olustur(cerceve, yazi, komut, renk="#2563EB"):

    buton = tk.Button(
        cerceve,
        text=yazi,
        command=komut,
        font=("Segoe UI", 10, "bold"),
        bg=renk,
        fg="white",
        relief="flat",
        padx=12,
        pady=9,
        cursor="hand2"
    )

    buton.pack(side="left", padx=3, pady=4)

    return buton


def baslat():

    global orijinal_alan
    global sonuc_alan
    global durum
    global pencere
    global parlaklik_cubugu
    global filigran_girdisi

    pencere = tk.Tk()
    pencere.title("Fotoğraf Düzenleme Uygulaması")
    pencere.geometry("1150x850")
    pencere.minsize(950, 750)
    pencere.configure(bg="#111827")

    baslik = tk.Label(
        pencere,
        text="Fotoğraf Düzenle",
        font=("Segoe UI", 23, "bold"),
        bg="#111827",
        fg="white"
    )
    baslik.pack(pady=(15, 3))

    alt_baslik = tk.Label(
        pencere,
        text="Fotoğraf filtreleme ve Sobel kenar algılama uygulaması",
        font=("Segoe UI", 10),
        bg="#111827",
        fg="#9CA3AF"
    )
    alt_baslik.pack(pady=(0, 12))

    goruntu_cercevesi = tk.Frame(
        pencere,
        bg="#111827"
    )
    goruntu_cercevesi.pack(fill="both", expand=True, padx=25, pady=5)

    sol_kart = tk.Frame(
        goruntu_cercevesi,
        bg="#1E293B"
    )
    sol_kart.pack(side="left", fill="both", expand=True, padx=8)

    sag_kart = tk.Frame(
        goruntu_cercevesi,
        bg="#1E293B"
    )
    sag_kart.pack(side="right", fill="both", expand=True, padx=8)

    tk.Label(
        sol_kart,
        text="Orijinal Görüntü",
        font=("Segoe UI", 12, "bold"),
        bg="#1E293B",
        fg="white"
    ).pack(pady=10)

    tk.Label(
        sag_kart,
        text="Düzenlenmiş Görüntü",
        font=("Segoe UI", 12, "bold"),
        bg="#1E293B",
        fg="white"
    ).pack(pady=10)

    orijinal_alan = tk.Label(
        sol_kart,
        text="Fotoğraf seçilmedi",
        font=("Segoe UI", 11),
        bg="#334155",
        fg="#CBD5E1"
    )
    orijinal_alan.pack(fill="both", expand=True, padx=10, pady=10)

    sonuc_alan = tk.Label(
        sag_kart,
        text="Henüz işlem uygulanmadı",
        font=("Segoe UI", 11),
        bg="#334155",
        fg="#CBD5E1"
    )
    sonuc_alan.pack(fill="both", expand=True, padx=10, pady=10)

    araclar = tk.Frame(
        pencere,
        bg="#111827"
    )
    araclar.pack(fill="x", padx=20, pady=5)

    temel = tk.Frame(araclar, bg="#111827")
    temel.pack()

    buton_olustur(temel, "Fotoğraf Seç", fotograf_sec, "#2563EB")

    buton_olustur(
        temel,
        "Sobel Uygula",
        sobel_uygula,
        "#0891B2"
    )

    buton_olustur(
        temel,
        "Kaydet",
        fotograf_kaydet,
        "#16A34A"
    )

    buton_olustur(
        temel,
        "Sıfırla",
        fotograf_sifirla,
        "#475569"
    )

    buton_olustur(
        temel,
        "Döndür",
        lambda: filtre_uygula(islemler.dondur),
        "#475569"
    )

    buton_olustur(
        temel,
        "Aynala",
        lambda: filtre_uygula(islemler.aynala),
    "#475569"
)

    renkler = tk.Frame(araclar, bg="#111827")
    renkler.pack()

    buton_olustur(
        renkler,
        "Gri",
        lambda: filtre_uygula(islemler.gri_yap)
    )
    buton_olustur(
        renkler,
        "Parlak +",
        lambda: filtre_uygula(islemler.parlaklik_artir)
    )
    buton_olustur(
        renkler,
        "Karart -",
        lambda: filtre_uygula(islemler.karart)
    )
    buton_olustur(
        renkler,
        "Negatif",
        lambda: filtre_uygula(islemler.negatif)
    )

    filtreler = tk.Frame(araclar, bg="#111827")
    filtreler.pack()

    buton_olustur(
        filtreler,
        "Eşikle",
        lambda: filtre_uygula(islemler.esikleme),
        "#0891B2"
    )
    buton_olustur(
        filtreler,
        "Sepya",
        lambda: filtre_uygula(islemler.sepya),
        "#0891B2"
    )
    buton_olustur(
        filtreler,
        "Bulanık",
        lambda: filtre_uygula(islemler.bulanik),
        "#0891B2"
    )
    buton_olustur(
        filtreler,
        "Kenar",
        sobel_uygula,
        "#0891B2"
    )
    buton_olustur(
        filtreler,
        "Keskinleştir",
        lambda: filtre_uygula(islemler.keskinlestir),
        "#0891B2"
    )

    ek_araclar = tk.Frame(
        pencere,
        bg="#111827"
    )
    ek_araclar.pack(pady=5)

    filigran_girdisi = tk.Entry(
        ek_araclar,
        font=("Segoe UI", 10),
        width=22
    )
    filigran_girdisi.pack(side="left", padx=5)

    filigran_girdisi.insert(0, "Adınız")

    buton_olustur(
        ek_araclar,
        "Filigran Ekle",
        filigran_uygula,
        "#0891B2"
    )

    parlaklik_cercevesi = tk.Frame(
        pencere,
        bg="#111827"
    )
    parlaklik_cercevesi.pack(pady=5)

    tk.Label(
        parlaklik_cercevesi,
        text="Parlaklık",
        font=("Segoe UI", 10),
        bg="#111827",
        fg="white"
    ).pack()

    parlaklik_cubugu = tk.Scale(
        parlaklik_cercevesi,
        from_=-100,
        to=100,
        orient="horizontal",
        length=350,
        bg="#111827",
        fg="white",
        troughcolor="#334155",
        highlightthickness=0,
        command=parlaklik_degistir
    )
    parlaklik_cubugu.pack()

    durum = tk.Label(
        pencere,
        text="Hazır",
        font=("Segoe UI", 9),
        bg="#111827",
        fg="#9CA3AF"
    )
    durum.pack(pady=(5, 10))

    pencere.mainloop()