#!/usr/bin/env python3
"""Confere se jogo e site estão IGUAIS antes de entregar uma atualização.

Uso: python3 conferir-versao.py
Compara: VERSION/VERSION_CODE do HTML do jogo, versao.json, botões e
boletim do index.html, painel.html, apk-data.js (roundtrip contra o APK
entregue FutebolTycoon-vX.Y.apk) e datapacks.json contra a gaveta do jogo
(DP_DEV). Sai com erro se qualquer coisa divergir.
"""
import base64, json, re, sys
from pathlib import Path

SITE = Path(__file__).resolve().parent
GAME = Path.home() / "workspace/your_files/futebol-tycoon/futebol-tycoon.html"
APKDIR = Path.home() / "workspace/your_files/futebol-tycoon-apk"
erros = []

def check(cond, msg):
    print(("✅ " if cond else "❌ ") + msg)
    if not cond:
        erros.append(msg)

game = GAME.read_text(encoding="utf-8")
ver = re.search(r'var VERSION="([^"]+)"', game).group(1)
code = int(re.search(r"var VERSION_CODE=(\d+)", game).group(1))
print(f"Jogo: v{ver} (versionCode {code})")

vj = json.loads((SITE / "versao.json").read_text(encoding="utf-8"))
check(vj["versao"] == ver and vj["versionCode"] == code,
      f"versao.json = v{vj['versao']}/code {vj['versionCode']}")

idx = (SITE / "index.html").read_text(encoding="utf-8")
apk = APKDIR / f"FutebolTycoon-v{ver}.apk"
check(apk.exists(), f"APK entregue existe: {apk.name}")
kb = round(apk.stat().st_size / 1024) if apk.exists() else -1
check(idx.count(f"Baixar APK v{ver} ({kb} KB)") >= 2,
      f"botões do site: Baixar APK v{ver} ({kb} KB)")
check(f'<span class="ver">v{ver}</span>' in idx and "Versão atual" in idx,
      f"boletim v{ver} no topo com selo Versão atual")
check(idx.count("Versão atual") >= 1 and f'v{ver}, versão atual' in idx,
      "texto Sobre aponta a versão atual")

pan = (SITE / "painel.html").read_text(encoding="utf-8")
check(f'id="v-versao">v{ver}<' in pan and f'id="v-code">{code}<' in pan,
      f"painel.html = v{ver}/code {code}")

js = (SITE / "apk-data.js").read_text(encoding="utf-8")
parts = re.findall(r'"([A-Za-z0-9+/=]+)"', js)
check(apk.exists() and base64.b64decode("".join(parts)) == apk.read_bytes(),
      "apk-data.js decodifica exatamente pro APK entregue (roundtrip)")

dj = json.loads((SITE / "datapacks/datapacks.json").read_text(encoding="utf-8"))
site_packs = sorted(d["arquivo"] for d in dj["datapacks"])
m = re.search(r"var DP_DEV=(\[.*?\]);", game, re.S)
game_packs = sorted(d["arquivo"] for d in json.loads(m.group(1)))
check(site_packs == game_packs,
      f"datapacks do site = gaveta do jogo ({len(site_packs)} pacotes)")
for arq in site_packs:
    check((SITE / "datapacks" / arq).exists(), f"arquivo no site: datapacks/{arq}")

check("footballcsv.github.io" in idx and "footballcsv.github.io" in game,
      "créditos footballcsv no site e no jogo")

if erros:
    print(f"\n❌ {len(erros)} divergência(s) jogo×site — NÃO entregar assim.")
    sys.exit(1)
print("\n✅ Jogo e site iguais. Pode entregar/publicar.")
