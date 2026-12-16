"""Gera as páginas da HOMEMADE a partir do template e do cardápio.

Uso: python3 build/build.py
Saída:
  index.html          versão com a seção Natal 2026
  sem-natal.html      mesma página sem os produtos de Natal
  dist/preview-*.html arquivos únicos (CSS, JS e imagens embutidos) para pré-visualização
"""
import base64
import hashlib
import html
import json
import re
import urllib.parse
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
from produtos import (CATEGORIAS, NATAL, ENCOMENDA, DESTAQUES, GRUPOS_NATAL,  # noqa: E402
                      FOTOS, PREPARO_FOTO)

SITE_URL = "https://homemadedoces.com.br/"  # trocar quando houver domínio próprio
WHATSAPP = ("https://api.whatsapp.com/send/?phone=5582999556652&amp;text=Ol%C3%A1%21+Vim+pelo+site+da+Homemade"
            "+e+quero+fazer+uma+encomenda.&amp;type=phone_number&amp;app_absent=0")
# Crédito no rodapé: WhatsApp da ACUT.PAGES (quem fez o site), com mensagem pronta.
ACUT_NUMERO = "55XXXXXXXXXXX"  # TODO: número da ACUT.PAGES confirmado pela TUCA
ACUT_WHATSAPP = (f"https://api.whatsapp.com/send/?phone={ACUT_NUMERO}&amp;text=Ol%C3%A1%21+Vi+o+site+da+Homemade"
                 "+e+quero+uma+p%C3%A1gina+como+essa+para+o+meu+neg%C3%B3cio.&amp;type=phone_number&amp;app_absent=0")
# ID de medição do Google Analytics 4 (começa com "G-"). Vazio = sem Analytics no site.
GA4_ID = "G-6GX8VVTJR5"
MARQUEE_ITENS = ["Bentô cake", "Bolos de festa", "Doces", "Cookies", "Cestas"]
CHEVRON = ('<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
           'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>')

e = html.escape
WA_ICON = ('<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
           'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/></svg>')


def todos_itens(cats):
    for c in cats:
        for nome, preco, desc in c["itens"]:
            yield nome, preco, desc


def img(slug, alt, sizes="(min-width: 700px) 33vw, 50vw"):
    # Versão de 360px para celular e de 640px para telas maiores.
    base = f"assets/img/produtos/{slug}"
    return (f'<img src="{base}.webp" srcset="{base}-360.webp 360w, {base}.webp 640w" sizes="{sizes}" '
            f'width="640" height="800" loading="lazy" decoding="async" alt="{e(alt)}">')


def foto(nome):
    if nome in FOTOS:
        return img(*FOTOS[nome])
    return f'<div class="ph"><span>[FOTO: {e(nome)}]</span></div>'


def whatsapp_produto(nome):
    # Link do WhatsApp com mensagem pronta citando o produto.
    texto = f"Olá! Vim pelo site da Homemade e quero encomendar: {nome}."
    return ("https://api.whatsapp.com/send/?phone=5582999556652&amp;text="
            + urllib.parse.quote_plus(texto) + "&amp;type=phone_number&amp;app_absent=0")


def card(nome, preco, desc, tag=None):
    tag_html = f'<span class="tag">{e(tag)}</span>' if tag else ""
    desc_html = f"<p>{e(desc)}</p>" if desc else ""
    return (f'<li class="product"><a class="product-link" href="{whatsapp_produto(nome)}" target="_blank" rel="noopener" '
            f'data-track="whatsapp-produto" aria-label="Pedir {e(nome)} pelo WhatsApp, R$ {preco}">{foto(nome)}'
            f'<div class="product-body">{tag_html}<h3>{e(nome)}</h3>{desc_html}'
            f'<p class="price">R$ {preco}</p><span class="product-cta">{WA_ICON}<span>Pedir<span class="cta-long"> pelo WhatsApp</span></span></span></div></a></li>')


