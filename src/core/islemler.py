import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps, ImageDraw


def gri_yap(gorsel):
    return gorsel.convert("L").convert("RGB")


def parlaklik_artir(gorsel):
    return ImageEnhance.Brightness(gorsel).enhance(1.3)


def karart(gorsel):
    return ImageEnhance.Brightness(gorsel).enhance(0.7)


def negatif(gorsel):
    return ImageOps.invert(gorsel.convert("RGB"))


def esikleme(gorsel):
    gri = np.array(gorsel.convert("L"))

    sonuc = np.where(gri > 128, 255, 0).astype(np.uint8)

    return Image.fromarray(sonuc).convert("RGB")


def sepya(gorsel):
    piksel = np.array(gorsel.convert("RGB"), dtype=np.float32)

    kirmizi = piksel[:, :, 0]
    yesil = piksel[:, :, 1]
    mavi = piksel[:, :, 2]

    yeni_kirmizi = 0.393 * kirmizi + 0.769 * yesil + 0.189 * mavi
    yeni_yesil = 0.349 * kirmizi + 0.686 * yesil + 0.168 * mavi
    yeni_mavi = 0.272 * kirmizi + 0.534 * yesil + 0.131 * mavi

    sonuc = np.stack(
        [yeni_kirmizi, yeni_yesil, yeni_mavi],
        axis=2
    )

    sonuc = np.clip(sonuc, 0, 255).astype(np.uint8)

    return Image.fromarray(sonuc)


def bulanik(gorsel):
    return gorsel.filter(ImageFilter.GaussianBlur(radius=2))


def keskinlestir(gorsel):
    return gorsel.filter(ImageFilter.SHARPEN)


def sobel_kenar_algilama(gorsel):

    piksel = np.array(gorsel.convert("L"), dtype=np.float32)

    genisletilmis = np.pad(piksel, 1, mode="edge")

    sol_ust = genisletilmis[:-2, :-2]
    ust = genisletilmis[:-2, 1:-1]
    sag_ust = genisletilmis[:-2, 2:]

    sol = genisletilmis[1:-1, :-2]
    sag = genisletilmis[1:-1, 2:]

    sol_alt = genisletilmis[2:, :-2]
    alt = genisletilmis[2:, 1:-1]
    sag_alt = genisletilmis[2:, 2:]

    gx = (
        -sol_ust + sag_ust
        - 2 * sol + 2 * sag
        - sol_alt + sag_alt
    )

    gy = (
        -sol_ust - 2 * ust - sag_ust
        + sol_alt + 2 * alt + sag_alt
    )

    sonuc = np.hypot(gx, gy)

    en_buyuk = sonuc.max()

    if en_buyuk > 0:
        sonuc = sonuc / en_buyuk * 255

    sonuc = sonuc.astype(np.uint8)

    return Image.fromarray(sonuc).convert("RGB")


def dondur(gorsel):
    return gorsel.rotate(90, expand=True)


def aynala(gorsel):
    return ImageOps.mirror(gorsel)


def filigran_ekle(gorsel, yazi):

    sonuc = gorsel.copy().convert("RGB")

    cizim = ImageDraw.Draw(sonuc)

    x = sonuc.width - 150
    y = sonuc.height - 35

    cizim.text(
        (max(10, x), max(10, y)),
        yazi,
        fill="white",
        stroke_width=1,
        stroke_fill="black"
    )

    return sonuc