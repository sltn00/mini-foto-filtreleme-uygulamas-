import numpy as np
from PIL import Image

def sobel_kenar_algilama(gorsel):
    gri_gorsel = gorsel.convert("L")
    piksel_dizisi = np.array(gri_gorsel, dtype=float)
    yukseklik, genislik = piksel_dizisi.shape

    gx_cekirdek = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ])

    gy_cekirdek = np.array([
        [-1, -2, -1],
        [ 0,  0,  0],
        [ 1,  2,  1]
    ])

    genisletilmis = np.pad(piksel_dizisi, 1, mode="edge")

    sonuc = np.zeros((yukseklik, genislik))

    for y in range(yukseklik):
        for x in range(genislik):

            komsu = genisletilmis[y:y+3, x:x+3]

            gx = np.sum(komsu * gx_cekirdek)
            gy = np.sum(komsu * gy_cekirdek)

            sonuc[y, x] = np.sqrt(gx**2 + gy**2)

    en_buyuk = sonuc.max()

    if en_buyuk > 0:
        sonuc = (sonuc / en_buyuk) * 255

    sonuc = sonuc.astype(np.uint8)

    return Image.fromarray(sonuc)