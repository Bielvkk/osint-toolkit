#!/usr/bin/env python3
"""
ler_exif.py - Extrai metadados EXIF (incluindo GPS) de uma imagem.
Usa exifread (Python puro) - roda no a-Shell, Termux, PC.

uso: python3 ler_exif.py <foto.jpg>
"""
import sys
import exifread


def dms_para_decimal(valores, ref):
    """Converte coordenada Graus/Minutos/Segundos para decimal."""
    g = float(valores[0].num) / float(valores[0].den)
    m = float(valores[1].num) / float(valores[1].den)
    s = float(valores[2].num) / float(valores[2].den)
    dec = g + m / 60 + s / 3600
    if ref in ['S', 'W']:
        dec = -dec
    return round(dec, 6)


def ler_exif(caminho):
    try:
        with open(caminho, 'rb') as f:
            tags = exifread.process_file(f, details=False)
    except FileNotFoundError:
        print(f"Arquivo nao encontrado: {caminho}")
        return

    if not tags:
        print("Sem EXIF nessa foto (ou foi removido por uma rede social).")
        return

    print(f"=== EXIF de {caminho} ===\n")
    campos = {
        'Image Make': 'Fabricante',
        'Image Model': 'Aparelho',
        'Image Software': 'Software',
        'EXIF DateTimeOriginal': 'Data/hora original',
        'EXIF LensModel': 'Lente',
    }
    for chave, label in campos.items():
        if chave in tags:
            print(f"{label:20}: {tags[chave]}")

    if 'GPS GPSLatitude' in tags:
        print("\n=== GPS ===")
        lat = dms_para_decimal(tags['GPS GPSLatitude'].values,
                               str(tags['GPS GPSLatitudeRef']))
        lon = dms_para_decimal(tags['GPS GPSLongitude'].values,
                               str(tags['GPS GPSLongitudeRef']))
        print(f"Coordenadas : {lat}, {lon}")
        print(f"Google Maps : https://www.google.com/maps?q={lat},{lon}")
    else:
        print("\nSem dados de GPS nesta imagem.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("uso: python3 ler_exif.py <foto.jpg>")
    else:
        ler_exif(sys.argv[1])
