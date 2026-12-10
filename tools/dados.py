# Dados das páginas de categoria e de equipamento da HALUGA.
# Regra: nada de especificação, preço ou foto inventados. Sem dados confirmados, a página
# do equipamento mostra a foto ilustrativa (com aviso) e "valores e especificações no WhatsApp".
# Tabela de especificações, preços e Offer no Google só entram com dados confirmados pelo Thomás.

EMPRESA = {
    "nome": "HALUGA Locação de Equipamentos",
    "razao": "Haluga Máquinas e Equipamentos Ltda",
    "cnpj": "55.710.260/0001-42",
    "whatsapp": "5519996453992",
    "whatsapp_txt": "(19) 99645-3992",
    "email": "contato@haluga.com.br",
    "instagram": "halugaequipamentos",
    "rua": "Rua Piracicaba, 50",
    "bairro": "Jardim Novo Campos Elíseos",
    "cidade": "Campinas",
    "uf": "SP",
    "cep": "13050-700",
    "horario": "Seg. a sex., 08:00–18:00 · Sáb., 09:00–12:00",
    "horario_ld": ["Mo-Fr 08:00-18:00", "Sa 09:00-12:00"],
    "cidades_entrega": ["Campinas", "Hortolândia", "Sumaré", "Valinhos", "Vinhedo"],
    "site": "https://haluga.com.br",
}

# Unidades (modelo de rede/franquia). Cada unidade nova entra aqui e ganha página própria.
UNIDADES = [
    {"slug": "campinas", "url": "/campinas/", "cidade": "Campinas", "bairro": "Jardim Novo Campos Elíseos",
     "nome": "Campinas – Jardim Novo Campos Elíseos"},
]

# Titles e metas das categorias: padrão do pacote do agente do Google.
# Se o pacote trouxer textos diferentes, troque aqui e rode tools/gerar.py.
CATEGORIAS = [
    {
        "slug": "andaimes", "cta": "Precisa de andaime ou escora para a sua obra?", "nome": "Andaimes", "icone": "andaimes",
        "title": "Aluguel de Andaimes em Campinas e Região | HALUGA",
        "meta": "Aluguel de andaimes tubulares e escoras metálicas em Campinas. Diária, semana, quinzena ou mês, com entrega e retirada na obra. Orçamento no WhatsApp.",
        "h1": "Aluguel de andaimes em Campinas",
        "intro": "Andaimes tubulares para fachada, reboco e pintura, e escoras metálicas para laje e forma. Você diz a altura e o tamanho da frente de serviço, e a gente monta o orçamento com as peças certas.",
    },
    {
        "slug": "betoneiras", "cta": "Precisa de betoneira para a sua obra?", "nome": "Betoneiras", "icone": "betoneiras",
        "title": "Aluguel de Betoneiras em Campinas e Região | HALUGA",
        "meta": "Aluguel de betoneira em Campinas para concreto e argamassa. Diária, semana, quinzena ou mês, com entrega e retirada na obra. Peça pelo WhatsApp.",
        "h1": "Aluguel de betoneiras em Campinas",
        "intro": "Betoneira para virar concreto e argamassa no próprio canteiro, sem depender de mistura na mão. Conte o tamanho da obra e o tipo de serviço, e a gente indica o modelo.",
    },
    {
        "slug": "ferramentas", "cta": "Precisa de uma ferramenta para a sua obra?", "nome": "Ferramentas", "icone": "ferramentas",
        "title": "Aluguel de Ferramentas em Campinas e Região | HALUGA",
        "meta": "Aluguel de martelete, serra mármore, compactador de solo e placa vibratória em Campinas. Entrega e retirada na obra. Orçamento no WhatsApp.",
        "h1": "Aluguel de ferramentas em Campinas",
        "intro": "Ferramentas elétricas e máquinas de compactação para demolição, furação, corte e preparo de base. Use pelo tempo que a obra precisa e devolva quando terminar.",
    },
    {
        "slug": "jardinagem", "cta": "Vai limpar terreno ou cuidar do jardim?", "nome": "Jardinagem", "icone": "jardinagem",
        "title": "Aluguel de Equipamentos de Jardinagem em Campinas | HALUGA",
        "meta": "Aluguel de roçadeira e cortador de grama em Campinas, para limpeza de terreno e manutenção de jardim. Diária ou semana. Orçamento no WhatsApp.",
        "h1": "Aluguel de equipamentos de jardinagem em Campinas",
        "intro": "Roçadeira e cortador de grama para limpar terreno, lote e quintal ou manter o jardim em dia. Alugue por um dia ou pela semana, sem gastar com máquina parada.",
    },
]

