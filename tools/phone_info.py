#!/usr/bin/env python3
"""
phone_info.py - Identifica pais, regiao e operadora de um numero de telefone.
Usa a lib 'phonenumbers' (Python puro). Instale: pip install phonenumbers

uso: python3 phone_info.py "+5522999998888"
"""
import sys

try:
    import phonenumbers
    from phonenumbers import geocoder, carrier, timezone
except ImportError:
    print("Falta a lib. Rode: pip install phonenumbers")
    sys.exit(1)


def info(numero):
    try:
        n = phonenumbers.parse(numero, None)
    except Exception as e:
        print(f"Numero invalido: {e}")
        print("Dica: use o formato internacional, ex: +5522999998888")
        return

    print(f"=== Info de {numero} ===\n")
    print(f"Valido        : {phonenumbers.is_valid_number(n)}")
    print(f"Pais (codigo) : +{n.country_code}")
    print(f"Regiao        : {geocoder.description_for_number(n, 'pt')}")
    print(f"Operadora     : {carrier.name_for_number(n, 'pt') or '(nao identificada)'}")
    tz = timezone.time_zones_for_number(n)
    print(f"Fuso horario  : {', '.join(tz)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('uso: python3 phone_info.py "+5522999998888"')
    else:
        info(sys.argv[1])
