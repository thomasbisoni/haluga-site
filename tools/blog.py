"""Blog da HALUGA: gera /blog/ a partir de conteudo/blog/<slug>/artigo.json.

Quem publica é a Central Editorial (perfil HALUGA). Ela só precisa:
  1. criar a pasta conteudo/blog/<slug>/ com artigo.json e a imagem de capa (capa.jpg ou capa.png/webp);
  2. rodar  python3 tools/blog.py  na raiz do repositório;
  3. fazer commit de conteudo/blog/ e public/blog/ (+ public/sitemap.xml e public/robots.txt) e push na main.
O visual, as categorias e as regras de SEO ficam aqui no site; a Central não mexe em HTML.

Formato do artigo.json (campos com * são obrigatórios):
{
  "titulo"*: "Alugar ou comprar betoneira?",          # até ~65 caracteres
  "descricao"*: "Resumo para o Google, até 155 caracteres.",
  "data"*: "2026-12-10" ou "2026-12-10T09:00:00-03:00",
  "atualizado": "2026-12-12",                        # opcional
  "categoria"*: "locacao-de-equipamentos",           # slug de CATEGORIAS_BLOG
  "categorias_extras": ["construcao-e-reforma"],     # opcional (tema duplo)
  "autor": "Equipe HALUGA",                          # padrão: Equipe HALUGA
  "capa"*: "capa.jpg",                               # arquivo na mesma pasta, horizontal, >= 1600 px de largura
  "capa_alt"*: "Descrição da imagem",
  "capa_credito": "Imagem ilustrativa",              # opcional
  "corpo_html" ou "corpo_md"*: "...",                # HTML simples (h2,h3,p,ul,ol,li,strong,em,a,blockquote,table) ou Markdown simples
                                                     # (Markdown aceita tabela: | Critério | Produto A | Produto B | + linha |---|---|---|)
  "equipamentos": ["betoneira-400-litros"],          # opcional: slugs de tools/dados.py, viram cards com link e botão de orçamento
  "faq": [{"pergunta": "...", "resposta": "..."}],   # opcional: vira bloco de perguntas e FAQPage para o Google
  "tags": ["betoneira", "concreto"],                 # opcional
  "fontes": [{"titulo": "Nome da página/estudo", "url": "https://...", "veiculo": "ABCP", "data": "2026-11-20"}],
                                                     # obrigatório para materiais (>=3), novidades (>=3) e economia (>=2);
                                                     # todo número, norma ou dado técnico do texto precisa estar numa fonte daqui
  "rascunho": false                                  # true = não publica
}
"""
import html, json, math, os, re, shutil, sys, unicodedata
from datetime import datetime, timezone, timedelta
from email.utils import format_datetime
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(__file__))
import gerar as G
from dados import EMPRESA as E, ITENS, CATEGORIAS

RAIZ = G.RAIZ
CONTEUDO = os.path.join(RAIZ, "conteudo", "blog")
SAIDA = os.path.join(G.PUB, "blog")
BRT = timezone(timedelta(hours=-3))
POR_PAGINA = 12
esc = html.escape
CUR = ' aria-current="page"'
LAZY = ' loading="lazy"'
PRIO = ' fetchpriority="high"'
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]

