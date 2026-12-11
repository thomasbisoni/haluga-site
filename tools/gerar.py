"""Gera as páginas internas da HALUGA a partir de tools/dados.py.

Uso:  python3 tools/gerar.py            -> grava em public/ (só páginas prontas) e atualiza o sitemap
      python3 tools/gerar.py --previa   -> grava também as páginas de equipamento em rascunho
                                           em previa/ (fora de public/, não vai ao ar)
"""
import html, json, os, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from dados import EMPRESA as E, CATEGORIAS, ITENS, UNIDADES, pronto

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(RAIZ, "public")
PREVIA = os.path.join(RAIZ, "previa")
HOJE = "2026-12-09"
esc = html.escape
CUR = ' aria-current="page"'
LAZY = ' loading="lazy"'
PRIO = ' fetchpriority="high"'
CAT = {c["slug"]: c for c in CATEGORIAS}
ATIVOS = [i for i in ITENS if not i["substituto"]]

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm4.5 12.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4a.5.5 0 0 0 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.7-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3Z"/></svg>'
FALTA = '<span class="falta">[PREENCHER]</span>'
ENDERECO = f'{E["rua"]}, {E["bairro"]}, {E["cidade"]}/{E["uf"]}, {E["cep"]}'
MAPA_Q = quote(f'{E["rua"]} - {E["bairro"]}, {E["cidade"]} - {E["uf"]}, {E["cep"]}')


def img_src(i):
    if i.get("foto"): return "/" + i["foto"].lstrip("/")
    if i.get("img"): return "/img/" + i["img"]
    return ""


def menu_unidades():
    itens = "".join(f'<a href="{u["url"]}">HALUGA {esc(u["cidade"])}<small>{esc(u["bairro"])}</small></a>' for u in UNIDADES)
    return f'<details class="dd"><summary>Unidades</summary><div class="menu">{itens}<a href="/unidades/"><small>Ver todas as unidades</small></a></div></details>'


def gerar_legal(caminho, titulo, title, meta, html_corpo):
    corpo = f'''<section class="hero"><div class="wrap">
<div class="crumbs"><a href="/">Início</a> / {titulo}</div>
<h1>{titulo}</h1>
<p>{esc(E["razao"])} · CNPJ {E["cnpj"]}</p>
</div></section>
<div class="zebra" aria-hidden="true"></div>
<section class="band"><div class="wrap doc">{html_corpo}</div></section>'''
    return pagina(caminho, title, meta, corpo, [ld_local()], atual=caminho)


def gerar_unidades():
    caminho = "/unidades/"
    cards = "".join(f'''<article class="card"><div class="bd">
<h3><a href="{u["url"]}">HALUGA {esc(u["cidade"])}</a></h3>
<p><b>{esc(u["bairro"])}</b><br>{esc(ENDERECO)}</p><p>{esc(E["horario"])}</p>
<div class="row"><a class="y" href="{u["url"]}">Ver unidade</a><a href="https://www.google.com/maps/dir/?api=1&amp;destination={MAPA_Q}" target="_blank" rel="noopener">Como chegar</a></div>
</div></article>''' for u in UNIDADES)
    corpo = f'''<section class="hero"><div class="wrap">
<div class="crumbs"><a href="/">Início</a> / Unidades</div>
<h1>Unidades <span>HALUGA</span></h1>
<p>Encontre a unidade mais perto da sua obra. Cada unidade atende a própria cidade e a região, com entrega e retirada na obra.</p>
</div></section>
<div class="zebra" aria-hidden="true"></div>
<section class="band"><div class="wrap"><h2>Nossas unidades</h2><div class="grid">{cards}</div></div></section>
{cta(caminho, "Peça seu orçamento", "Olá! Vim pelo site da HALUGA e gostaria de um orçamento.")}'''
    title = "Unidades HALUGA | Locação de Equipamentos"
    meta = "Unidades HALUGA Locação de Equipamentos: endereço, horário e contato de cada loja. Campinas – Jardim Novo Campos Elíseos, com entrega na obra."
    return pagina(caminho, title, meta, corpo, [ld_local()], atual=caminho)


def titulo(t):
    pequenas = {"de", "da", "do", "e", "a", "o", "em"}
    return " ".join(w if (w in pequenas or w[:1] == "(" or w[:1].isdigit()) else w[:1].upper() + w[1:] for w in t.split())


