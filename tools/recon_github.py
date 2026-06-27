#!/usr/bin/env python3
"""
recon_github.py - Reconhecimento de perfil PUBLICO do GitHub.
So usa dados abertos da API oficial. Nenhum login necessario.

uso: python3 recon_github.py <username>
"""
import sys
import json
import urllib.request
import urllib.error


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'osint-toolkit'})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.load(r)


def recon(user):
    try:
        u = get(f"https://api.github.com/users/{user}")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"Usuario '{user}' nao existe.")
        elif e.code == 403:
            print("Limite de requisicoes da API atingido. Tente de novo mais tarde.")
        else:
            print(f"Erro HTTP {e.code}")
        return
    except Exception as e:
        print(f"Erro: {e}")
        return

    print(f"=== Perfil publico: {user} ===\n")
    campos = {
        'name': 'Nome', 'company': 'Empresa', 'location': 'Localizacao',
        'email': 'Email publico', 'blog': 'Site/Social', 'bio': 'Bio',
        'public_repos': 'Repos publicos', 'followers': 'Seguidores',
        'created_at': 'Conta criada em',
    }
    for k, label in campos.items():
        if u.get(k):
            print(f"{label:16}: {u[k]}")

    try:
        repos = get(f"https://api.github.com/users/{user}/repos?sort=pushed&per_page=5")
        if repos:
            print("\n=== Ultimos repositorios (revela stack e atividade) ===")
            for r in repos:
                lang = r.get('language') or '?'
                print(f"- {r['name']} [{lang}] ult. push: {r['pushed_at']}")
    except Exception:
        pass


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("uso: python3 recon_github.py <username>")
    else:
        recon(sys.argv[1])
