# Cardápio real da HOMEMADE, copiado do Instadelivery em 26/11/2026
# (/mnt/project-files/cardapio/cardapio-instadelivery.md). Não inventar preços nem sabores.
# Fotos reais (Drive da HOMEMADE, ensaio de Natal 2026): nome do produto -> arquivo em assets/img/produtos/.
# Produto sem foto aqui continua com o espaço reservado [FOTO: ...].

CATEGORIAS = [
    {
        "id": "cookies",
        "nome": "Cookies",
        "intro": "Cookies de 120 g, recheados.",
        "itens": [
            ("Nutella", "20,00", "Massa tradicional com gotas de chocolate nobre, recheado de Nutella."),
            ("Pistache", "22,00", "Massa tradicional com grãos de pistache e chocolate branco nobre, recheado de creme de pistache."),
            ("Kinder Bueno", "22,00", "Massa tradicional com mix de chocolates nobres, branco e ao leite, recheado com creme de Kinder."),
            ("Brownie com ovomaltine", "22,00", "Massa de chocolate com gotas de chocolate e pedaços de brownie, recheado de mais brownie e creme de ovomaltine."),
            ("Banoffee", "20,00", "Massa tradicional com canela e chocolate branco nobre, recheio de doce de leite com banana."),
            ("Cocada", "20,00", "Massa tradicional com coco e gotas de chocolate branco nobre, recheado de cocada."),
            ("Farinha láctea", "22,00", "Massa tradicional com muita farinha láctea e gotas de chocolate branco, recheado de brigadeiro branco."),
            ("Fubá com goiabada", "20,00", "Cookie de fubá com chocolate branco e goiabada, recheado de brigadeiro de parmesão."),
            ("Birthday cookie", "20,00", "O recheio é surpresa."),
        ],
    },
    {
        "id": "brownies",
        "nome": "Brownies",
        "intro": "Densos, com casquinha.",
        "itens": [
            ("Brownie de brigadeiro", "10,00", "Denso, com casquinha, gotas de chocolate e recheado de brigadeiro."),
            ("Brownie de ninho com Nutella", "12,00", "Brownie recheado com Ninho e Nutella."),
            ("Brownie de brigadeiro e caramelo salgado", "12,00", ""),
            ("Brownie Snickers", "15,00", "Camada generosa de caramelo salgado, amendoim caramelizado e cobertura de chocolate crocante."),
        ],
    },
    {
        "id": "croissants",
        "nome": "Croissants e crookie",
        "intro": "Amanteigados e crocantes.",
        "itens": [
            ("Croissant queijudo", "22,00", "Amanteigado e crocante, recheado com muito queijo."),
            ("Crookie", "38,00", "Croissant tradicional coberto com cookie, finalizado com Nutella e leite em pó."),
            ("Combo croissant + brownie", "35,00", "Croissant de queijo + brownie de brigadeiro."),
        ],
    },
    {
        "id": "palha",
        "nome": "Palha italiana",
        "intro": "",
        "itens": [
            ("Palha italiana", "16,00", "Brigadeiro branco cremoso com Ninho, pedacinhos de bolacha e recheio de Nutella, envolvido em leite em pó."),
        ],
    },
    {
        "id": "combos",
        "nome": "Combos",
        "intro": "Escolha os sabores dos cookies. Pistache, Kinder Bueno, Brownie com ovomaltine e Farinha láctea têm acréscimo de R$ 1,00 cada.",
        "itens": [
            ("Dupla de cookies", "35,00", "Dois cookies à sua escolha."),
            ("Combo família", "75,00", "Cinco cookies à sua escolha, para dividir com a galera."),
        ],
    },
    {
        "id": "presente",
        "nome": "Para presentear",
        "intro": "",
        "itens": [
            ("Sacola Home", "3,00", "Sacola para presente."),
        ],
    },
]