CATEGORIAS_BLOG = [
    {"slug": "locacao-de-equipamentos", "nome": "Locação de equipamentos", "icone": "equipamentos",
     "descricao": "Qual equipamento alugar, por quanto tempo e como aproveitar melhor a locação."},
    {"slug": "construcao-e-reforma", "nome": "Construção e reforma", "icone": "betoneiras",
     "descricao": "Dicas práticas para obra e reforma: concreto, alvenaria, piso, demolição e acabamento."},
    {"slug": "andaimes-e-trabalho-em-altura", "nome": "Andaimes e altura", "icone": "andaimes",
     "descricao": "Montagem, uso e cuidados com andaimes, escoras e escadas."},
    {"slug": "jardinagem", "nome": "Jardinagem", "icone": "jardinagem",
     "descricao": "Limpeza de terreno, corte de grama, poda e manutenção de jardim."},
    {"slug": "limpeza", "nome": "Limpeza", "icone": "entregas",
     "descricao": "Limpeza de obra, fachada, piso e área externa."},
    {"slug": "seguranca-na-obra", "nome": "Segurança na obra", "icone": "ferramentas",
     "descricao": "EPI, uso seguro de máquinas e cuidados no canteiro."},
    {"slug": "comparativos", "nome": "Comparativos e guias de compra", "icone": "ferramentas", "min_fontes": 3,
     "descricao": "Tipo A ou tipo B? Esta marca ou aquela? Comparações lado a lado para você escolher o produto certo para cada caso."},
    {"slug": "materiais-de-construcao", "nome": "Materiais de construção", "icone": "betoneiras", "min_fontes": 3,
     "descricao": "Cimento, argamassa, concreto, blocos e acabamentos: como escolher, combinar e render mais, com base em fontes técnicas."},
    {"slug": "economia-na-obra", "nome": "Economia na obra", "icone": "equipamentos", "min_fontes": 2,
     "descricao": "Formas comprovadas de gastar menos na obra e na reforma, sem perder qualidade."},
    {"slug": "novidades-da-construcao", "nome": "Novidades da construção", "icone": "andaimes", "min_fontes": 3,
     "descricao": "Lançamentos, técnicas, normas e tendências da construção civil, sempre com a fonte."},
]
CATB = {c["slug"]: c for c in CATEGORIAS_BLOG}
ITEM = {i["slug"]: i for i in ITENS}
CATEQ = {c["slug"]: c for c in CATEGORIAS}


def slugify(t):
    t = unicodedata.normalize("NFD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


# ---------- corpo: HTML limpo ou Markdown simples ----------
PERMITIDAS = {"h2", "h3", "h4", "p", "ul", "ol", "li", "strong", "b", "em", "i", "a", "blockquote", "br",
              "table", "thead", "tbody", "tr", "th", "td", "figure", "figcaption", "img"}
ATRIBUTOS = {"a": {"href", "title"}, "img": {"src", "alt", "width", "height"}, "th": {"colspan", "rowspan"}, "td": {"colspan", "rowspan"}}


class Limpa(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.pular = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "iframe"):
            self.pular += 1; return
        if self.pular or tag not in PERMITIDAS: return
        a = []
        for k, v in attrs:
            if k in ATRIBUTOS.get(tag, ()) and v is not None:
                if k in ("href", "src") and re.match(r"\s*(javascript|data):", v, re.I): continue
                a.append(f' {k}="{esc(v)}"')
        if tag == "a":
            href = dict(attrs).get("href", "") or ""
            if href.startswith("http") and "haluga.com.br" not in href:
                a.append(' target="_blank" rel="noopener"')
        if tag == "img": a.append(' loading="lazy"')
        self.out.append(f"<{tag}{''.join(a)}>")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "iframe"):
            self.pular = max(0, self.pular - 1); return
        if self.pular or tag not in PERMITIDAS or tag in ("br", "img"): return
        self.out.append(f"</{tag}>")

    def handle_data(self, d):
        if not self.pular: self.out.append(esc(d, quote=False))


def limpar_html(h):
    p = Limpa(); p.feed(h); p.close()
    return "".join(p.out)