def destaques(nomes, cats, tag_first=None):
    idx = {n: (n, p, d) for n, p, d in todos_itens(cats)}
    out = []
    for i, n in enumerate(nomes):
        tag = tag_first if (i == 0 and tag_first) else None
        out.append(card(*idx[n], tag=tag))
    return "\n        ".join(out)


def categoria(c, aberta=False):
    itens = "".join(
        f'<li><h4>{e(n)}</h4><p class="price">R$ {p}</p>{f"<p>{e(d)}</p>" if d else ""}</li>'
        for n, p, d in c["itens"])
    intro = f'<p class="cat-intro">{e(c["intro"])}</p>' if c["intro"] else ""
    n = len(c["itens"])
    return (f'<details class="menu-cat"{" open" if aberta else ""}><summary>{e(c["nome"])}'
            f'<span class="count">{n} {"item" if n == 1 else "itens"}</span>{CHEVRON}</summary>'
            f'{intro}<ul class="menu-list">{itens}</ul></details>')


def grupos_natal():
    return "\n      ".join(
        f'<h3 class="natal-sub">{e(t)}</h3>\n      <ul class="product-grid">\n        {destaques(nomes, [NATAL])}\n      </ul>'
        for t, nomes in GRUPOS_NATAL)


def secao_natal():
    return f'''<section class="section section-natal" id="natal" aria-labelledby="natal-title">
    <div class="container">
      <div class="section-head">
        <div>
          <p class="kicker">Natal 2026</p>
          <h2 id="natal-title">Panetones e mimos <em>para a ceia.</em></h2>
        </div>
        <p class="lead">Edição de temporada. Peça pelo Instadelivery ou encomende para presentear.</p>
      </div>
      {grupos_natal()}
      <div class="menu-full">
        {categoria(NATAL, aberta=True)}
      </div>
    </div>
  </section>'''


def encomenda():
    # Card inteiro clicável (link esticado) com mensagem pronta citando o produto.
    def media(n):
        if n in FOTOS:
            return img(*FOTOS[n], sizes="(min-width: 1000px) 25vw, (min-width: 700px) 50vw, 78vw")
        return foto(n)
    return "\n        ".join(
        f'<li class="order-card"><div class="order-media">{media(n)}</div><div class="order-body">'
        f'<h3>{e(n)}</h3><p>{e(d)}</p>'
        f'<a class="order-link" href="{whatsapp_produto(n)}" target="_blank" rel="noopener" data-track="whatsapp-encomenda" '
        f'aria-label="Encomendar {e(n)} pelo WhatsApp">{WA_ICON}<span>Encomendar</span></a></div></li>'
        for n, d in ENCOMENDA)


H_PATH = (ROOT / "build" / "h_path.txt").read_text(encoding="utf-8").strip()
# Mini "adesivo" redondo, como o adesivo da marca: círculo terracota com o H do logo em creme.
H_SVG = (f'<svg class="marquee-h" viewBox="21.4 53.15 26 26" aria-hidden="true">'
         f'<circle cx="34.4" cy="66.15" r="13" fill="#BC6C50"/>'
         f'<g transform="translate(34.4 66.15) scale(.95) translate(-34.4 -66.15)"><path fill="#FFF6EA" d="{H_PATH}"/></g></svg>')


def marquee():
    # Separador: o "H" do logo da HOMEMADE, em terracota.
    itens = "".join(f'<span class="marquee-item">{e(i)}</span>{H_SVG}' for i in MARQUEE_ITENS)
    return f'<div class="marquee-group">{itens}</div>'


def analytics(inline=False):
    # Só entra no site quando houver GA4_ID e fora das prévias de arquivo único.
    if not GA4_ID or inline:
        return ""
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>\n'
            f'<script src="/assets/js/analytics.js" data-ga="{GA4_ID}" defer></script>')


