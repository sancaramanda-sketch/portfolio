# Conteúdo do portfólio. Textos vindos do HTML antigo da Amanda.
# "images": arquivos em site/img/<slug>/ (preenchidos por prepare_images.py)

SITE = {
    "name": "Amanda Sancar",
    "role": "Diretora de Arte",
    "tagline": "arquiteta de berço, publicitária de coração",
    "intro": "Curto usar o rigor técnico para viabilizar ideias fora da curva — se entendo uma planta de hidráulica, aprovar uma campanha é fichinha, né? Sou apaixonada por futebol, cervejinha gelada, conversas leves e viciada em transformar grandes insights em realidade.",
    "location": "São Paulo – Rio de Janeiro, BR",
    "cta": "Vamos construir algo foda juntos?",
    "email": "sancar.amanda@gmail.com",
    "instagram": "https://www.instagram.com/amanda_sancar/",
    "linkedin": "https://www.linkedin.com/in/amanda-sancar-22489a27b/",
    "url": "https://amandasancar.com",
    "about_title": "Sobre mim",
    "rotator": ["campanhas", "identidades visuais", "key visuals", "conceitos", "ideias fora da curva"],
    "facts": ["arquiteta de formação", "ex-tatuadora", "tricolor de coração", "carioca em SP", "fã de um choppeco", "altinha no fim de semana"],
}

ABOUT = [
    "Uma carioca com a alma dividida entre o sal do mar e a garoa. Como uma boa apaixonada pela vida, não abro mão de um choppeco gelado na mesa de bar e de viver intensamente o futebol — sofrendo, vibrando e ostentando com orgulho o meu amor pelo Fluminense.",
    "Minha relação com a arte sempre foi o fio condutor de tudo. O amor obsessivo por desenhar me levou a me formar em Arquitetura e Urbanismo, mas os traços também me guiaram para caminhos mais subversivos e divertidos — já fui tatuadora, deixando minha arte literalmente marcada na pele das pessoas.",
    "Hoje, meu maior projeto de urbanismo é tentar me adaptar à loucura de São Paulo. Troquei a orla do Rio pelas avenidas incrivelmente caóticas dos paulistas e sigo na missão de entender como sobrevive sem dar um mergulho no fim do dia, ou sem encontrar com a rapaziada pra uma altinha.",
    "Pode até faltar praia por aqui, mas sigo provando que dá para misturar a marra carioca com o ritmo frenético de SP, sempre com um bom choppeco na mão e a camisa do Fluzão no peito!",
]

EXPERIENCE = [
    ("2024 — atual", "Dentsu Creative", "Assistente de Arte",
     "Direção de arte, apoio na preparação de apresentações de grandes ideias aos clientes, visualização de conceitos e interpretação em design, garantindo que tom e posicionamento de marca se traduzam em execuções criativas que geram impacto real para o negócio do cliente."),
    ("2022 — 2024", "Ilumno", "Assistente Web e Produtora de Conteúdo",
     "Ajustes de site e front-end, criação de conteúdos comparativos com concorrentes, atendimento a clientes internos e stakeholders. Direção de arte para redes sociais e anúncios, montagem de materiais digitais, edição de imagem/vídeo e edição de HTML."),
    ("2018 — 2022", "CRIVO Arquitetura e Construção", "Arquiteta e Urbanista",
     "Projetos residenciais unifamiliares e multifamiliares."),
    ("2016 — 2018", "UVA", "Assistente Administrativo e Consultora de Vendas",
     "Planejamento de ficha financeira, atendimento ao aluno e acordos financeiros, ligações outbound e inbound."),
]