def wa(msg):
    return f'https://wa.me/{E["whatsapp"]}?text={quote(msg)}'


def ev(evento, pagina, equipamento="", categoria=""):
    a = f' data-evento="{evento}" data-pagina="{esc(pagina)}"'
    if equipamento: a += f' data-equipamento="{esc(equipamento)}"'
    if categoria: a += f' data-categoria="{esc(categoria)}"'
    return a


def ld_local():
    return {"@context": "https://schema.org", "@type": "LocalBusiness", "@id": E["site"] + "/#loja",
            "name": E["nome"], "legalName": E["razao"], "taxID": E["cnpj"], "url": E["site"] + "/",
            "telephone": "+" + E["whatsapp"], "email": E["email"], "image": E["site"] + "/og-image.png",
            "address": {"@type": "PostalAddress", "streetAddress": f'{E["rua"]} - {E["bairro"]}',
                        "addressLocality": E["cidade"], "addressRegion": E["uf"], "postalCode": E["cep"], "addressCountry": "BR"},
            "areaServed": E["cidades_entrega"], "openingHours": E["horario_ld"],
            "sameAs": ["https://instagram.com/" + E["instagram"]]}


def pagina(caminho, title, meta, corpo, ld=None, atual="", robots="index,follow", og_type="website", og_image=None, head_extra=""):
    url = E["site"] + caminho
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld or []))
    nav = [("/equipamentos/", "Equipamentos")] + [(f'/equipamentos/{c["slug"]}', c["nome"]) for c in CATEGORIAS]
    navh = "".join(f'<a href="{h}"{CUR if h == atual else ""}>{t}</a>' for h, t in nav)
    sub = navh + f'<a href="/unidades/"{CUR if atual in ("/unidades/",) + tuple(u["url"] for u in UNIDADES) else ""}>Unidades</a>'
    navh += menu_unidades()
    cats_foot = "".join(f'<li><a href="/equipamentos/{c["slug"]}">{c["nome"]}</a></li>' for c in CATEGORIAS)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<!-- Google tag (GA4 G-8E69CESTZ3) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MQXBBDRB"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image or E["site"] + "/og-image.png"}">
<meta property="og:locale" content="pt_BR">
<meta name="theme-color" content="#FFC800">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/paginas.css">
<link rel="alternate" type="application/rss+xml" title="Blog HALUGA" href="{E["site"]}/blog/feed.xml">
{head_extra}{lds}</head>
<body>
<header class="top"><div class="wrap">
  <a class="logo" href="/" aria-label="HALUGA Locação de Equipamentos — página inicial"><img src="/assets/haluga-logo.svg" width="160" height="50" alt="HALUGA Locação de Equipamentos"></a>
  <nav aria-label="Principal">{navh}</nav>
  <a class="btn y" href="{wa("Olá! Vim pelo site da HALUGA e gostaria de um orçamento.")}" target="_blank" rel="noopener"{ev("clique_whatsapp", caminho)}>{WA_SVG}<span>Orçamento</span></a>
</div></header>
<nav class="sub" aria-label="Categorias"><div class="wrap">{sub}</div></nav>
<main>
{corpo}
</main>
<footer class="foot"><div class="wrap">
  <div><a href="/"><img src="/assets/haluga-logo.svg" width="148" height="46" alt="HALUGA Locação de Equipamentos"></a></div>
  <div><b>Unidades</b><p><a href="/campinas/">Campinas – Jardim Novo Campos Elíseos</a><br>{esc(E["rua"])} · CEP {E["cep"]}</p><p><a href="/unidades/">Ver todas as unidades</a></p></div>
  <div><b>Atendimento</b><p>{esc(E["horario"])}</p><p>WhatsApp <a href="{wa("Olá! Vim pelo site da HALUGA.")}"{ev("clique_whatsapp", caminho)}>{E["whatsapp_txt"]}</a><br><a href="tel:+{E["whatsapp"]}"{ev("clique_telefone", caminho)}>Ligar</a> · <a href="mailto:{E["email"]}">{E["email"]}</a></p></div>
  <div><b>Equipamentos</b><ul>{cats_foot}<li><a href="/equipamentos/">Ver todos</a></li><li><a href="/blog/">Blog: dicas de obra</a></li></ul></div>
  <p class="legal">© 2026 {E["razao"]} · CNPJ {E["cnpj"]} · haluga.com.br · <a href="https://instagram.com/{E["instagram"]}" target="_blank" rel="noopener">@{E["instagram"]}</a> · <a href="/privacidade">Política de Privacidade</a> · <a href="/exclusao-de-dados">Exclusão de dados</a></p>
