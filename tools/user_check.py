#!/usr/bin/env python3
"""
user_check.py - Verifica em quais plataformas um username existe (mini-Sherlock).
Bate na URL publica de cada perfil e analisa a resposta.

uso: python3 user_check.py <username>
"""
import sys
import urllib.request
import urllib.error

# site -> URL do perfil. {} e substituido pelo username.
SITES = {
    'GitHub':    'https://github.com/{}',
    'Instagram': 'https://www.instagram.com/{}',
    'X/Twitter': 'https://x.com/{}',
    'TikTok':    'https://www.tiktok.com/@{}',
    'Reddit':    'https://www.reddit.com/user/{}',
    'GitLab':    'https://gitlab.com/{}',
    'Pinterest': 'https://www.pinterest.com/{}',
    'Telegram':  'https://t.me/{}',
    'Twitch':    'https://www.twitch.tv/{}',
    'Steam':     'https://steamcommunity.com/id/{}',
}


def existe(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 osint-toolkit'})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            return r.status == 200
    except urllib.error.HTTPError as e:
        return e.code == 200
    except Exception:
        return None  # erro de rede / timeout


def checar(user):
    print(f"=== Procurando '{user}' em {len(SITES)} plataformas ===\n")
    achados = []
    for nome, padrao in SITES.items():
        url = padrao.format(user)
        r = existe(url)
        if r is True:
            print(f"[ ACHOU ]  {nome:10} -> {url}")
            achados.append(url)
        elif r is False:
            print(f"[  ---  ]  {nome:10}")
        else:
            print(f"[ ERRO  ]  {nome:10} (sem resposta)")
    print(f"\nTotal encontrado: {len(achados)}")
    print("OBS: alguns sites bloqueiam bots e podem dar falso-negativo.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("uso: python3 user_check.py <username>")
    else:
        checar(sys.argv[1])