CASES = [
    {
        "slug": "petgrows-the-blur-of-joy", "client": "PetGrows", "year": "2026",
        "title": "The Blur of Joy", "accent": "#FFB020", "cover": "capas/petgrows-the-blur-of-joy.webp",
        "tags": ["Conceito", "OOH", "DOOH"],
        "body": [
            "A publicidade de pets está viciada no \"cachorro de catálogo\": estático, sorridente e perfeitamente posado. Mas qualquer dono sabe que a alegria real não tem pose — ela é frenética e cinética. Quando um cão está verdadeiramente feliz, ele é um borrão de energia. O problema? A maioria dos brinquedos é feita para a foto, mas não sobrevive ao \"pique\" da vida real.",
            "Em vez de lutar contra o movimento, decidimos celebrá-lo. Criamos o conceito \"The Blur of Joy\": o cão é retratado como um rastro de energia indomável através do motion blur, enquanto o brinquedo Petgrows é o único elemento em foco absoluto. Se o produto está nítido no centro do caos, é porque ele foi feito para resistir a ele.",
            "A campanha foi desenhada para mimetizar a velocidade do insight. No metrô de SP, painéis digitais sincronizados criavam uma ilusão de ótica de movimento para os passageiros nas esteiras. Em parques como o Ibirapuera, painéis estáticos de alta resolução convidavam o público a notar o detalhe e a resistência do brinquedo em contraste com a energia ao redor.",
        ],
        "highlights": [],
    },
    {
        "slug": "heineken-o-futuro-e-retornavel", "client": "Heineken", "year": "2025", "cover": "capas/heineken-o-futuro-e-retornavel.webp",
        "title": "O Futuro é Retornável", "accent": "#3DDC84",
        "tags": ["Always-on", "Social", "Sustentabilidade"],
        "body": [
            "Neste projeto de always-on, o desafio foi comunicar a expansão do compromisso sustentável da Heineken no Brasil, com foco especial na chegada da Long Neck Retornável. A estratégia visual utiliza um grid técnico que remete à precisão e ao compromisso industrial da marca, enquanto o copywriting direto reforça o benefício prático e o impacto ambiental real do ciclo de reuso.",
            "O resultado é uma comunicação funcional, visualmente impactante e alinhada ao pilar Brew a Better World da marca, mostrando que a inovação também está na forma como consumimos o que já amamos.",
        ],
        "highlights": [
            "Conscientização de ciclo: divulgação da vida útil das garrafas (25 a 30 utilizações antes da reciclagem)",
            "Dados de impacto traduzidos visualmente: 18x menos resíduo e 6x menos emissão de carbono",
            "Integração da nova embalagem ao portfólio já conhecido — Amstel, Kaiser, Schin — incentivando o hábito com o mote \"Separe o abridor\"",
        ],
    },
    {
        "slug": "sazon-o-amor-esta-na-mesa", "client": "Sazón", "year": "2025 / 2026", "cover": "capas/sazon-o-amor-esta-na-mesa.webp",
        "title": "O Amor Está na Mesa", "accent": "#FF6A3D",
        "tags": ["BBB", "Social", "LED"],
        "body": [
            "No Big Brother Brasil 2025–2026, tivemos a oportunidade de desenvolver uma ação estratégica para Sazón®. O projeto foi cuidadosamente estruturado para alinhar os valores da marca com os momentos de maior engajamento do programa — a ideia central foi integrar os produtos Sazón de maneira natural e criativa no cotidiano dos participantes, criando uma conexão genuína entre a marca e o público.",
            "O robô-mascote da marca guia o tom bem-humorado da campanha, do coração feito de temperos ao convite direto para experimentar a receita da semana em casa.",
        ],
        "highlights": [
            "A cada semana, uma nova receita inspirada no universo Sazón era apresentada no Mais Você, por Ana Maria Braga",
            "Cada receita destacava os ingredientes que tornam o prato especial e a diversidade das histórias dentro da casa",
            "CTA recorrente levando o público da tela para a receita completa no link da bio",
        ],
    },
    {
        "slug": "sky-visual-id", "client": "Sky", "year": "2025",
        "title": "Visual ID", "accent": "#FF5FA2", "cover": "01.webp",
        "tags": ["Identidade", "KV", "Guide"],
        "body": [
            "Lançamos em junho de 2025 um novo guide que simboliza uma evolução estratégica e criativa na comunicação da marca. Com o conceito \"SKY. Mais diversão a cada conexão\", a identidade visual ganha nova vida para traduzir, com ainda mais força, o que move a empresa: conectar pessoas àquilo que elas mais amam assistir, viver e compartilhar.",
            "O novo Visual ID foi pensado para unificar e padronizar a comunicação dos três principais produtos da marca — DTH, SKY+ e SKY Fibra — reforçando a consistência e o impacto visual em todos os pontos de contato. Essa padronização vem acompanhada de elementos gráficos que refletem os principais atributos da SKY: movimento, modernidade, integração e conectividade.",
            "Mais do que um novo design, é um sistema visual que fala a linguagem da experiência, do entretenimento e da inovação. Formas fluidas, cores vibrantes e composições dinâmicas criam uma identidade que pulsa, se adapta e convida o consumidor a fazer parte do universo SKY.",
        ],
        "highlights": [],
    },
    {
        "slug": "amex-viva-o-extraordinario", "client": "American Express", "year": "2025",
        "title": "Viva o Extraordinário", "accent": "#6C8BFF", "cover": "01.webp",
        "tags": ["Promo", "Social", "Fórmula 1"],
        "body": [
            "Uma campanha para quem valoriza experiências. A American Express uniu forças com a emoção da Fórmula 1 — da qual é Cartão Oficial — para lançar uma campanha promocional que promete acelerar o coração dos seus clientes. Com o objetivo de valorizar ainda mais quem escolhe o cartão Amex no dia a dia, a ação oferece a chance de viver experiências incríveis no universo da maior categoria do automobilismo mundial.",
            "Mais do que uma promoção, essa campanha reforça o compromisso da American Express em proporcionar benefícios únicos, experiências memoráveis e vantagens reais para seus clientes. Afinal, com Amex, cada compra pode levar ainda mais longe — quem sabe até direto para a linha de chegada dos seus sonhos.",
        ],
        "highlights": [
            "Mecânica: cadastre o cartão Amex em amex.com.br/promof1 — cada R$50 em compras vira 1 número da sorte",
            "Prêmio: 3 pacotes especiais, cada um com 1 par de ingressos para o Paddock Club",
            "Inclui 3 diárias no Hotel Fasano em São Paulo no fim de semana da corrida e meet & greet com embaixador da F1",
        ],
    },
    {
        "slug": "subway-somos-grandes-somos-brasil", "layout": ["full", "full", "half", "half", "half", "half"], "animated": [
            {"bg": "kelvin/5954.webp", "alt": "3 manobras com Kelvin Hoefler", "layers": [
                {"src": "kelvin/5954_Layer3.webp", "box": [710, -50, 1209, 324], "anim": "a-curve"},
                {"src": "kelvin/5954_Layer9.webp", "box": [-520, 1694, 1439, 1863], "anim": "a-slide"}]},
            {"bg": "kelvin/5955.webp", "alt": "Ollie: bater, chutar e pular", "layers": [
                {"src": "kelvin/5955_Layer8.webp", "box": [-246, 76, 763, 411], "anim": "a-slide a-d1"},
                {"src": "kelvin/5955_Layer10.webp", "box": [-353, 1694, 1606, 1863], "anim": "a-slide a-d2"}]},
            {"bg": "kelvin/5961.webp", "alt": "Flip: bater, chutar e pular", "layers": [
                {"src": "kelvin/5961_Layer6.webp", "box": [-275, 1336, 822, 1863], "anim": "a-u"}]},
        ], "client": "Subway", "year": "2024",
        "title": "Somos Grandes. Somos Brasil.", "accent": "#B6F03C",
        "tags": ["Olimpíadas", "Social", "YouTube"],
        "body": [
            "Como patrocinador oficial do Time Brasil, a Subway precisava entrar no clima olímpico com a mesma energia dos atletas. O conceito \"Somos grandes. Somos Brasil.\" brinca com o tamanho que é a cara da marca e transforma isso em orgulho nacional.",
            "Na contagem regressiva dos 100 dias, fotos em preto e branco de atletas em movimento ganham o verde e amarelo em setas e tipografia pesada, que dão ritmo à sequência e conduzem o olhar como uma pista de corrida.",
        ],
        "highlights": [
            "Carrossel \"100 dias\": pra gente se emocionar, quebrar recordes, fazer história e mostrar que somos grandes",
            "Identidade aplicada às capas e perfis do YouTube com os atletas do Time Brasil",
        ],
        "draft": True,
    },
    {
        "slug": "heineken-inside-the-star", "client": "Heineken", "year": "2024 / 2025", "cover": "capas/heineken-inside-the-star.webp",
        "title": "Inside the Star", "accent": "#2EC4B6",
        "tags": ["Social", "OOH", "LED"],
        "body": [
            "O Inside the Star é a experiência da Heineken dentro da cervejaria de Ponta Grossa: um passeio imersivo, interativo, sensorial e gastronômico pelo universo do Grupo Heineken. O desafio era transformar curiosidade em visita agendada.",
            "A campanha parte de uma pergunta simples, \"Ouviu falar e não sabe o que é?\", e revela a experiência por etapas: os ambientes instagramáveis, a degustação dos ingredientes, o chope direto do tanque e a loja exclusiva no fim do passeio. Os tanques icônicos da cervejaria viram a assinatura visual de toda a comunicação.",
        ],
        "highlights": [
            "Carrossel \"O que é\" apresentando o tour passo a passo, até o convite \"Bora agendar sua visita?\"",
            "Chamada de virada de ano \"Em 2025 você tem apenas uma missão\", para marcar quem vai junto",
            "Desdobramentos em outdoor lonado, painéis de LED e peças de mídia em mobilidade",
        ],
        "draft": True,
    },
    {
        "slug": "heineken-gostoso-demais", "client": "Heineken", "year": "2024", "cover": "capas/heineken-gostoso-demais.webp",
        "title": "Gostoso Demais", "accent": "#FF8A3D",
        "tags": ["Festivais", "Ilustração", "Conscientização"],
        "body": [
            "Festival é lugar de curtição, não de assédio. Para os eventos da Heineken, criamos uma campanha de conscientização que fala com o público na língua do rolê: leve, direta e sem sermão.",
            "A linha \"Gostoso demais\" vira o jogo ao ligar a expressão a atitudes de cuidado: denunciar o assediador, praticar sororidade, ser rede de apoio. Já a série de ilustrações traz personagens com pegada retrô e frases de impacto como \"Não estraga o rolê delas\" e \"Festival não é bagunça e assédio é crime\".",
        ],
        "highlights": [
            "Todas as peças levam ao canal de denúncia Speak Up e à tenda de acolhimento do evento",
        ],
        "draft": True,
    },
    {
        "slug": "subway-vira-footlong", "client": "Subway", "year": "2025",
        "title": "Vira Footlong", "accent": "#FFD23F", "cover": "capas/subway-vira-footlong.webp",
        "tags": ["Promo", "PDV", "Totem"],
        "body": [
            "Uma promoção que cabe numa frase: no dia 15, o Sub de 15 cm vira Footlong de 30 cm. E todo dia 30 tem de novo. A comunicação precisava ser entendida em segundos, de longe, na frente do balcão.",
            "Tipografia condensada e pesada, setas que mostram a transformação e o sanduíche como herói, em versões verde e preta, para totens e telas horizontais dos restaurantes.",
        ],
        "highlights": [],
        "draft": True,
    },
]

# ordem de exibição dos trabalhos (definida pela Amanda em 14/12)
ORDEM = ["petgrows-the-blur-of-joy", "subway-somos-grandes-somos-brasil", "heineken-o-futuro-e-retornavel",
         "sazon-o-amor-esta-na-mesa", "sky-visual-id", "amex-viva-o-extraordinario",
         "heineken-inside-the-star", "heineken-gostoso-demais", "subway-vira-footlong"]
CASES = sorted(CASES, key=lambda c: ORDEM.index(c["slug"]))
