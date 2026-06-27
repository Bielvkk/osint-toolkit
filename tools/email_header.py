#!/usr/bin/env python3
"""
email_header.py - Analisa o cabecalho COMPLETO de um e-mail.
Extrai por onde a mensagem passou, IPs de origem e remetente.
Forense de e-mail basico - 100% offline.

uso: python3 email_header.py <arquivo_com_cabecalho.txt>
Como pegar o cabecalho: no Gmail abra o e-mail -> menu (3 pontos) ->
"Mostrar original" -> copie tudo num .txt
"""
import sys
import re
from email.parser import Parser


def analisar(caminho):
    try:
        with open(caminho, 'r', encoding='utf-8', errors='ignore') as f:
            raw = f.read()
    except FileNotFoundError:
        print(f"Arquivo nao encontrado: {caminho}")
        return

    msg = Parser().parsestr(raw)

    print("=== Resumo do e-mail ===\n")
    for campo in ['From', 'To', 'Subject', 'Date', 'Return-Path', 'Reply-To']:
        if msg[campo]:
            print(f"{campo:12}: {msg[campo]}")

    # cadeia de servidores (Received) - de baixo p/ cima = origem -> destino
    received = msg.get_all('Received', [])
    print(f"\n=== Caminho percorrido ({len(received)} saltos) ===")
    ip_re = re.compile(r'\[?(\d{1,3}(?:\.\d{1,3}){3})\]?')
    for i, r in enumerate(reversed(received), 1):
        ips = ip_re.findall(r)
        ip = ips[0] if ips else '?'
        linha = ' '.join(r.split())[:70]
        print(f"{i}. IP {ip:15} | {linha}")

    # autenticacao
    print("\n=== Autenticacao ===")
    for campo in ['SPF', 'DKIM', 'DMARC']:
        achou = False
        for k in msg.keys():
            if campo.lower() in k.lower() or campo.lower() in str(msg[k]).lower():
                print(f"{campo}: presente")
                achou = True
                break
        if not achou:
            print(f"{campo}: nao encontrado")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("uso: python3 email_header.py <arquivo.txt>")
    else:
        analisar(sys.argv[1])
