#!/usr/bin/env python3
"""Converte as imagens originais da Amanda em WebP leves para o site.
Uso: python3 tools/prepare_images.py <pasta-base>
<pasta-base> = cópia da "Área de Trabalho" (com petgrows*.png e a pasta Pasta/).
Gera site/img/<slug>/NN.webp na ordem abaixo (a primeira é a capa).
"""
import os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "site", "img")
MAX = 2000

P = "Pasta/"
HS = P + "HNK/AON Sustentabilidade/"
ITS = P + "HNK/ITS Ponta Grossa/"
MAP = {
    "petgrows-the-blur-of-joy": ["petgrows1.png", "petgrows2.png", "petgrows3.png", "petgrows4.jpg"],
    "heineken-o-futuro-e-retornavel": [
        HS + "03.9/VIDRO_RETORNAVEL_1.jpg", HS + "03.9/VIDRO_RETORNAVEL_2.jpg", HS + "03.9/VIDRO_RETORNAVEL_3.jpg",
        HS + "03.9/VIDRO_RETORNAVEL-4.jpg", HS + "03.9/VIDRO_RETORNAVEL-5.jpg", HS + "03.9/VIDRO_RETORNAVEL-6.jpg",
        HS + "29.8/AMBIPARSTEP-1.png", HS + "29.8/AMBIPARSTEP-2.png", HS + "29.8/AMBIPARSTEP-3.png",
        HS + "29.8/AMBIPARSTEP-4.png", HS + "29.8/AMBIPARSTEP-5.png",
    ] + [HS + f"Carbono/hnk_sust_carbono-2-assets/{i}.png" for i in range(1, 6)]
      + [HS + f"Dessfile Ana Claudia/HNK_Desfile-assets/{i}.png" for i in range(1, 6)],
    "sazon-o-amor-esta-na-mesa": [P + "SAZON/Untitled-1.webp", P + "SAZON/1.webp", P + "SAZON/LED_COMERCIAL2.webp", P + "SAZON/LED_GAME_FINAL.webp"],
    "sky-visual-id": [P + "SKY/KV/1SKY_futebol 3.jpg", P + "SKY/KV/2SKY_downloads 1.jpg", P + "SKY/KV/3SKY_jogo_Oferta.webp",
                      P + "SKY/KV/4SKY_venom_Oferta.webp", P + "SKY/KV/Cartela+SD_Branco.webp", P + "SKY/KV/Cartela+SD_Red.webp",
                      P + "SKY/KV/KV_SKY+FIBRA_Junina-2.webp", P + "SKY/KV/KV_SKY+_Junina-2.webp"],
    "amex-viva-o-extraordinario": [P + "AMEX/2.webp"] + [P + f"AMEX/26074147_Amex_Formula_1_Stories_Carrossel_0{i}." + ("png" if i == 1 else "jpg") for i in range(1, 6)]
                                  + [P + "AMEX/1.webp", P + "AMEX/3.webp", P + "AMEX/4.webp"],
    "subway-somos-grandes-somos-brasil": [P + "Subway/Olimpiadas/COB_pecas_2560x1440x_perfil_youtube.webp",
                                          P + "Subway/Olimpiadas/COB_pecas_2560x1440x_perfil_youtube_2.webp"]
                                         + [P + f"Subway/Olimpiadas/Carrossel100dias_{i}.png" for i in range(1, 5)],
    "heineken-inside-the-star": [ITS + "Entrega 09.12/OOH_lonado.png", ITS + "Entrega 09.12/O que é/hnk_OQEH_ITS1.png",
                                 ITS + "Entrega 09.12/O que é/hnk_OQEH_ITS2.png", ITS + "Entrega 09.12/O que é/hnk_OQEH_ITS3.png",
                                 ITS + "Entrega 09.12/O que é/hnk_OQEH_ITS4.png", ITS + "Entrega 09.12/O que é/hnk_OQEH_ITS5.png",
                                 ITS + "Entrega 09.12/Marque quem vai/ESSE_ANO_ME_LEVAR_PRO_ITS1.png",
                                 ITS + "Entrega 09.12/Marque quem vai/ESSE_ANO_ME_LEVAR_PRO_ITS1-copy.png",
                                 ITS + "Entrega 23.12/Marque quem vai/1.png", ITS + "Entrega 09.12/Conheca_4x3.png"]
                                + [ITS + f"Entrega 27.12/Painel de LED/1920x1080/{i}.png" for i in range(1, 5)]
                                + [ITS + "Entrega 09.12/Uber/uber_percurso.png"],
    "heineken-gostoso-demais": [P + "HNK/Campanha Assédio/Gostoso_1.png", P + "HNK/Campanha Assédio/Gostoso_2.png",
                                P + "HNK/Campanha Assédio/Gostoso_3.png"]
                               + [P + f"HNK/Campanha Assédio/HNK_ILUST_{i}.png" for i in (1, 3, 4, 5, 6)],
    "subway-vira-footlong": [P + "Subway/DIA DO/Totem_4x5.png", P + "Subway/DIA DO/Totem_4x5_black.png",
                             P + "Subway/DIA DO/Totem_Dia_Do_15_2.webp", P + "Subway/DIA DO/Totem_Dia_Do_15_3.webp",
                             P + "Subway/DIA DO/Totem_Dia_Do_30_1.webp", P + "Subway/DIA DO/Totem_Dia_Do_30_2.webp"],
}


def main(base):
    for slug, files in MAP.items():
        d = os.path.join(OUT, slug)
        os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):
            if os.path.isfile(os.path.join(d, f)):
                os.remove(os.path.join(d, f))
        for n, rel in enumerate(files, 1):
            im = Image.open(os.path.join(base, rel))
            im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
            im.thumbnail((MAX, MAX))
            im.save(os.path.join(d, f"{n:02d}.webp"), "WEBP", quality=82, method=4)
        print(slug, len(files))


if __name__ == "__main__":
    main(sys.argv[1])