</div></footer>
<a class="fab" href="{wa("Olá! Vim pelo site da HALUGA e gostaria de um orçamento.")}" target="_blank" rel="noopener" aria-label="Falar no WhatsApp"{ev("clique_whatsapp", caminho)}>{WA_SVG}<span>WhatsApp</span></a>
<script src="/assets/eventos.js" defer></script>
</body>
</html>
'''


def card_item(i, caminho, publicado):
    c = CAT[i["cat"]]
    href = f'/equipamentos/{i["slug"]}'
    nome = f'<a href="{href}">{esc(i["nome"])}</a>' if publicado else esc(i["nome"])
    foto = f'<img src="{img_src(i)}" alt="{esc(i["nome"])} para aluguel - HALUGA" loading="lazy" width="512" height="384">' if img_src(i) else f'<img class="ic" src="/assets/ic-{c["icone"]}.svg" alt="" width="96" height="96">'
    ver = f'<a href="{href}">Ver detalhes</a>' if publicado else ''
    return f'''<article class="card"><div class="ph">{foto}<span class="tag">{c["nome"]}</span></div><div class="bd">
<h3>{nome}</h3><p>{esc(i["para_que"].split(". ")[0].rstrip(".") + ".")}</p>
<div class="row"><a class="y" href="{wa(f'Olá! Vim pelo site e quero orçar o aluguel de {i["nome"].lower()}.')}" target="_blank" rel="noopener"{ev("orcar", caminho, i["nome"], c["nome"])}>Orçar no WhatsApp</a>{ver}</div></div></article>'''


def passos():
    cid = ", ".join(E["cidades_entrega"][:-1]) + " e " + E["cidades_entrega"][-1]
    return f'''<div class="steps">
<div><b>1. Peça o orçamento</b>Mande no WhatsApp o equipamento, o período e o endereço da obra.</div>
<div><b>2. Receba na obra</b>Entregamos e retiramos em {cid}, ou você retira na loja.</div>
<div><b>3. Devolva no prazo</b>Diária, semana, quinzena ou mês. Precisa de mais dias? É só avisar antes.</div>
</div>'''


def cta(caminho, texto, msg, cat=""):
    return f'''<section class="cta"><div class="wrap"><div><h2>{texto}</h2><p>Atendimento {esc(E["horario"].lower())}.</p></div>
<a class="btn" href="{wa(msg)}" target="_blank" rel="noopener"{ev("clique_whatsapp", caminho, categoria=cat)}>{WA_SVG}Orçar no WhatsApp</a></div></section>'''


def gerar_categoria(c, publicados):
    caminho = f'/equipamentos/{c["slug"]}'
    itens = [i for i in ATIVOS if i["cat"] == c["slug"]]
    cards = "".join(card_item(i, caminho, i["slug"] in publicados) for i in itens)
    outras = " · ".join(f'<a href="/equipamentos/{o["slug"]}">{o["nome"]}</a>' for o in CATEGORIAS if o is not c)
    corpo = f'''<section class="hero"><div class="wrap">
<div class="crumbs"><a href="/">Início</a> / <a href="/equipamentos/">Equipamentos</a> / {c["nome"]}</div>
<h1>{esc(c["h1"]).replace("Campinas", "<span>Campinas</span>")}</h1>
<p>{esc(c["intro"])}</p>
<div class="acts"><a class="btn y" href="{wa(f'Olá! Vim pelo site e quero orçar o aluguel de {c["nome"].lower()}.')}" target="_blank" rel="noopener"{ev("clique_whatsapp", caminho, categoria=c["nome"])}>{WA_SVG}Orçar no WhatsApp</a></div>
</div></section>
<div class="zebra" aria-hidden="true"></div>
<section class="band"><div class="wrap">
<h2>{c["nome"]} para alugar</h2>
<p class="muted">Valores e disponibilidade são confirmados no atendimento.</p>
<div class="grid">{cards}</div>
</div></section>
<section class="band" style="background:var(--soft)"><div class="wrap">
<h2>Como funciona</h2>{passos()}
<p style="margin-top:26px">Outras categorias: {outras}</p>
</div></section>
{cta(caminho, c["cta"], f"Olá! Vim pelo site e quero orçar o aluguel de {c['nome'].lower()}.", c["nome"])}'''
    ld = [ld_local(), {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": E["site"] + "/"},
        {"@type": "ListItem", "position": 2, "name": "Equipamentos", "item": E["site"] + "/equipamentos/"},
        {"@type": "ListItem", "position": 3, "name": c["nome"], "item": E["site"] + caminho}]}]
    return pagina(caminho, c["title"], c["meta"], corpo, ld, atual=caminho)


def gerar_indice(publicados):
    caminho = "/equipamentos/"
    cats = "".join(f'''<article class="card"><div class="ph"><img class="ic" src="/assets/ic-{c["icone"]}.svg" alt="" width="96" height="96"></div><div class="bd">