# Natal 2026: nomes, descrições e preços do cardápio "Menu Natalino 2026" (PDF enviado pela TUCA em 30/11/2026).
NATAL = {
    "id": "natal",
    "nome": "Natal 2026",
    "intro": "Edição de temporada.",
    "itens": [
        ("Panetone cookie de ninho com Nutella", "120,00", "Recheado com muito brigadeiro branco cremoso, pedaços de cookie e uma generosa camada de Nutella. Uma combinação irresistível para os amantes de chocolate e leite Ninho. Em média 850 g."),
        ("Panetone nuvem", "120,00", "Uma combinação especial de brigadeiro cremoso, pedaços de brownie e nossa irresistível nhá de Ninho. Acompanha um potinho extra de nhá para você finalizar seu panetone. Em média 850 g."),
        ("Panetone brownie com caramelo", "100,00", "Massa de brownie macia e intensa, recheada com caramelo salgado e brigadeiro cremoso. Uma combinação irresistível de chocolate, doce e um toque de sal na medida certa. Em média 850 g."),
        ("Panetone com gotas de chocolate", "55,00", "Massa artesanal, macia e aromática, preparada com aromas naturais e generosas gotas de chocolate. Um clássico natalino feito com carinho e sabor na medida certa!"),
        ("Mini panetones", "45,00 a 50,00", "Aproximadamente 200 g cada. Cookie de Ninho com Nutella, R$ 50,00. Brownie com caramelo, R$ 45,00. Nuvem, R$ 45,00."),
        ("Doces natalinos", "40,00", "Caixinha com 6 docinhos variados, sendo 3 carimbados e 3 decorados com detalhes em pasta de leite Ninho."),
        ("Docinhos natalinos", "22,00", "Caixinha com 4 docinhos variados, sendo 2 carimbados e 2 decorados com detalhes em pasta de leite Ninho."),
        ("Pão de mel", "20,00", "Massa caseira fofinha com toque de especiarias, recheada com doce de leite e coberta com uma fina e delicada casquinha de chocolate."),
        ("Biscoitos natalinos", "22,00", "8 biscoitinhos caseiros, delicados e que derretem na boca, recheados com doce de leite. Podemos carimbar com a logo da sua marca!"),
        ("Bombom cookie", "22,00", "8 unidades de uma combinação deliciosa: uma camada de cookie e outra de chocolate."),
        ("Bites de brownie", "25,00", "Pedacinhos de brownie macios, cobertos com uma deliciosa camada de chocolate."),
        ("Guirlanda de brownie", "140,00", "Base de brownie macio, recheada com brigadeiro cremoso e decorada com morangos frescos, cerejas e um delicado laço natalino."),
        ("Guirlanda choux cream", "160,00", "10 choux cream recheadas com nosso creme aerado de pistache, finalizadas com ganache de chocolate nobre, pedaços de pistache e um lindo laço decorativo. Uma combinação delicada e sofisticada!"),
        ("Torta Charlotte", "165,00", "Delicadas camadas de pão de ló, creme pâtissière e geleia artesanal de morango, envolvidas por biscoitos champanhe e finalizadas com frutas vermelhas. Uma sobremesa clássica, leve e delicada! Serve de 8 a 10 pessoas."),
        ("Travessa de brownie", "150,00", "Uma sobremesa generosa, com aproximadamente 2 kg, ideal para compartilhar. Serve de 10 a 12 pessoas e combina camadas de nhá de Ninho, brigadeiro cremoso e brownie, intercaladas para uma mistura irresistível de texturas e sabores!"),
        ("Banana pudding", "140,00", "Camadas de creme inglês, nhá de Ninho, banana caramelizada com flor de sal e biscoito maltado. Uma combinação delicada e cremosa, com o equilíbrio perfeito entre doce e salgado. Serve de 10 a 12 pessoas!"),
        ("Pavlova desconstruída", "150,00", "Uma combinação delicada de creme inglês, geleia de morango, nhá de Ninho e discos crocantes de suspiro. Uma sobremesa leve, cremosa e cheia de texturas. Aproximadamente 2 kg, serve de 10 a 12 pessoas!"),
        ("Panelinha de cookie", "120,00", "Nosso famoso cookie de Red Velvet, recheado com brigadeiro branco cremoso e geleia artesanal de morango. Uma combinação irresistível, perfeita para compartilhar! Aproximadamente 1 kg, serve de 6 a 8 pessoas."),
    ],
}

# Linha de produtos informada pela TUCA que não está no Instadelivery: sob encomenda, sem preço.
ENCOMENDA = [
    ("Bentô cake", "Personalizado do seu jeito. Você escolhe o sabor, as cores, a decoração e a frase escrita no topo. O bolinho certo para comemorar a dois ou surpreender alguém."),
    ("Bolos de festa", "Para aniversários, casamentos, chás, batizados e todas as datas que merecem uma mesa bonita. Do bolo simples ao de vários andares, decorado de acordo com o tema da sua festa."),
    ("Docinhos", "Docinhos para a mesa da festa ou para presentear. Você escolhe os sabores, a quantidade e a decoração, e a gente monta a caixa do seu jeito."),
    ("Cestas", "Temos diversas opções de cestas, cada uma preparada com muito carinho para diferentes momentos e ocasiões. Escolha a que mais combina com você e surpreenda alguém especial!"),
]

