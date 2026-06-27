#!/usr/bin/env python3
"""
ip_geo.py - Geolocalizacao aproximada de um IP via API publica (ip-api.com).
Mostra pais, cidade, provedor e coordenada aproximada.

uso: python3 ip_geo.py <ip>     (sem argumento = mostra SEU ip publico)
"""
import sys
import json
import urllib.request


def consultar(ip=""):
    url = f"http://ip-api.com/json/{ip}?lang=pt-BR&fields=status,message,country,regionName,city,isp,org,as,lat,lon,query"
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            d = json.load(r)
    except Exception as e:
        print(f"Erro: {e}")
        return

    if d.get('status') != 'success':
        print(f"Falha: {d.get('message', 'ip invalido')}")
        return

    print(f"=== Geolocalizacao de {d['query']} ===\n")
    print(f"Pais       : {d.get('country')}")
    print(f"Regiao     : {d.get('regionName')}")
    print(f"Cidade     : {d.get('city')}")
    print(f"Provedor   : {d.get('isp')}")
    print(f"Organizacao: {d.get('org')}")
    print(f"ASN        : {d.get('as')}")
    print(f"Coordenada : {d.get('lat')}, {d.get('lon')}")
    print(f"Mapa       : https://www.google.com/maps?q={d.get('lat')},{d.get('lon')}")
    print("\nOBS: geolocalizacao de IP e aproximada (cidade/provedor), nao endereco exato.")


if __name__ == "__main__":
    ip = sys.argv[1] if len(sys.argv) > 1 else ""
    consultar(ip)