<h3><a href="/equipamentos/{c["slug"]}">{c["nome"]}</a></h3><p>{esc(c["intro"].split(". ")[0] + ".")}</p>
<div class="row"><a class="y" href="/equipamentos/{c["slug"]}">Ver {c["nome"].lower()}</a></div></div></article>''' for c in CATEGORIAS)
    lista = "".join(card_item(i, caminho, i["slug"] in publicados) for i in ATIVOS)
    corpo = f'''<section class="hero"><div class="wrap">
<div class="crumbs"><a href="/">Início</a> / Equipamentos</div>
<h1>Equipamentos para alugar em <span>Campinas</span></h1>
<p>Andaimes, betoneiras, ferramentas e jardinagem, por diária, semana, quinzena ou mês. Entrega e retirada na obra em Campinas e região.</p>
</div></section>
<div class="zebra" aria-hidden="true"></div>
<section class="band"><div class="wrap"><h2>Categorias</h2><div class="grid">{cats}</div></div></section>
<section class="band" style="background:var(--soft)"><div class="wrap"><h2>Todos os equipamentos</h2>
<p class="muted">Valores e disponibilidade são confirmados no atendimento.</p><div class="grid">{lista}</div></div></section>
{cta(caminho, "Não achou o que precisa?", "Olá! Vim pelo site da HALUGA e procuro um equipamento que não achei na lista.")}'''
    title = "Aluguel de Equipamentos para Obra em Campinas | HALUGA"
    meta = "Aluguel de andaimes, betoneiras, ferramentas e equipamentos de jardinagem em Campinas. Diária, semana ou mês, com entrega na obra. Orçamento no WhatsApp."
    return pagina(caminho, title, meta, corpo, [ld_local()], atual=caminho)


def gerar_campinas():
    caminho = "/campinas/"
    cidades = "".join(f"<li>{c}</li>" for c in E["cidades_entrega"])
    cats = " · ".join(f'<a href="/equipamentos/{c["slug"]}">{c["nome"]}</a>' for c in CATEGORIAS)
    corpo = f'''<section class="hero"><div class="wrap">
