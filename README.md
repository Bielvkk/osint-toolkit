# OSINT Toolkit

Conjunto de ferramentas de **OSINT (Open Source Intelligence)** escritas em Python puro, pensadas para estudo de investigação digital e análise forense. Todas funcionam em ambientes leves — **a-Shell (iPhone)**, **Termux (Android)** e **PC** — sem depender de bibliotecas que precisam compilar código nativo.

Construído como projeto de estudo enquanto aprendo investigação digital e me preparo para a área de cibersegurança.

---

## ⚖️ Uso ético e legal

Estas ferramentas consultam **apenas informação pública e aberta**. Mesmo assim:

- Use **somente** em você mesmo, em alvos fictícios, ou com autorização explícita.
- Reunir dados de uma pessoa sem consentimento pode configurar assédio e violar a **LGPD** (Lei Geral de Proteção de Dados).
- O propósito aqui é **educacional e defensivo**: entender o que fica exposto para conseguir proteger.

O melhor exercício é rodar tudo em si mesmo e descobrir o que a internet já sabe sobre você.

---

## 🧰 Ferramentas

| Script | O que faz | Rede? |
|--------|-----------|-------|
| `ler_exif.py` | Extrai metadados EXIF de uma imagem, incluindo GPS | Não |
| `recon_github.py` | Reconhecimento de perfil público do GitHub | Sim |
| `user_check.py` | Verifica em quais plataformas um username existe (mini-Sherlock) | Sim |
| `ip_geo.py` | Geolocalização aproximada de um IP | Sim |
| `phone_info.py` | País, região e operadora de um número de telefone | Não |
| `email_header.py` | Analisa cabeçalho de e-mail: rota, IPs, autenticação | Não |

---

## 🚀 Instalação

```bash
git clone https://github.com/SEU_USUARIO/osint-toolkit.git
cd osint-toolkit
pip install -r requirements.txt
```

> No **a-Shell** e no **Termux** o procedimento é o mesmo. Se algum `pip` reclamar, instale as libs uma a uma: `pip install exifread phonenumbers`.

---

## 📖 Uso

```bash
# Metadados de uma foto (procura GPS)
python3 tools/ler_exif.py foto.jpg

# Perfil público do GitHub
python3 tools/recon_github.py torvalds

# Procurar um username em várias redes
python3 tools/user_check.py nome_de_usuario

# Geolocalizar um IP (sem argumento = seu próprio IP)
python3 tools/ip_geo.py 8.8.8.8

# Identificar um número de telefone
python3 tools/phone_info.py "+5522999998888"

# Analisar cabeçalho de e-mail (salve o cabeçalho num .txt antes)
python3 tools/email_header.py cabecalho.txt
```

---

## 🧪 Exercício recomendado: o contraste de EXIF

1. Tire uma foto com o GPS do celular ligado.
2. Rode `ler_exif.py` na foto original → o GPS aparece.
3. Suba a foto numa rede social, baixe de volta, rode de novo → o GPS sumiu.

Esse contraste mostra na prática **onde o metadado sobrevive e onde ele é apagado** — uma das primeiras lições de quem investiga imagens.

---

## 🗺️ Limitações

- Roda só ferramentas em **Python puro**. Coisas pesadas (Maltego, SpiderFoot, Sherlock completo) precisam de PC ou VM.
- Geolocalização de IP é **aproximada** (cidade/provedor), nunca endereço exato.
- Alguns sites bloqueiam bots e podem dar falso-negativo no `user_check.py`.

---

## 🛠️ Stack

Python 3 · exifread · phonenumbers · urllib (stdlib)

## 📄 Licença

MIT — veja [LICENSE](LICENSE).
