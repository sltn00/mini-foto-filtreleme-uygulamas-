import tkinter as tk
from tkinter import ttk


def baslat():

    pencere = tk.Tk()
    pencere.title("Foto Filtrele")
    pencere.geometry("1000x650")
    pencere.minsize(850, 550)
    pencere.configure(bg="#111827")

    baslik = tk.Label(
        pencere,
        text="Foto Filtrele",
        font=("Segoe UI", 24, "bold"),
        bg="#111827",
        fg="white"
    )
    baslik.pack(pady=(25, 5))

    alt_baslik = tk.Label(
        pencere,
        text="Sobel Kenar Algılama Uygulaması",
        font=("Segoe UI", 11),
        bg="#111827",
        fg="#9CA3AF"
    )
    alt_baslik.pack(pady=(0, 25))

    ana_cerceve = tk.Frame(
        pencere,
        bg="#111827"
    )
    ana_cerceve.pack(fill="both", expand=True, padx=30, pady=10)

    sol_kart = tk.Frame(
        ana_cerceve,
        bg="#1E293B"
    )
    sol_kart.pack(side="left", fill="both", expand=True, padx=10)

    sag_kart = tk.Frame(
        ana_cerceve,
        bg="#1E293B"
    )
    sag_kart.pack(side="right", fill="both", expand=True, padx=10)

    orijinal_baslik = tk.Label(
        sol_kart,
        text="Orijinal Görüntü",
        font=("Segoe UI", 13, "bold"),
        bg="#1E293B",
        fg="white"
    )
    orijinal_baslik.pack(pady=20)

    sonuc_baslik = tk.Label(
        sag_kart,
        text="Sobel Sonucu",
        font=("Segoe UI", 13, "bold"),
        bg="#1E293B",
        fg="white"
    )
    sonuc_baslik.pack(pady=20)

    orijinal_alan = tk.Label(
        sol_kart,
        text="Henüz görüntü seçilmedi",
        font=("Segoe UI", 11),
        bg="#334155",
        fg="#CBD5E1"
    )
    orijinal_alan.pack(fill="both", expand=True, padx=15, pady=15)

    sonuc_alan = tk.Label(
        sag_kart,
        text="Henüz filtre uygulanmadı",
        font=("Segoe UI", 11),
        bg="#334155",
        fg="#CBD5E1"
    )
    sonuc_alan.pack(fill="both", expand=True, padx=15, pady=15)

    buton_cercevesi = tk.Frame(
        pencere,
        bg="#111827"
    )
    buton_cercevesi.pack(pady=20)

    fotoğraf_butonu = tk.Button(
        buton_cercevesi,
        text="Fotoğraf Seç",
        font=("Segoe UI", 11, "bold"),
        bg="#2563EB",
        fg="white",
        relief="flat",
        padx=20,
        pady=10
    )
    fotoğraf_butonu.pack(side="left", padx=10)

    filtre_butonu = tk.Button(
        buton_cercevesi,
        text="Sobel Uygula",
        font=("Segoe UI", 11, "bold"),
        bg="#0891B2",
        fg="white",
        relief="flat",
        padx=20,
        pady=10
    )
    filtre_butonu.pack(side="left", padx=10)

    kaydet_butonu = tk.Button(
        buton_cercevesi,
        text="Sonucu Kaydet",
        font=("Segoe UI", 11, "bold"),
        bg="#16A34A",
        fg="white",
        relief="flat",
        padx=20,
        pady=10
    )
    kaydet_butonu.pack(side="left", padx=10)

    durum = tk.Label(
        pencere,
        text="Hazır",
        font=("Segoe UI", 10),
        bg="#111827",
        fg="#9CA3AF"
    )
    durum.pack(pady=(0, 10))

    pencere.mainloop()