<div class="crumbs"><a href="/">Início</a> / <a href="/unidades/">Unidades</a> / Campinas – Jardim Novo Campos Elíseos</div>
<h1>HALUGA <span>Campinas</span></h1>
<p><b>Unidade Jardim Novo Campos Elíseos.</b> Locação de equipamentos com entrega e retirada na obra em Campinas e cidades vizinhas.</p>
<div class="acts"><a class="btn y" href="https://www.google.com/maps/dir/?api=1&amp;destination={MAPA_Q}" target="_blank" rel="noopener">Como chegar</a>
<a class="btn o" href="{wa("Olá! Vim pelo site da HALUGA e gostaria de um orçamento.")}" target="_blank" rel="noopener"{ev("clique_whatsapp", caminho)}>{WA_SVG}WhatsApp</a></div>
</div></section>
<div class="zebra" aria-hidden="true"></div>
<section class="band"><div class="wrap cols">
<div class="mapa"><iframe title="Mapa da HALUGA em Campinas" src="https://maps.google.com/maps?q={MAPA_Q}&amp;z=16&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
<div><h2>Endereço e horário</h2>
<div class="info">
<div><b>Endereço</b>{esc(ENDERECO)}</div>
<div><b>Horário</b>{esc(E["horario"])}</div>
<div><b>WhatsApp</b><a href="{wa("Olá! Vim pelo site da HALUGA.")}"{ev("clique_whatsapp", caminho)}>{E["whatsapp_txt"]}</a> · <a href="tel:+{E["whatsapp"]}"{ev("clique_telefone", caminho)}>Ligar</a></div>
<div><b>E-mail</b><a href="mailto:{E["email"]}">{E["email"]}</a></div>
</div></div>
</div></section>
<section class="band" style="background:var(--soft)"><div class="wrap">
<h2>Onde entregamos</h2>
<p>Entrega e retirada na obra nestas cidades. O frete é informado no orçamento.</p>
<ul class="cities">{cidades}</ul>
<p style="margin-top:26px">Equipamentos: {cats}</p>
</div></section>
{cta(caminho, "Peça seu orçamento", "Olá! Vim pelo site da HALUGA e gostaria de um orçamento.")}'''
    title = "HALUGA Campinas – Jd. Novo Campos Elíseos | Unidade"
    meta = "Loja HALUGA em Campinas: Rua Piracicaba, 50, Jd. Novo Campos Elíseos. Locação de equipamentos com entrega em Campinas, Hortolândia, Sumaré e região."
    return pagina(caminho, title, meta, corpo, [ld_local()], atual=caminho)


def gerar_item(i, rascunho):
    c = CAT[i["cat"]]
    caminho = f'/equipamentos/{i["slug"]}'
    nome_min = i["nome"].lower()
    if img_src(i):
        foto = f'<img src="{img_src(i)}" alt="{esc(i["nome"])} para aluguel - HALUGA" width="800" height="600">'
    else:
        foto = f'<div style="text-align:center;padding:20px">{FALTA}<p class="note">Foto real do equipamento</p></div>'
    aviso_foto = '' if i["foto"] else '<p class="note">Imagem ilustrativa. O modelo disponível é confirmado no atendimento.</p>'
    specs = i["specs"] or [("Marca / modelo", None), ("Potência", None), ("Capacidade", None), ("Peso", None)]
    specs_h = "".join(f'<tr><th>{esc(k)}</th><td class="v">{esc(v) if v else FALTA}</td></tr>' for k, v in specs)
    pr = i["precos"] or {}
    precos_h = "".join(f'<tr><th>{t}</th><td class="v">{esc(pr[k]) if pr.get(k) else FALTA}</td></tr>'
                       for k, t in (("diaria", "Diária"), ("semana", "Semana"), ("quinzena", "Quinzena"), ("mes", "Mês")))
    if rascunho or i["specs"] or i["precos"]:
        bloco_dados = f'''<h2>Especificações</h2>
<table class="dados">{specs_h}</table>
<h2 style="margin-top:34px">Preços de locação</h2>
<table class="dados">{precos_h}</table>
<p class="note">Frete de entrega e retirada informado no orçamento.</p>'''
    else:
        bloco_dados = f'''<h2>Modelo, especificações e valores</h2>
<p>Alugamos por <b>diária, semana, quinzena ou mês</b>. Fale com a gente no WhatsApp para saber o modelo disponível, as especificações e o valor de cada período, com o frete de entrega e retirada na obra.</p>
<a class="btn y" href="{wa(f'Olá! Vim pelo site e quero saber o modelo e os valores de aluguel de {i["nome"].lower()}.')}" target="_blank" rel="noopener"{ev("orcar", caminho, i["nome"], c["nome"])}>{WA_SVG}Consultar valores no WhatsApp</a>
<p class="note" style="margin-top:14px">Atendimento {esc(E["horario"].lower())}.</p>'''
    irmaos = [x for x in ATIVOS if x["cat"] == i["cat"] and x is not i][:3]
    veja = "".join(f'<li><a href="/equipamentos/{x["slug"]}">{esc(x["nome"])}</a></li>' for x in irmaos)
    msg = f"Olá! Vim pelo site e quero orçar o aluguel de {nome_min}."
    corpo = f'''<section class="hero"><div class="wrap">