def inline_md(t):
    t = esc(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    return t


def md_para_html(md):
    out, lista, par = [], None, []

    def fecha_par():
        if par: out.append("<p>" + inline_md(" ".join(par)) + "</p>"); par.clear()

    def fecha_lista():
        nonlocal lista
        if lista: out.append(f"</{lista}>"); lista = None

    linhas = md.replace("\r", "").split("\n")
    k = 0
    while k < len(linhas):
        l = linhas[k].strip()
        k += 1
        if not l:
            fecha_par(); fecha_lista(); continue
        if l.startswith("|") and k < len(linhas) and re.match(r"^\|?\s*:?-{2,}", linhas[k].strip()):
            fecha_par(); fecha_lista()
            cel = lambda x: [c.strip() for c in x.strip().strip("|").split("|")]
            cab = cel(l); k += 1; corpo = []
            while k < len(linhas) and linhas[k].strip().startswith("|"):
                corpo.append(cel(linhas[k])); k += 1
            out.append("<table><thead><tr>" + "".join(f"<th>{inline_md(c)}</th>" for c in cab) + "</tr></thead><tbody>" +
                       "".join("<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in r) + "</tr>" for r in corpo) + "</tbody></table>")
            continue
        m = re.match(r"(#{2,4})\s+(.*)", l)
        if m:
            fecha_par(); fecha_lista(); n = len(m.group(1)); out.append(f"<h{n}>{inline_md(m.group(2))}</h{n}>"); continue
        m = re.match(r"[-*]\s+(.*)", l) or None
        o = re.match(r"\d+[.)]\s+(.*)", l)
        if m or o:
            fecha_par(); tipo = "ul" if m else "ol"
            if lista != tipo: fecha_lista(); out.append(f"<{tipo}>"); lista = tipo
            out.append("<li>" + inline_md((m or o).group(1)) + "</li>"); continue
        if l.startswith(">"):
            fecha_par(); fecha_lista(); out.append("<blockquote><p>" + inline_md(l.lstrip("> ")) + "</p></blockquote>"); continue
        fecha_lista(); par.append(l)
    fecha_par(); fecha_lista()
    return "\n".join(out)


def com_ancoras(corpo):
    """Dá id aos h2 e devolve (html, sumário)."""
    sumario, usados = [], set()

    def troca(m):
        txt = re.sub(r"<[^>]+>", "", m.group(2))
        sid = slugify(html.unescape(txt))[:60] or "secao"
        base, k = sid, 2
        while sid in usados: sid = f"{base}-{k}"; k += 1
        usados.add(sid); sumario.append((sid, html.unescape(txt)))
        return f'<h2 id="{sid}"{m.group(1)}>{m.group(2)}</h2>'
    return re.sub(r"<h2([^>]*)>(.*?)</h2>", troca, corpo, flags=re.S), sumario


# ---------- leitura ----------
def ler_data(s):
    s = str(s)
    d = datetime.fromisoformat(s) if "T" in s else datetime.fromisoformat(s + "T09:00:00")
    return d if d.tzinfo else d.replace(tzinfo=BRT)


def data_br(d):
    return f"{d.day:02d} {MESES[d.month - 1]} {d.year}"


def ler_artigos():
    arts, erros = [], []
    if not os.path.isdir(CONTEUDO): return arts, erros
    for slug in sorted(os.listdir(CONTEUDO)):
        pasta = os.path.join(CONTEUDO, slug)
        arq = os.path.join(pasta, "artigo.json")
        if not os.path.isfile(arq): continue
        try:
            a = json.load(open(arq, encoding="utf-8"))
        except Exception as e:
            erros.append(f"{slug}: artigo.json inválido ({e})"); continue
        if a.get("rascunho"): continue
        falta = [k for k in ("titulo", "descricao", "data", "categoria", "capa", "capa_alt") if not a.get(k)]
        if not (a.get("corpo_html") or a.get("corpo_md")): falta.append("corpo_html/corpo_md")
        if a.get("categoria") and a["categoria"] not in CATB: erros.append(f'{slug}: categoria desconhecida "{a["categoria"]}"')
        if falta: erros.append(f"{slug}: faltam {', '.join(falta)}"); continue
        if slug != slugify(slug): erros.append(f"{slug}: nome da pasta deve ser só letras minúsculas, números e hífen"); continue
        if not os.path.isfile(os.path.join(pasta, a["capa"])): erros.append(f'{slug}: capa "{a["capa"]}" não encontrada'); continue
        for s in a.get("equipamentos", []):
            if s not in ITEM: erros.append(f'{slug}: equipamento "{s}" não existe em tools/dados.py (ignorado)')
        fontes = [f for f in a.get("fontes", []) if isinstance(f, dict) and str(f.get("url", "")).startswith("http") and f.get("titulo")]
        a["fontes"] = fontes
        minimo = max([CATB[c].get("min_fontes", 0) for c in [a.get("categoria")] + list(a.get("categorias_extras", [])) if c in CATB] or [0])
        if len(fontes) < minimo:
            erros.append(f"{slug}: faltam fontes (tem {len(fontes)}, a categoria exige {minimo})"); continue
        if len(a["descricao"]) > 160: erros.append(f"{slug}: descricao com {len(a['descricao'])} caracteres (ideal até 155)")
        a["slug"], a["pasta"] = slug, pasta
        a["dt"] = ler_data(a["data"])
        a["dt_mod"] = ler_data(a["atualizado"]) if a.get("atualizado") else a["dt"]
        a["autor"] = a.get("autor") or "Equipe HALUGA"
        corpo = limpar_html(a["corpo_html"]) if a.get("corpo_html") else md_para_html(a["corpo_md"])
        a["corpo"], a["sumario"] = com_ancoras(corpo)
        palavras = len(re.sub(r"<[^>]+>", " ", a["corpo"]).split())
        a["minutos"] = max(1, math.ceil(palavras / 200))
        a["cats"] = [a["categoria"]] + [c for c in a.get("categorias_extras", []) if c in CATB and c != a["categoria"]]
        a["url"] = f"/blog/{slug}/"
        arts.append(a)
    arts.sort(key=lambda x: x["dt"], reverse=True)
    return arts, erros


# ---------- imagens (capa grande + versão leve para celular) ----------
def gerar_capas(a):
    destino = os.path.join(SAIDA, a["slug"]); os.makedirs(destino, exist_ok=True)
    origem = os.path.join(a["pasta"], a["capa"])
    try:
        from PIL import Image, ImageOps
        im = ImageOps.exif_transpose(Image.open(origem)).convert("RGB")
        for nome, larg, q in (("capa.jpg", 1600, 80), ("capa-m.jpg", 800, 68)):
            alvo = os.path.join(destino, nome)
            if os.path.exists(alvo) and os.path.getmtime(alvo) >= os.path.getmtime(origem): continue
            w = min(larg, im.width)
            im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(alvo, "JPEG", quality=q, optimize=True, progressive=True)
        a["capa_w"], a["capa_h"] = 1600, round(im.height * 1600 / im.width)
    except ImportError:
        # Sem Pillow não dá para fazer a versão leve do celular: avisa e falha, para não publicar imagem pesada.
        raise SystemExit("ERRO: instale o Pillow (pip install Pillow) para gerar as capas do blog.")


def img_capa(a, classe="", lazy=True, sizes="(max-width:760px) 60vw, 800px"):
    return (f'<img class="{classe}" src="{a["url"]}capa-m.jpg" srcset="{a["url"]}capa-m.jpg 800w, {a["url"]}capa.jpg 1600w" '
            f'sizes="{sizes}" width="{a["capa_w"]}" height="{a["capa_h"]}" alt="{esc(a["capa_alt"])}"'
            f'{LAZY if lazy else PRIO}>')


# ---------- páginas ----------
COM_ARTIGOS = set()


def chips(atual=""):
    c = [f'<a href="/blog/"{CUR if atual == "" else ""}>Todos</a>']
    c += [f'<a href="/blog/categoria/{x["slug"]}/"{CUR if atual == x["slug"] else ""}>{x["nome"]}</a>' for x in CATEGORIAS_BLOG
          if x["slug"] in COM_ARTIGOS or x["slug"] == atual]
    return '<nav class="chips" aria-label="Categorias do blog">' + "".join(c) + "</nav>"


def card(a, grande=False):
    cat = CATB[a["categoria"]]
    return f'''<article class="post{' grande' if grande else ''}"><a class="ph" href="{a["url"]}" tabindex="-1" aria-hidden="true">{img_capa(a, sizes="(max-width:760px) 60vw, " + ("760px" if grande else "380px"))}</a>
<div class="bd"><a class="cat" href="/blog/categoria/{cat["slug"]}/">{cat["nome"]}</a>
<h{"2" if grande else "3"}><a href="{a["url"]}">{esc(a["titulo"])}</a></h{"2" if grande else "3"}>
{f'<p>{esc(a["descricao"])}</p>' if grande else ''}<p class="meta"><time datetime="{a["dt"].date().isoformat()}">{data_br(a["dt"])}</time> · {a["minutos"]} min de leitura</p></div></article>'''


def lista_pagina(arts, caminho, titulo_h1, intro, atual_cat, title, meta, pagina_n, total_pag, crumbs):
    destaque = arts[0] if (pagina_n == 1 and arts) else None
    resto = arts[1:] if destaque else arts
    if not arts:
        grade = '<p class="vazio">Ainda não há artigos aqui. Volte em breve.</p>'
    else:
        grade = (f'<div class="destaque">{card(destaque, True)}</div>' if destaque else "") + \
                (f'<div class="posts">{"".join(card(a) for a in resto)}</div>' if resto else "")
    pag = ""
    if total_pag > 1:
        base = caminho if pagina_n == 1 else caminho.rsplit("pagina/", 1)[0]
        links = []
        for n in range(1, total_pag + 1):
            href = base if n == 1 else f"{base}pagina/{n}/"
            links.append(f'<a href="{href}"{CUR if n == pagina_n else ""}>{n}</a>')
        pag = '<nav class="pag" aria-label="Páginas">' + "".join(links) + "</nav>"
    corpo = f'''<section class="hero"><div class="wrap">
<div class="crumbs">{crumbs}</div>
<h1>{titulo_h1}</h1><p>{esc(intro)}</p></div></section>
<div class="zebra" aria-hidden="true"></div>
<section class="band blog"><div class="wrap">{chips(atual_cat)}{grade}{pag}</div></section>
{G.cta(caminho, "Precisa de um equipamento para a sua obra?", "Olá! Vim pelo blog da HALUGA e gostaria de um orçamento.")}'''
    ld = [{"@context": "https://schema.org", "@type": "Blog", "name": "Blog HALUGA", "url": E["site"] + "/blog/",
           "publisher": {"@type": "Organization", "name": E["nome"], "logo": {"@type": "ImageObject", "url": E["site"] + "/icon-512.png"}}}]
    return G.pagina(caminho, title, meta, corpo, ld, atual=caminho,
                    robots="index,follow" if (pagina_n == 1 and arts) else "noindex,follow",
                    head_extra='<link rel="stylesheet" href="/blog/blog.css">\n')


def pagina_artigo(a, todos):
    cat = CATB[a["categoria"]]
    url = E["site"] + a["url"]
    sumario = ""
    if len(a["sumario"]) >= 3:
        sumario = '<nav class="sumario" aria-label="Neste artigo"><b>Neste artigo</b><ol>' + \
                  "".join(f'<li><a href="#{sid}">{esc(t)}</a></li>' for sid, t in a["sumario"]) + "</ol></nav>"
    eqs = [ITEM[s] for s in a.get("equipamentos", []) if s in ITEM]
    eq_html = ""
    if eqs:
        eq_html = '<section class="eqs"><h2>Equipamentos citados</h2><div class="grid">' + \
                  "".join(G.card_item(i, a["url"], i["publicar"]) for i in eqs) + "</div></section>"
    faq = a.get("faq") or []
    faq_html = ""
    if faq:
        faq_html = '<section class="faq"><h2>Perguntas frequentes</h2>' + "".join(
            f'<details><summary>{esc(f["pergunta"])}</summary><p>{esc(f["resposta"])}</p></details>' for f in faq) + "</section>"
    fontes_html = ""
    if a.get("fontes"):
        itens = []
        for f in a["fontes"]:
            extra = " · ".join(x for x in (f.get("veiculo", ""), data_br(ler_data(f["data"])) if f.get("data") else "") if x)
            itens.append(f'<li><a href="{esc(f["url"])}" target="_blank" rel="noopener">{esc(f["titulo"])}</a>{(" — " + esc(extra)) if extra else ""}</li>')
        fontes_html = '<section class="fontes"><h2>Fontes</h2><ol>' + "".join(itens) + "</ol></section>"
    rel = [x for x in todos if x is not a and set(x["cats"]) & set(a["cats"])][:3]
    if len(rel) < 3: rel += [x for x in todos if x is not a and x not in rel][:3 - len(rel)]
    rel_html = ('<section class="band" style="background:var(--soft)"><div class="wrap"><h2>Leia também</h2><div class="posts">' +
                "".join(card(x) for x in rel) + "</div></div></section>") if rel else ""
    txt_share = quote_url(a["titulo"] + " " + url)
    msg = "Olá! Li o artigo \"" + a["titulo"] + "\" no blog da HALUGA e gostaria de um orçamento."
    credito = f'<figcaption>{esc(a["capa_credito"])}</figcaption>' if a.get("capa_credito") else ""
    corpo = f'''<article class="artigo">
<header class="hero"><div class="wrap estreito">
<div class="crumbs"><a href="/">Início</a> / <a href="/blog/">Blog</a> / <a href="/blog/categoria/{cat["slug"]}/">{cat["nome"]}</a></div>
<a class="cat" href="/blog/categoria/{cat["slug"]}/">{cat["nome"]}</a>
<h1>{esc(a["titulo"])}</h1>
<p class="lead">{esc(a["descricao"])}</p>
<p class="meta">{esc(a["autor"])} · <time datetime="{a["dt"].isoformat()}">{data_br(a["dt"])}</time>{f' · atualizado em <time datetime="{a["dt_mod"].isoformat()}">{data_br(a["dt_mod"])}</time>' if a["dt_mod"] != a["dt"] else ''} · {a["minutos"]} min de leitura</p>
</div></header>
<div class="zebra" aria-hidden="true"></div>
<div class="wrap estreito corpo-art">
<figure class="capa">{img_capa(a, lazy=False, sizes="(max-width:760px) 60vw, 860px")}{credito}</figure>
{sumario}
<div class="texto">{a["corpo"]}</div>
<aside class="orcar"><div><b>Precisa desse equipamento?</b><p>A HALUGA aluga por diária, semana, quinzena ou mês, com entrega e retirada na obra em {", ".join(E["cidades_entrega"][:-1])} e {E["cidades_entrega"][-1]}.</p></div>
<a class="btn y" href="{G.wa(msg)}" target="_blank" rel="noopener"{G.ev("clique_whatsapp", a["url"], categoria="blog")}>{G.WA_SVG}Orçar no WhatsApp</a></aside>
{eq_html}{faq_html}{fontes_html}
<div class="share"><b>Compartilhe:</b>
<a href="https://wa.me/?text={txt_share}" target="_blank" rel="noopener">WhatsApp</a>
<a href="https://www.facebook.com/sharer/sharer.php?u={quote_url(url)}" target="_blank" rel="noopener">Facebook</a>
<a href="https://www.linkedin.com/sharing/share-offsite/?url={quote_url(url)}" target="_blank" rel="noopener">LinkedIn</a></div>
</div></article>
{rel_html}'''
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["titulo"], "description": a["descricao"],
           "image": [url + "capa.jpg"], "datePublished": a["dt"].isoformat(), "dateModified": a["dt_mod"].isoformat(),
           "author": {"@type": "Organization", "name": a["autor"], "url": E["site"] + "/"},
           "publisher": {"@type": "Organization", "name": E["nome"], "logo": {"@type": "ImageObject", "url": E["site"] + "/icon-512.png"}},
           "mainEntityOfPage": url, "articleSection": cat["nome"], "keywords": ", ".join(a.get("tags", [])), "inLanguage": "pt-BR",
           "citation": [f["url"] for f in a.get("fontes", [])]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Início", "item": E["site"] + "/"},
              {"@type": "ListItem", "position": 2, "name": "Blog", "item": E["site"] + "/blog/"},
              {"@type": "ListItem", "position": 3, "name": cat["nome"], "item": f'{E["site"]}/blog/categoria/{cat["slug"]}/'},
              {"@type": "ListItem", "position": 4, "name": a["titulo"], "item": url}]}]
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f["pergunta"], "acceptedAnswer": {"@type": "Answer", "text": f["resposta"]}} for f in faq]})
    title = a["titulo"] if len(a["titulo"]) > 50 else a["titulo"] + " | Blog HALUGA"
    extra = (f'<link rel="stylesheet" href="/blog/blog.css">\n<meta property="article:published_time" content="{a["dt"].isoformat()}">\n'
             f'<meta property="article:section" content="{esc(cat["nome"])}">\n<meta name="twitter:card" content="summary_large_image">\n'
             f'<meta property="og:image:alt" content="{esc(a["capa_alt"])}">\n'
             f'<link rel="preload" as="image" href="{a["url"]}capa-m.jpg" imagesrcset="{a["url"]}capa-m.jpg 800w, {a["url"]}capa.jpg 1600w" imagesizes="(max-width:760px) 60vw, 860px">\n')
    return G.pagina(a["url"], title, a["descricao"], corpo, ld, atual="/blog/", og_type="article",
                    og_image=url + "capa.jpg", head_extra=extra)