# Os 18 equipamentos da home (decisão do Thomás, 09/12/2026: usar a lista do site e ir atualizando).
# "img" = foto ILUSTRATIVA atual (gerada no Magnific), em public/img/. Troque por "foto" real quando houver.
ITENS = [
    {"slug": "andaime-tubular", "cat": "andaimes", "nome": "Andaime tubular", "img": "andaime-tubular.webp",
     "para_que": "Monta plataformas de trabalho para reboco, pintura, instalação de fachada e outros serviços em altura. Os painéis encaixam um sobre o outro, e a altura acompanha a obra."},
    {"slug": "piso-metalico-para-andaime", "cat": "andaimes", "nome": "Piso metálico para andaime", "img": "piso-metalico-para-andaime.webp",
     "para_que": "Forma o piso de trabalho do andaime. Encaixa nas travessas e dá apoio firme para quem trabalha e para o material."},
    {"slug": "rodizio-para-andaime", "cat": "andaimes", "nome": "Rodízio para andaime", "img": "rodizio-para-andaime.webp",
     "para_que": "Rodas com trava que transformam o andaime em torre móvel. Facilitam mudar o andaime de lugar em piso nivelado, como em pintura interna e forro."},
    {"slug": "escora-metalica", "cat": "andaimes", "nome": "Escora metálica", "img": "escora-metalica.webp",
     "para_que": "Sustenta lajes, vigas e formas durante a concretagem e a cura. A altura é regulada na rosca, para ajustar a escora ao pé-direito da obra."},
    {"slug": "betoneira-400-litros", "cat": "betoneiras", "nome": "Betoneira 400 litros", "img": "betoneira-400-litros.webp",
     "para_que": "Mistura concreto e argamassa no canteiro, com volume para laje, contrapiso e fundação. Indicada para obras que gastam massa o dia inteiro."},
    {"slug": "betoneira-150-litros", "cat": "betoneiras", "nome": "Betoneira 150 litros", "img": "betoneira-150-litros.webp",
     "para_que": "Betoneira compacta para reformas e obras pequenas. Ocupa pouco espaço e mistura concreto e argamassa em volumes menores."},
    {"slug": "martelete-rompedor", "cat": "ferramentas", "nome": "Martelete rompedor 10 kg", "img": "martelo-rompedor-10-kg.webp",
     "para_que": "Quebra piso, revestimento, alvenaria e pequenas peças de concreto. Usado em reformas, aberturas de passagem e demolições localizadas."},
    {"slug": "martelo-demolidor-30-kg", "cat": "ferramentas", "nome": "Martelo demolidor 30 kg", "img": "martelo-demolidor-30-kg.webp",
     "para_que": "Faz demolição pesada de concreto, asfalto e alvenaria grossa. Usado na quebra de piso de garagem, calçada e estruturas de concreto."},
    {"slug": "furadeira-de-impacto", "cat": "ferramentas", "nome": "Furadeira de impacto", "img": "furadeira-de-impacto.webp",
     "para_que": "Fura concreto, alvenaria, madeira e metal. Serve para instalar suportes, prateleiras, buchas e pequenas fixações."},
    {"slug": "serra-marmore", "cat": "ferramentas", "nome": "Serra mármore", "img": "serra-marmore.webp",
     "para_que": "Corta porcelanato, cerâmica, pedra e concreto com disco diamantado. Usada no assentamento de piso e revestimento e em recortes de alvenaria."},
    {"slug": "compactador-de-solo", "cat": "ferramentas", "nome": "Compactador de solo (sapo)", "img": "compactador-de-solo-sapo.webp",
     "para_que": "Compacta aterro, vala e base de piso com impactos verticais. O formato estreito trabalha bem em valas e cantos apertados."},
    {"slug": "placa-vibratoria", "cat": "ferramentas", "nome": "Placa vibratória", "img": "placa-vibratoria.webp",
     "para_que": "Compacta areia, brita e bases granulares em áreas abertas. Usada no preparo de calçada e pátio e no assentamento de piso intertravado."},
    {"slug": "lavadora-alta-pressao", "cat": "ferramentas", "nome": "Lavadora de alta pressão", "img": "lavadora-de-alta-pressao.webp",
     "para_que": "Limpa piso, fachada, calçada e equipamento com jato de água sob pressão. Muito usada na limpeza final de obra e reforma."},
    {"slug": "escada-extensivel", "cat": "ferramentas", "nome": "Escada extensível", "img": "escada-extensivel.webp",
     "para_que": "Alcança telhado, calha, forro e fachada em serviços de manutenção. Estende para ganhar altura e recolhe para o transporte."},
    {"slug": "rocadeira", "cat": "jardinagem", "nome": "Roçadeira", "img": "rocadeira.webp",
     "para_que": "Corta mato, capim e grama alta em terreno, lote e beira de muro. Alcança os lugares em que o cortador de grama não entra."},
    {"slug": "cortador-de-grama", "cat": "jardinagem", "nome": "Cortador de grama", "img": "cortador-de-grama.webp",
     "para_que": "Corta gramado de casa, condomínio e área comercial com altura por igual. Indicado para áreas planas e manutenção periódica."},
    {"slug": "motosserra", "cat": "jardinagem", "nome": "Motosserra", "img": "motosserra.webp",
     "para_que": "Corta galhos, troncos e madeira grossa em poda e limpeza de terreno. Para quem já tem prática e usa os equipamentos de proteção."},
    {"slug": "soprador-de-folhas", "cat": "jardinagem", "nome": "Soprador de folhas", "img": "soprador-de-folhas.webp",
     "para_que": "Junta folhas, grama cortada e sujeira solta em quintal, calçada, pátio e estacionamento. Acelera a limpeza depois da roçada ou do corte de grama."},
]

# Campos que só o Thomás pode preencher. None = falta confirmar.
for _i in ITENS:
    _i.setdefault("substituto", False)
    _i.setdefault("publicar", True)     # página no ar mesmo sem specs/preços (mostra "consulte no WhatsApp")
    _i.setdefault("tem_na_loja", None)   # True / False
    _i.setdefault("foto", None)          # caminho em public/img/equipamentos/<slug>.webp (foto REAL)
    _i.setdefault("specs", None)         # lista de (rótulo, valor): marca/modelo, potência, capacidade, peso...
    _i.setdefault("precos", None)        # {"diaria": "R$ ...", "semana": ..., "quinzena": ..., "mes": ...}


def pronto(item):
    """Uma página de equipamento só vai ao ar com todos os dados confirmados."""
    return bool(item["tem_na_loja"] and item["foto"] and item["specs"] and item["precos"]
                and all(item["precos"].get(k) for k in ("diaria", "semana", "quinzena", "mes")))