<div class="crumbs"><a href="/">Início</a> / <a href="/equipamentos/">Equipamentos</a> / <a href="/equipamentos/{c["slug"]}">{c["nome"]}</a> / {esc(i["nome"])}</div>
<h1>Aluguel de {esc(nome_min)} em <span>Campinas</span></h1>
<p>{esc(i["para_que"])}</p>
<div class="acts"><a class="btn y" href="{wa(msg)}" target="_blank" rel="noopener"{ev("clique_whatsapp", caminho, i["nome"], c["nome"])}>{WA_SVG}Orçar no WhatsApp</a></div>
</div></section>
<div class="zebra" aria-hidden="true"></div>
<section class="band"><div class="wrap cols">
<div><div class="foto">{foto}</div>{aviso_foto}</div>
<div>{bloco_dados}</div></div></section>
<section class="band" style="background:var(--soft)"><div class="wrap">
<h2>Como funciona</h2>{passos()}
<h3 style="margin-top:34px">Veja também</h3>
<ul>{veja}<li><a href="/equipamentos/{c["slug"]}">Todos os equipamentos de {c["nome"].lower()}</a></li><li><a href="/equipamentos/">Ver todas as categorias</a></li></ul>
</div></section>
{cta(caminho, f"Orçar {nome_min}", msg, c["nome"])}'''
    prod = {"@context": "https://schema.org", "@type": "Product", "name": f'Aluguel de {i["nome"]}',
            "description": i["para_que"], "category": c["nome"], "brand": {"@type": "Brand", "name": "HALUGA"},
            "url": E["site"] + caminho}
    if img_src(i): prod["image"] = E["site"] + img_src(i)
    if pronto(i):
        prod["offers"] = {"@type": "Offer", "priceCurrency": "BRL", "seller": {"@id": E["site"] + "/#loja"},
                          "price": i["precos"]["diaria"].replace("R$", "").strip().replace(".", "").replace(",", "."),
                          "availability": "https://schema.org/InStock"}
    title = f'Aluguel de {titulo(i["nome"])} em Campinas | HALUGA'
    meta = f'Aluguel de {nome_min} em Campinas por diária, semana, quinzena ou mês, com entrega e retirada na obra. Orçamento pelo WhatsApp.'
    return pagina(caminho, title, meta, corpo, [prod], atual=f'/equipamentos/{c["slug"]}',
                  robots="noindex,nofollow" if rascunho else "index,follow")


def gravar(base, rel, conteudo):
    p = os.path.join(base, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(conteudo)
    return p


def main():
    previa = "--previa" in sys.argv
    publicados = {i["slug"] for i in ATIVOS if i["publicar"]}
    gravar(PUB, "equipamentos/index.html", gerar_indice(publicados))
    for c in CATEGORIAS:
        gravar(PUB, f'equipamentos/{c["slug"]}.html', gerar_categoria(c, publicados))
    gravar(PUB, "campinas/index.html", gerar_campinas())
    gravar(PUB, "unidades/index.html", gerar_unidades())
    import legal
    gravar(PUB, "privacidade.html", gerar_legal("/privacidade", "Política de Privacidade", "Política de Privacidade | HALUGA",
           "Como a HALUGA coleta, usa, compartilha e protege seus dados pessoais, conforme a LGPD, e como exercer seus direitos.", legal.PRIVACIDADE))
    gravar(PUB, "exclusao-de-dados.html", gerar_legal("/exclusao-de-dados", "Exclusão de dados", "Exclusão de Dados | HALUGA",
           "Como pedir a exclusão dos seus dados pessoais na HALUGA, inclusive os do WhatsApp e do Instagram. Resposta em até 15 dias.", legal.EXCLUSAO))
    for i in ATIVOS:
        alvo = os.path.join(PUB, "equipamentos", i["slug"] + ".html")
        if i["slug"] in publicados:
            gravar(PUB, f'equipamentos/{i["slug"]}.html', gerar_item(i, False))
        else:
            if os.path.exists(alvo): os.remove(alvo)
            if previa: gravar(PREVIA, f'equipamentos/{i["slug"]}.html', gerar_item(i, True))
    urls = ["/", "/equipamentos/", "/unidades/", "/campinas/", "/privacidade", "/exclusao-de-dados"] + [f'/equipamentos/{c["slug"]}' for c in CATEGORIAS] + [f"/equipamentos/{s}" for s in sorted(publicados)]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{E['site']}{u}</loc><lastmod>{HOJE}</lastmod></url>\n" for u in urls)
    open(os.path.join(PUB, "sitemap.xml"), "w").write(sm + "</urlset>\n")
    print(f"{len(urls)} URLs no sitemap; equipamentos publicados: {sorted(publicados) or 'nenhum'}")


if __name__ == "__main__":
    main()