def checar_csp(html_pagina):
    # O CSP do vercel.json só deixa rodar scripts embutidos cujo hash esteja lá.
    # Se um script embutido mudar, o build para e avisa qual hash colocar.
    csp = next(h["value"] for regra in json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))["headers"]
               for h in regra["headers"] if h["key"] == "Content-Security-Policy")
    for corpo in re.findall(r"<script>(.*?)</script>", html_pagina, re.S):
        hsh = "sha256-" + base64.b64encode(hashlib.sha256(corpo.encode()).digest()).decode()
        assert hsh in csp, f"script embutido mudou: coloque '{hsh}' no Content-Security-Policy do vercel.json"


def render_404():
    out = ((ROOT / "build" / "404.template.html").read_text(encoding="utf-8")
           .replace("{{WHATSAPP}}", WHATSAPP).replace("{{ANALYTICS}}", analytics()))
    assert "{{" not in out, "placeholder sem substituir"
    return out


def render(com_natal, inline=False, so_abertura=False):
    tpl = (ROOT / "build" / "index.template.html").read_text(encoding="utf-8")
    cardapio = '<div class="menu-columns">' + "".join(categoria(c) for c in CATEGORIAS) + "</div>"
    css = ('<style>' + (ROOT / "assets/css/styles.css").read_text(encoding="utf-8").replace("../video/", "assets/video/").replace("../fonts/", "assets/fonts/") + '</style>') if inline \
        else '<link rel="stylesheet" href="assets/css/styles.css">'
    js = ('<script>' + (ROOT / "assets/js/main.js").read_text(encoding="utf-8") + '</script>') if inline \
        else '<script src="assets/js/main.js" defer></script>'
    out = (tpl.replace("{{CSS}}", css).replace("{{JS}}", js)
           .replace("{{SITE_URL}}", SITE_URL).replace("{{WHATSAPP}}", WHATSAPP)
           .replace("{{ACUT_WHATSAPP}}", ACUT_WHATSAPP)
           .replace("{{MARQUEE}}", marquee())
           .replace("{{ANALYTICS}}", analytics(inline))
           .replace("{{CARDAPIO}}", cardapio)
           .replace("{{ENCOMENDA}}", encomenda())
           .replace("{{PREPARO_FOTO}}", img(*PREPARO_FOTO, sizes="(min-width: 1000px) 42vw, 100vw").replace('<img ', '<img class="split-media" '))
           .replace("{{NATAL_SECAO}}", secao_natal() if com_natal else "")
           .replace("{{NATAL_NAV}}", '<a href="#natal">Natal</a>' if com_natal else ""))
    if inline:
        for arq in ["logo-homemade-branco.svg", "favicon.svg"]:
            data = base64.b64encode((ROOT / "assets/img" / arq).read_bytes()).decode()
            out = out.replace(f"assets/img/{arq}", f"data:image/svg+xml;base64,{data}")
        for arq in ["favicon-32.png", "apple-touch-icon.png"]:
            data = base64.b64encode((ROOT / "assets/img" / arq).read_bytes()).decode()
            out = out.replace(f"assets/img/{arq}", f"data:image/png;base64,{data}")
    if so_abertura:
        ini = out.index("<!-- HERO_END -->")
        fim = out.index("</main>")
        out = out[:ini] + out[fim:]
        f_ini = out.index('<footer'); f_fim = out.index('</footer>') + len('</footer>')
        out = out[:f_ini] + out[f_fim:]
    assert "{{" not in out, "placeholder sem substituir"
    return out


if __name__ == "__main__":
    checar_csp(render(True))
    (ROOT / "index.html").write_text(render(True), encoding="utf-8")
    (ROOT / "404.html").write_text(render_404(), encoding="utf-8")
    (ROOT / "sem-natal.html").write_text(render(False), encoding="utf-8")
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "preview-com-natal.html").write_text(render(True, inline=True), encoding="utf-8")
    (dist / "preview-sem-natal.html").write_text(render(False, inline=True), encoding="utf-8")
    (dist / "preview-abertura.html").write_text(render(True, inline=True, so_abertura=True), encoding="utf-8")
    print("ok")