def quote_url(s):
    from urllib.parse import quote
    return quote(s, safe="")


def paginas_de(arts, caminho_base, **kw):
    total = max(1, math.ceil(max(0, len(arts) - 1) / POR_PAGINA)) if arts else 1
    saidas = []
    for n in range(1, total + 1):
        if n == 1: fatia = arts[:1 + POR_PAGINA]
        else: ini = 1 + POR_PAGINA * (n - 1); fatia = arts[ini:ini + POR_PAGINA]
        cam = caminho_base if n == 1 else f"{caminho_base}pagina/{n}/"
        saidas.append((cam, lista_pagina(fatia, cam, pagina_n=n, total_pag=total, **kw)))
    return saidas


def gravar(caminho_url, conteudo):
    p = os.path.join(G.PUB, caminho_url.strip("/"), "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(conteudo)


def feed(arts):
    agora = format_datetime(datetime.now(BRT))
    itens = "".join(f'''  <item>
    <title>{esc(a["titulo"])}</title>
    <link>{E["site"]}{a["url"]}</link>
    <guid isPermaLink="true">{E["site"]}{a["url"]}</guid>
    <pubDate>{format_datetime(a["dt"])}</pubDate>
    <category>{esc(CATB[a["categoria"]]["nome"])}</category>
    <dc:creator>{esc(a["autor"])}</dc:creator>
    <description>{esc(a["descricao"])}</description>
    <enclosure url="{E["site"]}{a["url"]}capa.jpg" type="image/jpeg" length="0"/>
  </item>
''' for a in arts[:30])
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/">
<channel>
  <title>Blog HALUGA · Locação de Equipamentos</title>
  <link>{E["site"]}/blog/</link>
  <atom:link href="{E["site"]}/blog/feed.xml" rel="self" type="application/rss+xml"/>
  <description>Dicas de obra, reforma, jardinagem e locação de equipamentos da HALUGA, em Campinas e região.</description>
  <language>pt-BR</language>
  <lastBuildDate>{agora}</lastBuildDate>
{itens}</channel>
</rss>
'''


def main():
    arts, erros = ler_artigos()
    for e in erros: print("AVISO:", e)
    # limpa páginas geradas antes (mantém blog.css)
    if os.path.isdir(SAIDA):
        for n in os.listdir(SAIDA):
            p = os.path.join(SAIDA, n)
            if os.path.isdir(p) and n not in {a["slug"] for a in arts}: shutil.rmtree(p)
    os.makedirs(SAIDA, exist_ok=True)
    for a in arts: COM_ARTIGOS.update(a["cats"])
    for a in arts: gerar_capas(a)
    for a in arts: gravar(a["url"], pagina_artigo(a, arts))
    for cam, h in paginas_de(arts, "/blog/", titulo_h1="Blog <span>HALUGA</span>",
                             intro="Dicas de obra, reforma e jardinagem, e tudo sobre locação de equipamentos, para você escolher certo e gastar menos.",
                             atual_cat="", title="Blog HALUGA | Dicas de Obra, Reforma e Locação de Equipamentos",
                             meta="Dicas práticas de obra, reforma, jardinagem e locação de equipamentos: qual máquina usar, como alugar e como trabalhar com segurança.",
                             crumbs='<a href="/">Início</a> / Blog'):
        gravar(cam, h)
    for c in CATEGORIAS_BLOG:
        lista = [a for a in arts if c["slug"] in a["cats"]]
        base = f'/blog/categoria/{c["slug"]}/'
        for cam, h in paginas_de(lista, base, titulo_h1=f'{c["nome"]}', intro=c["descricao"], atual_cat=c["slug"],
                                 title=f'{c["nome"]} | Blog HALUGA', meta=f'Artigos do blog HALUGA sobre {c["nome"].lower()}: {c["descricao"]}'[:155],
                                 crumbs=f'<a href="/">Início</a> / <a href="/blog/">Blog</a> / {c["nome"]}'):
            gravar(cam, h)
    open(os.path.join(SAIDA, "feed.xml"), "w", encoding="utf-8").write(feed(arts))
    hoje = datetime.now(BRT).date().isoformat()
    urls = [("/blog/", arts[0]["dt_mod"].date().isoformat() if arts else hoje)]
    for c in CATEGORIAS_BLOG:
        lst = [a for a in arts if c["slug"] in a["cats"]]
        if lst: urls.append((f'/blog/categoria/{c["slug"]}/', max(a["dt_mod"] for a in lst).date().isoformat()))
    urls += [(a["url"], a["dt_mod"].date().isoformat()) for a in arts]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{E['site']}{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n"
    open(os.path.join(SAIDA, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    rob = os.path.join(G.PUB, "robots.txt")
    r = open(rob).read()
    if "blog/sitemap.xml" not in r:
        open(rob, "w").write(r.rstrip("\n") + f"\nSitemap: {E['site']}/blog/sitemap.xml\n")
    print(f"Blog: {len(arts)} artigo(s) publicados; {len(erros)} aviso(s).")
    return 1 if any("faltam" in e or "inválido" in e or "desconhecida" in e for e in erros) else 0


if __name__ == "__main__":
    sys.exit(main())