# Destaques da vitrine (nomes precisam existir nas categorias acima).
DESTAQUES = ["Palha italiana", "Nutella", "Crookie", "Brownie Snickers", "Pistache", "Croissant queijudo"]
# Vitrine de Natal em grupos (nomes precisam existir em NATAL).
GRUPOS_NATAL = [
    ("Panetones", ["Panetone cookie de ninho com Nutella", "Panetone nuvem", "Panetone brownie com caramelo",
                   "Panetone com gotas de chocolate", "Mini panetones"]),
    ("Docinhos e mimos", ["Doces natalinos", "Docinhos natalinos", "Pão de mel", "Biscoitos natalinos",
                          "Bombom cookie", "Bites de brownie"]),
    ("Sobremesas para a ceia", ["Guirlanda de brownie", "Guirlanda choux cream", "Torta Charlotte",
                                "Travessa de brownie", "Banana pudding", "Pavlova desconstruída", "Panelinha de cookie"]),
]

FOTOS = {
    "Panetone cookie de ninho com Nutella": ("panetone-ninho-nutella", "Panetone cortado com recheio de brigadeiro branco, cookie e Nutella, com caixa da Homemade"),
    "Panetone brownie com caramelo": ("panetone-brownie-caramelo", "Panetone de brownie cortado com recheio de caramelo e brigadeiro"),
    "Panetone com gotas de chocolate": ("panetone-gotas-chocolate", "Panetone inteiro na forma, com caixa Feliz Natal"),
    "Mini panetones": ("mini-panetone", "Latas de mini panetone da Homemade e um mini panetone"),
    "Biscoitos natalinos": ("biscoitinhos", "Biscoitinhos recheados de doce de leite no saquinho de presente"),
    "Pão de mel": ("pao-de-mel", "Pão de mel com casquinha de chocolate, embrulhado em tecido xadrez"),
    "Panetone nuvem": ("panetone-nuvem", "Panetone cortado com brigadeiro e brownie, recebendo nhá de Ninho por cima"),
    "Doces natalinos": ("natal-doces-caixa-6", "Caixa verde com seis docinhos de Natal decorados e cartão"),
    "Docinhos natalinos": ("natal-docinhos-caixa-4", "Caixinha com quatro docinhos de Natal decorados"),
    "Bombom cookie": ("bombom-cookie", "Saquinho de bombons de cookie com chocolate ao lado da embalagem da Homemade"),
    "Bites de brownie": ("bites-de-brownie", "Pedacinhos de brownie cobertos de chocolate no saquinho de presente"),
    "Guirlanda de brownie": ("guirlanda-de-brownie", "Guirlanda de brownie com morangos, cerejas e laço vermelho"),
    "Guirlanda choux cream": ("guirlanda-choux-cream", "Guirlanda de choux cream com pistache, ganache e laço vermelho"),
    "Torta Charlotte": ("torta-charlotte", "Torta Charlotte cortada, com camadas de pão de ló, creme e frutas vermelhas"),
    "Travessa de brownie": ("travessa-de-brownie", "Travessa de brownie em camadas com farofa de brownie por cima"),
    "Banana pudding": ("banana-pudding", "Banana pudding em camadas com biscoito maltado por cima"),
    "Pavlova desconstruída": ("pavlova-desconstruida", "Pavlova com suspiros, morangos e camadas de creme e geleia"),
    "Panelinha de cookie": ("panelinha-de-cookie", "Panelinha de cookie red velvet sendo servida com colher"),
    "Bolos de festa": ("bolo-de-festa-colorido", "Bolo de festa alto decorado com babados coloridos em rosa, lilás, amarelo e azul, com laços de fita rosa"),
    "Bentô cake": ("bento-cake-azul", "Bentô cake decorado em azul e branco na embalagem, com cartão"),
    "Cestas": ("cesta-cafe-da-manha", "Cesta vermelha com pães, bolo, suco, salgados e laço de presente"),
    "Docinhos": ("docinhos-caixa", "Caixa de docinhos variados decorados, com girassóis ao redor"),
}

# Galeria "Mesa de Natal" (fotos sem produto no cardápio do Instadelivery: só por encomenda).
GALERIA_NATAL = [
    ("natal-mesa-tortas", "Três tortas no pote decoradas para o Natal"),
    ("natal-guirlanda-brownie", "Guirlanda de chocolate com morangos e laço vermelho"),
    ("natal-brigadeiros", "Caixa verde com seis brigadeiros decorados de Natal"),
    ("natal-torta-morango", "Torta no pote com morangos e suspiros"),
]
PREPARO_FOTO = ("preparo-profiteroles", "Mão servindo uma guirlanda de profiteroles com laço vermelho")
