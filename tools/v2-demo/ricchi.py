# Menu dimostrativi "corposi" (dicembre 2026): più sezioni e più prodotti, per i modelli illustrati.
# Usato da tools/v2-demo/genera.py: build(venue, save).
# Formato compatto: testi nelle 4 lingue separati da "|" (it|en|fr|es).

def _split(s, n=4):
    p = [x.strip() for x in s.split('|')]
    return p + [p[0]] * (n - len(p))

def I(id, names, descs, price, al='', **kw):
    n, d = _split(names), _split(descs) if descs else ['', '', '', '']
    o = {'id': id, 'name': n[0], 'description': d[0], 'price': price, 'allergens': al.split()}
    o.update(kw)
    o['i18n'] = {l: {'name': n[i + 1], 'description': d[i + 1]} for i, l in enumerate(('en', 'fr', 'es'))}
    return o

def S(id, titles, subs, items, **kw):
    t, s = _split(titles), _split(subs) if subs else ['', '', '', '']
    o = {'id': id, 'title': t[0], 'subtitle': s[0], 'items': items}
    o.update(kw)
    o['i18n'] = {l: {'title': t[i + 1], 'subtitle': s[i + 1]} for i, l in enumerate(('en', 'fr', 'es'))}
    return o

def V(venue, slug, name, city, kicker, tagline, hours, address, sections, note=None, tasting=None):
    k, t, h = _split(kicker), _split(tagline), _split(hours)
    n = _split(note) if note else None
    return venue(slug, name, city, k[0], t[0], h[0], address, k[1:], t[1:], h[1:], sections,
                 note=n[0] if n else None, ntr=n[1:] if n else None, tasting=tasting)


def build(venue, save):
    # ------------------------------------------------------------------ piadineria (mdc-012, mdc-107, mdc-108)
    save('piadina', V(venue, 'piadineria', 'Al Testo', 'Rimini',
      'Piadineria romagnola|Romagna piadina bar|Piadineria de Romagne|Piadinería de Romaña',
      'Piadina tirata a mano e cotta sul testo, come la faceva l’azdora.|Piadina rolled by hand and cooked on the testo, the way grandma made it.|Piadina abaissée à la main et cuite sur le testo, comme le faisait la grand-mère.|Piadina estirada a mano y cocida en el testo, como la hacía la abuela.',
      'Tutti i giorni 11–23|Every day 11 am–11 pm|Tous les jours 11h–23h|Todos los días 11–23 h', 'Viale Vespucci 12', [
      S('classiche', 'Piadine classiche|Classic piadine|Piadine classiques|Piadinas clásicas', 'L’impasto della casa con strutto o olio, a scelta|Our dough made with lard or olive oil, your choice|Notre pâte au saindoux ou à l’huile, au choix|Nuestra masa con manteca u aceite, a elegir', [
        I('p1', 'Crudo, squacquerone e rucola|Prosciutto, squacquerone and rocket|Jambon cru, squacquerone et roquette|Jamón, squacquerone y rúcula', 'Prosciutto di Parma 24 mesi|24-month Parma ham|Jambon de Parme 24 mois|Jamón de Parma 24 meses', 7.5, 'glutine latte', flags=['consigliato']),
        I('p2', 'Salsiccia e cipolla|Sausage and onion|Saucisse et oignon|Salchicha y cebolla', 'Salsiccia mora romagnola alla piastra, cipolla stufata|Grilled Mora Romagnola sausage, stewed onion|Saucisse Mora Romagnola grillée, oignon fondant|Salchicha mora romañola a la plancha, cebolla pochada', 8, 'glutine'),
        I('p3', 'Porchetta e patate|Porchetta and potatoes|Porchetta et pommes de terre|Porchetta y patatas', 'Porchetta al finocchietto, patate al forno|Fennel porchetta, roast potatoes|Porchetta au fenouil, pommes de terre rôties|Porchetta al hinojo, patatas al horno', 8.5, 'glutine'),
        I('p4', 'Mortadella e stracciatella|Mortadella and stracciatella|Mortadelle et stracciatella|Mortadela y stracciatella', 'Con granella di pistacchio|With chopped pistachios|Avec pistaches concassées|Con pistacho picado', 8.5, 'glutine latte frutta', flags=['novita']),
        I('p5', 'Cotto e fontina|Ham and fontina|Jambon et fontina|Jamón cocido y fontina', 'Il classico dei bambini|The kids’ favourite|Le classique des enfants|El clásico de los niños', 6.5, 'glutine latte'),
        I('p6', 'Tonno, pomodoro e cipolla|Tuna, tomato and onion|Thon, tomate et oignon|Atún, tomate y cebolla', 'Tonno sott’olio, cipolla di Tropea|Tuna in oil, Tropea onion|Thon à l’huile, oignon de Tropea|Atún en aceite, cebolla de Tropea', 7.5, 'glutine pesce'),
      ]),
      S('crescioni', 'Crescioni|Crescioni|Crescioni|Crescioni', 'La piadina chiusa a mezzaluna e cotta sul testo|Piadina folded into a half-moon and cooked on the testo|La piadina fermée en demi-lune et cuite sur le testo|La piadina cerrada en media luna y cocida en el testo', [
        I('c1', 'Crescione erbe|Herb crescione|Crescione aux herbes|Crescione de hierbas', 'Bietole, spinaci, cipollotto e pecorino|Chard, spinach, spring onion and pecorino|Blettes, épinards, cébette et pecorino|Acelgas, espinacas, cebolleta y pecorino', 7, 'glutine latte', diet='veg'),
        I('c2', 'Pomodoro e mozzarella|Tomato and mozzarella|Tomate et mozzarella|Tomate y mozzarella', 'Con origano e olio a crudo|With oregano and raw olive oil|À l’origan et huile crue|Con orégano y aceite en crudo', 7, 'glutine latte', diet='veg'),
        I('c3', 'Patate e salsiccia|Potato and sausage|Pommes de terre et saucisse|Patata y salchicha', 'Patate schiacciate e salsiccia sbriciolata|Crushed potatoes and crumbled sausage|Pommes de terre écrasées et saucisse émiettée|Patata machacada y salchicha desmenuzada', 8, 'glutine'),
        I('c4', 'Zucca e taleggio|Pumpkin and taleggio|Courge et taleggio|Calabaza y taleggio', 'Zucca al forno, taleggio, salvia|Roast pumpkin, taleggio, sage|Courge rôtie, taleggio, sauge|Calabaza al horno, taleggio, salvia', 8, 'glutine latte', diet='veg', flags=['stagione']),
      ]),
      S('rotoli', 'Rotoli e wrap|Rolls and wraps|Rouleaux et wraps|Rollos y wraps', 'Arrotolati e tagliati a metà, da passeggio|Rolled and cut in half, to eat on the go|Roulés et coupés en deux, à emporter|Enrollados y cortados por la mitad, para llevar', [
        I('r1', 'Rotolo di pollo|Chicken roll|Rouleau au poulet|Rollo de pollo', 'Pollo alla piastra, insalata, salsa yogurt|Grilled chicken, lettuce, yogurt sauce|Poulet grillé, salade, sauce yaourt|Pollo a la plancha, lechuga, salsa de yogur', 8, 'glutine latte'),
        I('r2', 'Wrap vegano|Vegan wrap|Wrap végan|Wrap vegano', 'Hummus, verdure grigliate, rucola|Hummus, grilled vegetables, rocket|Houmous, légumes grillés, roquette|Hummus, verduras a la parrilla, rúcula', 7.5, 'glutine sesamo', diet='vegan'),
        I('r3', 'Rotolo romagnolo|Romagna roll|Rouleau de Romagne|Rollo romañolo', 'Salame, squacquerone, fichi caramellati|Salami, squacquerone, caramelised figs|Salami, squacquerone, figues caramélisées|Salami, squacquerone, higos caramelizados', 8.5, 'glutine latte'),
      ]),
      S('fritti', 'Fritti e contorni|Fried and sides|Fritures et accompagnements|Fritos y guarniciones', '', [
        I('f1', 'Patatine fritte|Fries|Frites|Patatas fritas', 'Con sale alle erbe|With herb salt|Au sel aux herbes|Con sal de hierbas', 3.5, '', diet='vegan'),
        I('f2', 'Olive all’ascolana|Olive all’ascolana|Olives à l’ascolana|Aceitunas a la ascolana', 'Sei pezzi|Six pieces|Six pièces|Seis piezas', 5, 'glutine uova latte'),
        I('f3', 'Insalata di stagione|Seasonal salad|Salade de saison|Ensalada de temporada', 'Misticanza, finocchi, arance|Mixed leaves, fennel, oranges|Mesclun, fenouil, oranges|Mezclum, hinojo, naranjas', 5.5, '', diet='vegan'),
        I('f4', 'Cassoni fritti|Fried cassoni|Cassoni frits|Cassoni fritos', 'Mini crescioni fritti, tre gusti|Mini fried crescioni, three fillings|Mini crescioni frits, trois garnitures|Mini crescioni fritos, tres rellenos', 6, 'glutine latte'),
      ]),
      S('dolci', 'Dolci|Desserts|Desserts|Postres', '', [
        I('d1', 'Piadina alla Nutella|Nutella piadina|Piadina au Nutella|Piadina de Nutella', 'Con granella di nocciole|With chopped hazelnuts|Aux noisettes concassées|Con avellana picada', 5, 'glutine latte frutta'),
        I('d2', 'Zuppa inglese|Zuppa inglese|Zuppa inglese|Zuppa inglese', 'Crema, cioccolato, alchermes|Custard, chocolate, alchermes|Crème, chocolat, alkermès|Crema, chocolate, alquermes', 5, 'glutine uova latte'),
        I('d3', 'Gelato artigianale|Artisan gelato|Glace artisanale|Helado artesanal', 'Due gusti a scelta|Two flavours of your choice|Deux parfums au choix|Dos sabores a elegir', 4, 'latte'),
      ]),
      S('bere', 'Da bere|Drinks|Boissons|Bebidas', '', [
        I('b1', 'Sangiovese di Romagna|Sangiovese di Romagna|Sangiovese de Romagne|Sangiovese de Romaña', 'Calice|Glass|Verre|Copa', 5, 'solfiti'),
        I('b2', 'Albana secca|Dry Albana|Albana sec|Albana seco', 'Calice|Glass|Verre|Copa', 5, 'solfiti'),
        I('b3', 'Birra alla spina|Draught beer|Bière pression|Cerveza de barril', 'Bionda, 0,4 l|Lager, 0.4 l|Blonde, 0,4 l|Rubia, 0,4 l', 5, 'glutine'),
        I('b4', 'Bibite|Soft drinks|Boissons fraîches|Refrescos', 'In lattina|Can|Canette|Lata', 3, ''),
        I('b5', 'Acqua|Water|Eau|Agua', 'Naturale o frizzante, 0,5 l|Still or sparkling, 0.5 l|Plate ou gazeuse, 0,5 l|Sin o con gas, 0,5 l', 1.5, ''),
      ]),
    ], note='Piadina anche **senza strutto** o **integrale**, chiedi pure.|Piadina also **without lard** or **wholemeal**, just ask.|Piadina aussi **sans saindoux** ou **complète**, demandez.|Piadina también **sin manteca** o **integral**, pregunta.'))

    # ------------------------------------------------------------------ kebab (mdc-013, mdc-109, mdc-110)
    save('kebab', V(venue, 'kebab', 'Bosforo Kebab', 'Bologna',
      'Kebab e street food|Kebab and street food|Kebab et street food|Kebab y street food',
      'Carne marinata 24 ore, pane cotto nel forno a pietra.|Meat marinated for 24 hours, bread baked in a stone oven.|Viande marinée 24 heures, pain cuit au four à pierre.|Carne marinada 24 horas, pan cocido en horno de piedra.',
      'Tutti i giorni 11–2|Every day 11 am–2 am|Tous les jours 11h–2h|Todos los días 11–2 h', 'Via Indipendenza 70', [
      S('kebab', 'Kebab|Kebab|Kebab|Kebab', 'Nel pane pita o nella piadina dürüm|In pita or dürüm wrap|En pain pita ou en dürüm|En pan de pita o en dürüm', [
        I('k1', 'Kebab classico|Classic kebab|Kebab classique|Kebab clásico', 'Vitello e tacchino, insalata, pomodoro, salsa yogurt|Veal and turkey, lettuce, tomato, yogurt sauce|Veau et dinde, salade, tomate, sauce yaourt|Ternera y pavo, lechuga, tomate, salsa de yogur', 6.5, 'glutine latte sesamo', flags=['consigliato']),
        I('k2', 'Kebab piccante|Spicy kebab|Kebab épicé|Kebab picante', 'Con peperoncino e salsa harissa|With chilli and harissa|Avec piment et harissa|Con guindilla y harissa', 7, 'glutine latte sesamo', spicy=True),
        I('k3', 'Dürüm pollo|Chicken dürüm|Dürüm poulet|Dürüm de pollo', 'Pollo marinato al limone, cipolla rossa, sumac|Lemon-marinated chicken, red onion, sumac|Poulet mariné au citron, oignon rouge, sumac|Pollo marinado al limón, cebolla roja, zumaque', 7, 'glutine latte'),
        I('k4', 'Kebab al piatto|Kebab plate|Assiette kebab|Kebab al plato', 'Carne, riso, insalata, patatine e salse|Meat, rice, salad, fries and sauces|Viande, riz, salade, frites et sauces|Carne, arroz, ensalada, patatas y salsas', 11, 'latte sesamo'),
        I('k5', 'Box kebab|Kebab box|Box kebab|Caja de kebab', 'Carne, patatine e salse in vaschetta|Meat, fries and sauces in a box|Viande, frites et sauces en barquette|Carne, patatas y salsas en caja', 8, 'latte'),
        I('k6', 'Iskender|Iskender|Iskender|Iskender', 'Kebab su pane pide, salsa di pomodoro, burro e yogurt|Kebab on pide bread, tomato sauce, butter and yogurt|Kebab sur pain pide, sauce tomate, beurre et yaourt|Kebab sobre pan pide, salsa de tomate, mantequilla y yogur', 13, 'glutine latte', flags=['novita']),
      ]),
      S('griglia', 'Dalla griglia|From the grill|Du gril|De la parrilla', 'Spiedini sulla brace di carbone|Skewers over charcoal|Brochettes sur braise de charbon|Brochetas a la brasa de carbón', [
        I('g1', 'Adana kebab|Adana kebab|Adana kebab|Adana kebab', 'Spiedino di agnello speziato, bulgur|Spiced lamb skewer, bulgur|Brochette d’agneau épicée, boulgour|Brocheta de cordero especiada, bulgur', 12, 'glutine', spicy=True),
        I('g2', 'Shish tavuk|Shish tavuk|Shish tavuk|Shish tavuk', 'Spiedino di pollo allo yogurt, riso pilaf|Yogurt chicken skewer, pilaf rice|Brochette de poulet au yaourt, riz pilaf|Brocheta de pollo al yogur, arroz pilaf', 11, 'latte'),
        I('g3', 'Köfte|Köfte|Köfte|Köfte', 'Polpette di manzo alla griglia, peperoni|Grilled beef meatballs, peppers|Boulettes de bœuf grillées, poivrons|Albóndigas de ternera a la parrilla, pimientos', 11, 'glutine uova'),
        I('g4', 'Grigliata mista|Mixed grill|Grillade mixte|Parrillada mixta', 'Adana, shish, köfte, per due|Adana, shish, köfte, for two|Adana, shish, köfte, pour deux|Adana, shish, köfte, para dos', 26, 'glutine latte uova'),
      ]),
      S('veg', 'Falafel e veg|Falafel and veg|Falafels et végé|Falafel y veg', '', [
        I('v1', 'Falafel|Falafel|Falafels|Falafel', 'Ceci, erbe, salsa tahina|Chickpeas, herbs, tahini sauce|Pois chiches, herbes, sauce tahini|Garbanzos, hierbas, salsa tahini', 6, 'glutine sesamo', diet='vegan'),
        I('v2', 'Dürüm halloumi|Halloumi dürüm|Dürüm halloumi|Dürüm de halloumi', 'Halloumi alla piastra, verdure, menta|Grilled halloumi, vegetables, mint|Halloumi grillé, légumes, menthe|Halloumi a la plancha, verduras, menta', 7.5, 'glutine latte', diet='veg'),
        I('v3', 'Piatto mezze|Mezze plate|Assiette mezzé|Plato de mezze', 'Hummus, baba ganoush, tabulè, falafel, pane|Hummus, baba ganoush, tabbouleh, falafel, bread|Houmous, baba ganoush, taboulé, falafels, pain|Hummus, baba ganoush, tabulé, falafel, pan', 12, 'glutine sesamo', diet='vegan', flags=['consigliato']),
        I('v4', 'Lahmacun|Lahmacun|Lahmacun|Lahmacun', 'Pizza turca sottile, carne macinata, prezzemolo, limone|Thin Turkish pizza, minced meat, parsley, lemon|Pizza turque fine, viande hachée, persil, citron|Pizza turca fina, carne picada, perejil, limón', 6, 'glutine'),
      ]),
      S('contorni', 'Contorni e salse|Sides and sauces|Accompagnements et sauces|Guarniciones y salsas', '', [
        I('s1', 'Patatine fritte|Fries|Frites|Patatas fritas', '', 3.5, '', diet='vegan'),
        I('s2', 'Patatine kebab|Kebab fries|Frites kebab|Patatas kebab', 'Con carne, salsa yogurt e piccante|With meat, yogurt and hot sauce|Avec viande, sauce yaourt et piquante|Con carne, salsa de yogur y picante', 6.5, 'latte', spicy=True),
        I('s3', 'Riso pilaf|Pilaf rice|Riz pilaf|Arroz pilaf', 'Al burro con orzo tostato|Buttered with toasted orzo|Au beurre et orzo grillé|Con mantequilla y orzo tostado', 3.5, 'glutine latte'),
        I('s4', 'Insalata çoban|Çoban salad|Salade çoban|Ensalada çoban', 'Pomodoro, cetriolo, cipolla, prezzemolo|Tomato, cucumber, onion, parsley|Tomate, concombre, oignon, persil|Tomate, pepino, cebolla, perejil', 4.5, '', diet='vegan'),
        I('s5', 'Salse|Sauces|Sauces|Salsas', 'Yogurt, aglio, piccante, tahina|Yogurt, garlic, hot, tahini|Yaourt, ail, piquante, tahini|Yogur, ajo, picante, tahini', 0.5, 'latte sesamo'),
      ]),
      S('dolci', 'Dolci|Desserts|Desserts|Postres', '', [
        I('d1', 'Baklava|Baklava|Baklava|Baklava', 'Pasta fillo, pistacchi, sciroppo|Filo pastry, pistachios, syrup|Pâte filo, pistaches, sirop|Pasta filo, pistachos, almíbar', 4, 'glutine frutta latte'),
        I('d2', 'Künefe|Künefe|Künefe|Künefe', 'Kadaifi croccante e formaggio filante, caldo|Crisp kadaifi and melting cheese, warm|Kadaïf croustillant et fromage fondant, chaud|Kadaifi crujiente y queso fundido, caliente', 6, 'glutine latte frutta'),
        I('d3', 'Lokum|Lokum|Loukoum|Lokum', 'Quattro pezzi, rosa e pistacchio|Four pieces, rose and pistachio|Quatre pièces, rose et pistache|Cuatro piezas, rosa y pistacho', 3, 'frutta'),
      ]),
      S('bere', 'Da bere|Drinks|Boissons|Bebidas', '', [
        I('b1', 'Ayran|Ayran|Ayran|Ayran', 'Yogurt salato da bere|Salted yogurt drink|Yaourt salé à boire|Yogur salado para beber', 2.5, 'latte'),
        I('b2', 'Tè turco|Turkish tea|Thé turc|Té turco', 'Nel bicchierino a tulipano|In a tulip glass|Dans le petit verre tulipe|En vasito de tulipán', 2, ''),
        I('b3', 'Bibite|Soft drinks|Boissons fraîches|Refrescos', 'In lattina|Can|Canette|Lata', 2.5, ''),
        I('b4', 'Birra|Beer|Bière|Cerveza', 'Efes, 0,33 l|Efes, 0.33 l|Efes, 0,33 l|Efes, 0,33 l', 4, 'glutine'),
        I('b5', 'Acqua|Water|Eau|Agua', '0,5 l|0.5 l|0,5 l|0,5 l', 1.5, ''),
      ]),
    ], note='Carne **halal**. Pane pita anche **senza glutine** su richiesta.|**Halal** meat. Pita also **gluten-free** on request.|Viande **halal**. Pain pita aussi **sans gluten** sur demande.|Carne **halal**. Pan de pita también **sin gluten** bajo pedido.'))

    # ------------------------------------------------------------------ sushi (mdc-104, mdc-111)
    save('sushi', V(venue, 'sushi', 'Hanami', 'Torino',
      'Sushi e cucina giapponese|Sushi and Japanese cuisine|Sushi et cuisine japonaise|Sushi y cocina japonesa',
      'Pesce scelto ogni mattina, riso condito al momento.|Fish chosen every morning, rice seasoned to order.|Poisson choisi chaque matin, riz assaisonné à la minute.|Pescado elegido cada mañana, arroz aliñado al momento.',
      'Mar–Dom 12–14:30 · 19–23|Tue–Sun 12–2:30 pm · 7–11 pm|Mar–Dim 12h–14h30 · 19h–23h|Mar–Dom 12–14:30 · 19–23 h', 'Via Po 18', [
      S('antipasti', 'Antipasti|Starters|Entrées|Entrantes', '', [
        I('a1', 'Edamame|Edamame|Edamame|Edamame', 'Baccelli di soia al sale marino|Soy pods with sea salt|Fèves de soja au sel marin|Vainas de soja con sal marina', 4.5, 'soia', diet='vegan'),
        I('a2', 'Gyoza di maiale|Pork gyoza|Gyoza au porc|Gyoza de cerdo', 'Cinque ravioli alla piastra, salsa ponzu|Five pan-fried dumplings, ponzu sauce|Cinq raviolis grillés, sauce ponzu|Cinco empanadillas a la plancha, salsa ponzu', 7, 'glutine soia sesamo'),
        I('a3', 'Ebi tempura|Ebi tempura|Ebi tempura|Ebi tempura', 'Gamberi in pastella leggera, salsa tentsuyu|Prawns in light batter, tentsuyu sauce|Crevettes en pâte légère, sauce tentsuyu|Langostinos en rebozado ligero, salsa tentsuyu', 9, 'glutine crostacei soia uova'),
        I('a4', 'Zuppa di miso|Miso soup|Soupe miso|Sopa de miso', 'Tofu, alga wakame, cipollotto|Tofu, wakame seaweed, spring onion|Tofu, algue wakame, cébette|Tofu, alga wakame, cebolleta', 4, 'soia', diet='vegan'),
        I('a5', 'Wakame|Wakame salad|Salade wakame|Ensalada wakame', 'Alghe al sesamo|Sesame seaweed|Algues au sésame|Algas al sésamo', 5, 'sesamo soia', diet='vegan'),
      ]),
      S('nigiri', 'Nigiri e sashimi|Nigiri and sashimi|Nigiri et sashimi|Nigiri y sashimi', 'Nigiri a coppia, sashimi da cinque fette|Nigiri in pairs, sashimi five slices|Nigiri par deux, sashimi cinq tranches|Nigiri por pares, sashimi cinco lonchas', [
        I('n1', 'Nigiri sake|Salmon nigiri|Nigiri saumon|Nigiri de salmón', 'Salmone norvegese|Norwegian salmon|Saumon de Norvège|Salmón noruego', 5, 'pesce'),
        I('n2', 'Nigiri maguro|Tuna nigiri|Nigiri thon|Nigiri de atún', 'Tonno pinna gialla|Yellowfin tuna|Thon albacore|Atún de aleta amarilla', 6, 'pesce'),
        I('n3', 'Nigiri ebi|Prawn nigiri|Nigiri crevette|Nigiri de langostino', 'Gambero cotto|Cooked prawn|Crevette cuite|Langostino cocido', 5, 'crostacei'),
        I('n4', 'Nigiri unagi|Eel nigiri|Nigiri anguille|Nigiri de anguila', 'Anguilla laccata, salsa kabayaki|Glazed eel, kabayaki sauce|Anguille laquée, sauce kabayaki|Anguila lacada, salsa kabayaki', 7, 'pesce soia glutine', flags=['consigliato']),
        I('n5', 'Sashimi misto|Mixed sashimi|Sashimi mixte|Sashimi mixto', 'Quindici fette di pesce del giorno|Fifteen slices of the day’s fish|Quinze tranches du poisson du jour|Quince lonchas de pescado del día', 22, 'pesce'),
        I('n6', 'Sashimi di salmone|Salmon sashimi|Sashimi de saumon|Sashimi de salmón', '', 11, 'pesce'),
      ]),
      S('maki', 'Maki e uramaki|Maki and uramaki|Maki et uramaki|Maki y uramaki', 'Otto pezzi|Eight pieces|Huit pièces|Ocho piezas', [
        I('m1', 'California|California|California|California', 'Granchio, avocado, cetriolo, tobiko|Crab, avocado, cucumber, tobiko|Crabe, avocat, concombre, tobiko|Cangrejo, aguacate, pepino, tobiko', 10, 'crostacei pesce uova sesamo'),
        I('m2', 'Spicy tuna|Spicy tuna|Spicy tuna|Spicy tuna', 'Tonno, maionese piccante, cipollotto|Tuna, spicy mayo, spring onion|Thon, mayonnaise piquante, cébette|Atún, mayonesa picante, cebolleta', 11, 'pesce uova sesamo', spicy=True),
        I('m3', 'Dragon roll|Dragon roll|Dragon roll|Dragon roll', 'Ebi tempura dentro, anguilla e avocado sopra|Ebi tempura inside, eel and avocado on top|Ebi tempura à l’intérieur, anguille et avocat dessus|Ebi tempura dentro, anguila y aguacate encima', 14, 'glutine crostacei pesce soia uova', flags=['consigliato']),
        I('m4', 'Philadelphia|Philadelphia|Philadelphia|Philadelphia', 'Salmone, formaggio fresco, erba cipollina|Salmon, cream cheese, chives|Saumon, fromage frais, ciboulette|Salmón, queso crema, cebollino', 10, 'pesce latte'),
        I('m5', 'Hosomaki kappa|Kappa hosomaki|Hosomaki kappa|Hosomaki kappa', 'Cetriolo e sesamo|Cucumber and sesame|Concombre et sésame|Pepino y sésamo', 5, 'sesamo', diet='vegan'),
        I('m6', 'Green roll|Green roll|Green roll|Green roll', 'Asparagi, avocado, mango, salsa teriyaki|Asparagus, avocado, mango, teriyaki sauce|Asperges, avocat, mangue, sauce teriyaki|Espárragos, aguacate, mango, salsa teriyaki', 10, 'soia glutine sesamo', diet='vegan', flags=['novita']),
      ]),
      S('caldi', 'Piatti caldi|Hot dishes|Plats chauds|Platos calientes', '', [
        I('h1', 'Ramen tonkotsu|Tonkotsu ramen|Ramen tonkotsu|Ramen tonkotsu', 'Brodo di maiale, chashu, uovo marinato, nori|Pork broth, chashu, marinated egg, nori|Bouillon de porc, chashu, œuf mariné, nori|Caldo de cerdo, chashu, huevo marinado, nori', 15, 'glutine uova soia sesamo'),
        I('h2', 'Udon con verdure|Vegetable udon|Udon aux légumes|Udon con verduras', 'Saltati con salsa yakisoba|Stir-fried with yakisoba sauce|Sautés à la sauce yakisoba|Salteados con salsa yakisoba', 12, 'glutine soia', diet='vegan'),
        I('h3', 'Pollo teriyaki|Chicken teriyaki|Poulet teriyaki|Pollo teriyaki', 'Con riso gohan|With gohan rice|Avec riz gohan|Con arroz gohan', 13, 'glutine soia sesamo'),
        I('h4', 'Salmone alla piastra|Grilled salmon|Saumon grillé|Salmón a la plancha', 'Glassato al miso, verdure saltate|Miso-glazed, stir-fried vegetables|Laqué au miso, légumes sautés|Glaseado al miso, verduras salteadas', 17, 'pesce soia'),
      ]),
      S('dolci', 'Dolci|Desserts|Desserts|Postres', '', [
        I('d1', 'Mochi|Mochi|Mochi|Mochi', 'Tre pezzi: matcha, sesamo nero, mango|Three pieces: matcha, black sesame, mango|Trois pièces : matcha, sésame noir, mangue|Tres piezas: matcha, sésamo negro, mango', 6, 'latte sesamo'),
        I('d2', 'Dorayaki|Dorayaki|Dorayaki|Dorayaki', 'Pancake con crema di fagioli azuki|Pancake with azuki bean paste|Pancake à la pâte de haricots azuki|Tortita con crema de judías azuki', 5, 'glutine uova latte'),
        I('d3', 'Gelato al tè matcha|Matcha ice cream|Glace au thé matcha|Helado de té matcha', '', 4.5, 'latte'),
      ]),
      S('bere', 'Da bere|Drinks|Boissons|Bebidas', '', [
        I('b1', 'Sakè caldo|Hot sake|Saké chaud|Sake caliente', 'Tokkuri 18 cl|Tokkuri 18 cl|Tokkuri 18 cl|Tokkuri 18 cl', 8, ''),
        I('b2', 'Birra giapponese|Japanese beer|Bière japonaise|Cerveza japonesa', 'Asahi o Kirin, 0,33 l|Asahi or Kirin, 0.33 l|Asahi ou Kirin, 0,33 l|Asahi o Kirin, 0,33 l', 5, 'glutine'),
        I('b3', 'Tè verde sencha|Sencha green tea|Thé vert sencha|Té verde sencha', 'Teiera|Teapot|Théière|Tetera', 4, ''),
        I('b4', 'Calice di vino bianco|Glass of white wine|Verre de vin blanc|Copa de vino blanco', 'Gewürztraminer Alto Adige|Gewürztraminer Alto Adige|Gewurztraminer Haut-Adige|Gewürztraminer Alto Adigio', 6, 'solfiti'),
        I('b5', 'Acqua|Water|Eau|Agua', '0,75 l|0.75 l|0,75 l|0,75 l', 2.5, ''),
      ]),
    ], note='Il pesce crudo è abbattuto a norma di legge. Riso anche **senza glutine** (salsa tamari).|Raw fish is blast-frozen as required by law. Rice also **gluten-free** (tamari sauce).|Le poisson cru est surgelé selon la loi. Riz aussi **sans gluten** (sauce tamari).|El pescado crudo se ultracongela según la ley. Arroz también **sin gluten** (salsa tamari).'))

    # ------------------------------------------------------------------ burger (mdc-105, mdc-010, mdc-011)
    save('burger', V(venue, 'smash-club', 'Smash Club', 'Bologna',
      'Burger e street food|Burgers and street food|Burgers et street food|Hamburguesas y street food',
      'Carne schiacciata sulla piastra rovente, pane brioche fatto da noi.|Beef smashed on a red-hot griddle, brioche buns baked in-house.|Viande écrasée sur la plaque brûlante, pain brioché maison.|Carne aplastada en la plancha ardiente, pan brioche hecho por nosotros.',
      'Tutti i giorni 12–15 · 18:30–24|Every day 12–3 pm · 6:30 pm–midnight|Tous les jours 12h–15h · 18h30–24h|Todos los días 12–15 · 18:30–24 h', 'Via del Pratello 41', [
      S('burger', 'Burger|Burgers|Burgers|Hamburguesas', 'Doppia carne smash, pane brioche, patatine incluse|Double smash patty, brioche bun, fries included|Double steak smash, pain brioché, frites comprises|Doble carne smash, pan brioche, patatas incluidas', [
        I('b1', 'Classic Smash|Classic Smash|Classic Smash|Classic Smash', 'Doppio manzo, cheddar, cipolla, pickles, salsa della casa|Double beef, cheddar, onion, pickles, house sauce|Double bœuf, cheddar, oignon, pickles, sauce maison|Doble ternera, cheddar, cebolla, pepinillos, salsa de la casa', 11, 'glutine latte uova senape sesamo', flags=['consigliato']),
        I('b2', 'Bacon Bomb|Bacon Bomb|Bacon Bomb|Bacon Bomb', 'Doppio manzo, bacon croccante, cheddar, salsa BBQ|Double beef, crispy bacon, cheddar, BBQ sauce|Double bœuf, bacon croustillant, cheddar, sauce BBQ|Doble ternera, bacon crujiente, cheddar, salsa BBQ', 13, 'glutine latte sesamo senape'),
        I('b3', 'Hot Mess|Hot Mess|Hot Mess|Hot Mess', 'Jalapeño, pepper jack, maionese al chipotle|Jalapeño, pepper jack, chipotle mayo|Jalapeño, pepper jack, mayonnaise au chipotle|Jalapeño, pepper jack, mayonesa de chipotle', 12.5, 'glutine latte uova sesamo', spicy=True),
        I('b4', 'Truffle Smash|Truffle Smash|Truffle Smash|Truffle Smash', 'Fontina, funghi, crema al tartufo|Fontina, mushrooms, truffle cream|Fontina, champignons, crème de truffe|Fontina, setas, crema de trufa', 14, 'glutine latte sesamo', flags=['novita']),
        I('b5', 'Chicken Crunch|Chicken Crunch|Chicken Crunch|Chicken Crunch', 'Pollo fritto, cavolo, salsa ranch|Fried chicken, slaw, ranch sauce|Poulet frit, chou, sauce ranch|Pollo frito, col, salsa ranch', 12, 'glutine uova latte sesamo'),
        I('b6', 'Veggie Smash|Veggie Smash|Veggie Smash|Veggie Smash', 'Burger di ceci e barbabietola, cheddar vegano|Chickpea and beetroot patty, vegan cheddar|Steak de pois chiches et betterave, cheddar végan|Hamburguesa de garbanzos y remolacha, cheddar vegano', 11, 'glutine sesamo soia', diet='vegan'),
      ]),
      S('panini', 'Hot dog e panini|Hot dogs and sandwiches|Hot dogs et sandwichs|Perritos y bocadillos', '', [
        I('h1', 'Hot dog classico|Classic hot dog|Hot dog classique|Perrito clásico', 'Würstel di manzo, senape, cipolla croccante|Beef frank, mustard, crispy onion|Saucisse de bœuf, moutarde, oignon croustillant|Salchicha de ternera, mostaza, cebolla crujiente', 7, 'glutine senape'),
        I('h2', 'Chili dog|Chili dog|Chili dog|Chili dog', 'Con chili di carne e cheddar fuso|With beef chili and melted cheddar|Au chili de viande et cheddar fondu|Con chili de carne y cheddar fundido', 8.5, 'glutine latte', spicy=True),
        I('h3', 'Pulled pork|Pulled pork|Pulled pork|Pulled pork', 'Maiale sfilacciato 12 ore, salsa BBQ, cavolo|12-hour pulled pork, BBQ sauce, slaw|Porc effiloché 12 heures, sauce BBQ, chou|Cerdo desmechado 12 horas, salsa BBQ, col', 11, 'glutine uova senape'),
      ]),
      S('fritti', 'Fritti|Fried|Fritures|Fritos', '', [
        I('f1', 'Patatine smash|Smash fries|Frites smash|Patatas smash', 'Con buccia, sale affumicato|Skin-on, smoked salt|Avec la peau, sel fumé|Con piel, sal ahumada', 4, '', diet='vegan'),
        I('f2', 'Cheese fries|Cheese fries|Frites au fromage|Patatas con queso', 'Salsa cheddar e bacon|Cheddar sauce and bacon|Sauce cheddar et bacon|Salsa cheddar y bacon', 6.5, 'latte'),
        I('f3', 'Onion rings|Onion rings|Rondelles d’oignon|Aros de cebolla', 'Otto pezzi, salsa barbecue|Eight pieces, barbecue sauce|Huit pièces, sauce barbecue|Ocho piezas, salsa barbacoa', 5, 'glutine latte', diet='veg'),
        I('f4', 'Chicken nuggets|Chicken nuggets|Nuggets de poulet|Nuggets de pollo', 'Sei pezzi, salsa honey mustard|Six pieces, honey mustard sauce|Six pièces, sauce miel-moutarde|Seis piezas, salsa de miel y mostaza', 6, 'glutine uova senape'),
        I('f5', 'Alette piccanti|Hot wings|Ailes piquantes|Alitas picantes', 'Sei alette, salsa buffalo|Six wings, buffalo sauce|Six ailes, sauce buffalo|Seis alitas, salsa búfalo', 7.5, 'latte', spicy=True),
      ]),
      S('dolci', 'Dolci|Desserts|Desserts|Postres', '', [
        I('d1', 'Milkshake|Milkshake|Milk-shake|Batido', 'Vaniglia, cioccolato o fragola|Vanilla, chocolate or strawberry|Vanille, chocolat ou fraise|Vainilla, chocolate o fresa', 5.5, 'latte'),
        I('d2', 'Brownie caldo|Warm brownie|Brownie chaud|Brownie caliente', 'Con gelato alla vaniglia|With vanilla ice cream|Avec glace vanille|Con helado de vainilla', 5.5, 'glutine uova latte frutta'),
        I('d3', 'Cheesecake New York|New York cheesecake|Cheesecake new-yorkais|Tarta de queso New York', 'Con frutti rossi|With red berries|Aux fruits rouges|Con frutos rojos', 5.5, 'glutine uova latte'),
      ]),
      S('bere', 'Da bere|Drinks|Boissons|Bebidas', '', [
        I('r1', 'Birra alla spina|Draught beer|Bière pression|Cerveza de barril', 'Lager artigianale, 0,4 l|Craft lager, 0.4 l|Lager artisanale, 0,4 l|Lager artesanal, 0,4 l', 5, 'glutine'),
        I('r2', 'IPA alla spina|Draught IPA|IPA pression|IPA de barril', '0,4 l|0.4 l|0,4 l|0,4 l', 6, 'glutine'),
        I('r3', 'Limonata della casa|House lemonade|Citronnade maison|Limonada de la casa', 'Limone, zenzero, menta|Lemon, ginger, mint|Citron, gingembre, menthe|Limón, jengibre, menta', 4, ''),
        I('r4', 'Bibite|Soft drinks|Boissons fraîches|Refrescos', 'Cola, aranciata, tè freddo|Cola, orange soda, iced tea|Cola, orangeade, thé glacé|Cola, naranjada, té frío', 3, ''),
        I('r5', 'Acqua|Water|Eau|Agua', '0,5 l|0.5 l|0,5 l|0,5 l', 1.5, ''),
      ]),
    ], note='Pane **senza glutine** disponibile per tutti i burger (+1,50 €).|**Gluten-free** bun available for every burger (+€1.50).|Pain **sans gluten** disponible pour tous les burgers (+1,50 €).|Pan **sin gluten** disponible para todas las hamburguesas (+1,50 €).'))

    # ------------------------------------------------------------------ bar e pasticceria (mdc-106, mdc-112)
    save('pasticceria', V(venue, 'pasticceria', 'Caffè Vetrina', 'Firenze',
      'Bar e pasticceria|Café and pastry shop|Café et pâtisserie|Cafetería y pastelería',
      'Lievitati sfornati ogni mattina, caffè tostato in piccoli lotti.|Pastries baked every morning, coffee roasted in small batches.|Viennoiseries sorties du four chaque matin, café torréfié en petits lots.|Bollería horneada cada mañana, café tostado en pequeños lotes.',
      'Tutti i giorni 7–20|Every day 7 am–8 pm|Tous les jours 7h–20h|Todos los días 7–20 h', 'Via de’ Tornabuoni 5', [
      S('colazione', 'Colazione|Breakfast|Petit-déjeuner|Desayuno', 'Dalle 7 alle 11:30|From 7 to 11:30 am|De 7h à 11h30|De 7 a 11:30 h', [
        I('c1', 'Cornetto vuoto|Plain croissant|Croissant nature|Cruasán solo', 'Burro francese, 36 ore di lievitazione|French butter, 36-hour rise|Beurre français, 36 heures de pousse|Mantequilla francesa, 36 horas de fermentación', 1.5, 'glutine uova latte', diet='veg'),
        I('c2', 'Cornetto alla crema|Custard croissant|Croissant à la crème|Cruasán de crema', 'Crema pasticcera alla vaniglia|Vanilla pastry cream|Crème pâtissière à la vanille|Crema pastelera de vainilla', 1.8, 'glutine uova latte', diet='veg'),
        I('c3', 'Cornetto al pistacchio|Pistachio croissant|Croissant à la pistache|Cruasán de pistacho', 'Crema di pistacchio di Bronte|Bronte pistachio cream|Crème de pistache de Bronte|Crema de pistacho de Bronte', 2.2, 'glutine uova latte frutta', flags=['consigliato']),
        I('c4', 'Bombolone|Bombolone|Bombolone|Bombolone', 'Fritto al momento, zucchero e crema|Fried to order, sugar and custard|Frit à la minute, sucre et crème|Frito al momento, azúcar y crema', 2, 'glutine uova latte'),
        I('c5', 'Brioche vegana|Vegan brioche|Brioche végane|Brioche vegana', 'Alla marmellata di albicocche|With apricot jam|À la confiture d’abricot|Con mermelada de albaricoque', 1.8, 'glutine', diet='vegan'),
        I('c6', 'Toast prosciutto e formaggio|Ham and cheese toastie|Croque jambon fromage|Sándwich mixto', 'Pan carré, cotto, fontina|White bread, ham, fontina|Pain de mie, jambon, fontina|Pan de molde, jamón cocido, fontina', 4, 'glutine latte'),
      ]),
      S('caffetteria', 'Caffetteria|Coffee|Cafés|Cafetería', 'Miscela della casa, anche decaffeinato|House blend, decaf too|Mélange maison, aussi décaféiné|Mezcla de la casa, también descafeinado', [
        I('k1', 'Espresso|Espresso|Expresso|Espresso', '', 1.3, ''),
        I('k2', 'Cappuccino|Cappuccino|Cappuccino|Capuchino', 'Anche con latte d’avena|Oat milk too|Aussi au lait d’avoine|También con leche de avena', 1.8, 'latte'),
        I('k3', 'Marocchino|Marocchino|Marocchino|Marocchino', 'Espresso, cacao, schiuma di latte|Espresso, cocoa, milk foam|Expresso, cacao, mousse de lait|Espresso, cacao, espuma de leche', 2, 'latte'),
        I('k4', 'Caffè shakerato|Shaken iced coffee|Café frappé|Café agitado', 'Con ghiaccio e zucchero di canna|With ice and cane sugar|Avec glace et sucre de canne|Con hielo y azúcar de caña', 3.5, ''),
        I('k5', 'Cioccolata calda|Hot chocolate|Chocolat chaud|Chocolate caliente', 'Densa, con panna|Thick, with cream|Épais, avec chantilly|Espeso, con nata', 4, 'latte'),
        I('k6', 'Tè e tisane|Tea and infusions|Thés et infusions|Tés e infusiones', 'Selezione di foglie sfuse|Loose-leaf selection|Sélection de feuilles en vrac|Selección de hojas sueltas', 3.5, ''),
      ]),
      S('pasticceria', 'Pasticceria|Pastries|Pâtisserie|Pastelería', 'Monoporzioni e torte al taglio|Single portions and cakes by the slice|Entremets individuels et gâteaux à la part|Porciones individuales y tartas por porción', [
        I('p1', 'Torta della nonna|Grandma’s cake|Gâteau de la grand-mère|Tarta de la abuela', 'Frolla, crema al limone, pinoli|Shortcrust, lemon custard, pine nuts|Pâte sablée, crème au citron, pignons|Masa quebrada, crema de limón, piñones', 4, 'glutine uova latte frutta', flags=['consigliato']),
        I('p2', 'Tiramisù|Tiramisù|Tiramisù|Tiramisú', 'Al cucchiaio, mascarpone e savoiardi|By the spoon, mascarpone and ladyfingers|À la cuillère, mascarpone et boudoirs|A cucharadas, mascarpone y bizcochos', 5, 'glutine uova latte'),
        I('p3', 'Cheesecake ai frutti di bosco|Berry cheesecake|Cheesecake aux fruits des bois|Tarta de queso con frutos del bosque', '', 4.5, 'glutine uova latte'),
        I('p4', 'Sacher|Sachertorte|Sachertorte|Tarta Sacher', 'Cioccolato fondente e albicocca|Dark chocolate and apricot|Chocolat noir et abricot|Chocolate negro y albaricoque', 4.5, 'glutine uova latte'),
        I('p5', 'Bignè assortiti|Assorted cream puffs|Choux assortis|Lionesas surtidas', 'Crema, cioccolato, caffè, al pezzo|Custard, chocolate, coffee, each|Crème, chocolat, café, à la pièce|Crema, chocolate, café, por unidad', 1.5, 'glutine uova latte'),
        I('p6', 'Cannolo siciliano|Sicilian cannolo|Cannolo sicilien|Canoli siciliano', 'Ricotta di pecora, scorza d’arancia|Sheep’s ricotta, orange peel|Ricotta de brebis, zeste d’orange|Requesón de oveja, piel de naranja', 3.5, 'glutine latte', flags=['novita']),
        I('p7', 'Cupcake del giorno|Cupcake of the day|Cupcake du jour|Cupcake del día', 'Chiedi il gusto al banco|Ask at the counter|Demandez au comptoir|Pregunta en el mostrador', 3.5, 'glutine uova latte'),
      ]),
      S('biscotteria', 'Biscotteria|Biscuits|Biscuiterie|Galletas', 'Al peso o in sacchetto regalo|By weight or in a gift bag|Au poids ou en sachet cadeau|Al peso o en bolsa de regalo', [
        I('g1', 'Cantucci alle mandorle|Almond cantucci|Cantucci aux amandes|Cantucci de almendra', 'Sacchetto da 200 g|200 g bag|Sachet de 200 g|Bolsa de 200 g', 6, 'glutine uova frutta'),
        I('g2', 'Brutti ma buoni|Brutti ma buoni|Brutti ma buoni|Brutti ma buoni', 'Nocciole e albume, al pezzo|Hazelnut and egg white, each|Noisettes et blanc d’œuf, à la pièce|Avellana y clara de huevo, por unidad', 0.8, 'uova frutta'),
        I('g3', 'Macaron|Macaron|Macaron|Macaron', 'Sei gusti, al pezzo|Six flavours, each|Six parfums, à la pièce|Seis sabores, por unidad', 1.6, 'uova frutta latte'),
        I('g4', 'Ciambelline al vino|Wine rings|Couronnes au vin|Rosquillas al vino', 'Sacchetto da 150 g|150 g bag|Sachet de 150 g|Bolsa de 150 g', 4.5, 'glutine solfiti', diet='vegan'),
      ]),
      S('gelateria', 'Gelati e coppe|Gelato and sundaes|Glaces et coupes|Helados y copas', '', [
        I('i1', 'Cono due gusti|Two-scoop cone|Cornet deux boules|Cucurucho de dos bolas', 'Con panna a richiesta|Whipped cream on request|Chantilly sur demande|Nata a petición', 3, 'latte glutine'),
        I('i2', 'Coppetta tre gusti|Three-scoop cup|Coupe trois boules|Tarrina de tres bolas', '', 4, 'latte'),
        I('i3', 'Affogato al caffè|Affogato|Affogato au café|Affogato', 'Fiordilatte ed espresso caldo|Fior di latte and hot espresso|Fior di latte et expresso chaud|Fior di latte y espresso caliente', 4.5, 'latte'),
      ]),
      S('aperitivo', 'Aperitivo|Aperitivo|Apéritif|Aperitivo', 'Dalle 17, con stuzzichini|From 5 pm, with nibbles|Dès 17h, avec amuse-bouches|Desde las 17 h, con picoteo', [
        I('a1', 'Spritz|Spritz|Spritz|Spritz', 'Aperol o Campari|Aperol or Campari|Aperol ou Campari|Aperol o Campari', 7, 'solfiti'),
        I('a2', 'Calice di prosecco|Glass of prosecco|Verre de prosecco|Copa de prosecco', '', 6, 'solfiti'),
        I('a3', 'Analcolico alla frutta|Fruit mocktail|Cocktail sans alcool aux fruits|Cóctel sin alcohol de fruta', 'Pesca, lime, soda|Peach, lime, soda|Pêche, citron vert, soda|Melocotón, lima, soda', 5, ''),
        I('a4', 'Spremuta d’arancia|Fresh orange juice|Jus d’orange pressé|Zumo de naranja natural', '', 4, ''),
      ]),
    ]))

    # ------------------------------------------------------------------ birreria artigianale (mdc-007, mdc-113)
    beer = lambda id, n, d, p, style, abv, **kw: I(id, n, d, p, 'glutine', labels=[style, abv], **kw)
    save('pub', V(venue, 'birreria', 'Hop House', 'Bergamo',
      'Birre artigianali alla spina|Craft beer on tap|Bières artisanales à la pression|Cervezas artesanales de barril',
      'Dodici spine che ruotano ogni settimana, cucina fino a tardi.|Twelve taps rotating every week, kitchen open late.|Douze tireuses qui changent chaque semaine, cuisine jusque tard.|Doce grifos que cambian cada semana, cocina hasta tarde.',
      'Mar–Dom 18–2|Tue–Sun 6 pm–2 am|Mar–Dim 18h–2h|Mar–Dom 18–2 h', 'Via Borgo Palazzo 23', [
      S('spine', 'Alla spina|On tap|À la pression|De barril', 'Piccola 0,2 l · media 0,4 l: il prezzo è per la media|Small 0.2 l · medium 0.4 l: price is for the medium|Petite 0,2 l · moyenne 0,4 l : prix pour la moyenne|Pequeña 0,2 l · mediana 0,4 l: precio de la mediana', [
        beer('t1', 'Pils della casa|House pils|Pils maison|Pils de la casa', 'Secca, erbacea, beverina|Dry, grassy, easy-drinking|Sèche, herbacée, désaltérante|Seca, herbácea, fácil de beber', 5, 'Pils', '4,8%', flags=['consigliato']),
        beer('t2', 'Helles|Helles|Helles|Helles', 'Maltata e morbida, alla bavarese|Malty and soft, Bavarian style|Maltée et douce, à la bavaroise|Maltosa y suave, al estilo bávaro', 5, 'Helles', '5,0%'),
        beer('t3', 'Weizen|Weizen|Weizen|Weizen', 'Frumento, banana e chiodi di garofano|Wheat, banana and clove|Froment, banane et clou de girofle|Trigo, plátano y clavo', 5.5, 'Weizen', '5,2%'),
        beer('t4', 'Luppolo Ribelle|Rebel Hop|Houblon Rebelle|Lúpulo Rebelde', 'Agrumi e resina, amaro deciso|Citrus and resin, bold bitterness|Agrumes et résine, amertume franche|Cítricos y resina, amargor marcado', 6.5, 'IPA', '6,5%', flags=['novita']),
        beer('t5', 'Nebbia|Haze|Brume|Niebla', 'Torbida, mango e pesca, poco amara|Hazy, mango and peach, low bitterness|Trouble, mangue et pêche, peu amère|Turbia, mango y melocotón, poco amarga', 7, 'NEIPA', '6,8%'),
        beer('t6', 'Rossa d’Abbazia|Abbey Red|Rousse d’Abbaye|Roja de Abadía', 'Caramello, frutta secca, finale caldo|Caramel, dried fruit, warm finish|Caramel, fruits secs, finale chaleureuse|Caramelo, frutos secos, final cálido', 7, 'Dubbel', '7,2%'),
        beer('t7', 'Notte Nera|Black Night|Nuit Noire|Noche Negra', 'Caffè, cacao, cremosa|Coffee, cocoa, creamy|Café, cacao, crémeuse|Café, cacao, cremosa', 6.5, 'Stout', '5,8%'),
        beer('t8', 'Sour ai lamponi|Raspberry sour|Sour à la framboise|Sour de frambuesa', 'Acidula e fruttata|Tart and fruity|Acidulée et fruitée|Ácida y afrutada', 7, 'Sour', '4,5%'),
        beer('t9', 'Tripel|Tripel|Tripel|Tripel', 'Bionda forte belga, speziata|Strong Belgian blonde, spicy|Blonde forte belge, épicée|Rubia fuerte belga, especiada', 7.5, 'Tripel', '8,5%'),
        beer('t10', 'Spina ospite|Guest tap|Tireuse invitée|Grifo invitado', 'Un birrificio amico ogni settimana|A friendly brewery every week|Une brasserie amie chaque semaine|Una cervecera amiga cada semana', 7, 'Ospite', '—'),
      ]),
      S('degustazione', 'Degustazioni|Tasting flights|Dégustations|Degustaciones', 'Per scoprire le spine|To explore the taps|Pour découvrir les tireuses|Para descubrir los grifos', [
        I('x1', 'Assaggio da quattro|Flight of four|Planche de quatre|Tabla de cuatro', 'Quattro bicchierini da 0,15 l a scelta|Four 0.15 l glasses of your choice|Quatre verres de 0,15 l au choix|Cuatro vasitos de 0,15 l a elegir', 10, 'glutine', flags=['consigliato']),
        I('x2', 'Giro completo|Full round|Tour complet|Ronda completa', 'Tutte le spine in bicchierini da 0,1 l|Every tap in 0.1 l glasses|Toutes les tireuses en verres de 0,1 l|Todos los grifos en vasitos de 0,1 l', 18, 'glutine'),
      ]),
      S('bottiglie', 'In bottiglia|Bottles|En bouteille|En botella', '', [
        beer('y1', 'Saison di campagna|Farmhouse saison|Saison de ferme|Saison de granja', 'Secca, pepata, 0,75 l|Dry, peppery, 0.75 l|Sèche, poivrée, 0,75 l|Seca, especiada, 0,75 l', 16, 'Saison', '6,2%'),
        beer('y2', 'Barley wine|Barley wine|Barley wine|Barley wine', 'Invecchiata in botte, 0,33 l|Barrel-aged, 0.33 l|Vieillie en fût, 0,33 l|Envejecida en barrica, 0,33 l', 12, 'Barley wine', '11%'),
        I('y3', 'Analcolica|Alcohol-free beer|Bière sans alcool|Cerveza sin alcohol', 'Lager, 0,33 l|Lager, 0.33 l|Lager, 0,33 l|Lager, 0,33 l', 4.5, 'glutine', labels=['0,0%']),
      ]),
      S('cucina', 'Dalla cucina|From the kitchen|De la cuisine|De la cocina', 'Fino all’una|Until 1 am|Jusqu’à 1h|Hasta la 1 h', [
        I('c1', 'Tagliere del birraio|Brewer’s board|Planche du brasseur|Tabla del cervecero', 'Salumi, formaggi, mostarde e pane alla birra|Cured meats, cheeses, mustards and beer bread|Charcuterie, fromages, moutardes et pain à la bière|Embutidos, quesos, mostazas y pan de cerveza', 16, 'glutine latte senape solfiti', flags=['consigliato']),
        I('c2', 'Stinco alla birra|Beer-braised pork shank|Jarret à la bière|Codillo a la cerveza', 'Con patate al forno e crauti|With roast potatoes and sauerkraut|Avec pommes de terre rôties et choucroute|Con patatas al horno y chucrut', 18, 'glutine sedano'),
        I('c3', 'Burger del pub|Pub burger|Burger du pub|Hamburguesa del pub', 'Manzo, cheddar alla birra, cipolla caramellata|Beef, beer cheddar, caramelised onion|Bœuf, cheddar à la bière, oignon caramélisé|Ternera, cheddar a la cerveza, cebolla caramelizada', 14, 'glutine latte sesamo senape'),
        I('c4', 'Bratwurst e crauti|Bratwurst and sauerkraut|Bratwurst et choucroute|Bratwurst y chucrut', 'Due salsicce, senape dolce|Two sausages, sweet mustard|Deux saucisses, moutarde douce|Dos salchichas, mostaza dulce', 12, 'senape'),
        I('c5', 'Fish & chips|Fish & chips|Fish & chips|Fish & chips', 'Merluzzo in pastella alla birra, salsa tartara|Cod in beer batter, tartare sauce|Cabillaud en pâte à la bière, sauce tartare|Bacalao rebozado en cerveza, salsa tártara', 15, 'glutine pesce uova'),
        I('c6', 'Pretzel caldo|Warm pretzel|Bretzel chaud|Pretzel caliente', 'Con salsa al formaggio|With cheese sauce|Avec sauce au fromage|Con salsa de queso', 5, 'glutine latte', diet='veg'),
        I('c7', 'Patatine rustiche|Rustic fries|Frites rustiques|Patatas rústicas', 'Con salse a scelta|With sauces of your choice|Avec sauces au choix|Con salsas a elegir', 5, '', diet='vegan'),
        I('c8', 'Anelli di cipolla|Onion rings|Rondelles d’oignon|Aros de cebolla', 'In pastella alla birra|In beer batter|En pâte à la bière|Rebozados en cerveza', 5.5, 'glutine', diet='vegan'),
      ]),
      S('dolci', 'Dolci|Desserts|Desserts|Postres', '', [
        I('d1', 'Tortino alla stout|Stout chocolate cake|Moelleux à la stout|Bizcocho a la stout', 'Cioccolato e birra scura, cuore morbido|Chocolate and dark beer, soft centre|Chocolat et bière brune, cœur fondant|Chocolate y cerveza negra, corazón tierno', 6, 'glutine uova latte'),
        I('d2', 'Strudel di mele|Apple strudel|Strudel aux pommes|Strudel de manzana', 'Con panna montata|With whipped cream|Avec chantilly|Con nata montada', 5.5, 'glutine latte frutta'),
      ]),
    ], note='Le spine cambiano spesso: chiedi al bancone cosa è appena arrivato.|Taps change often: ask at the bar what just arrived.|Les tireuses changent souvent : demandez au comptoir les nouveautés.|Los grifos cambian a menudo: pregunta en la barra qué acaba de llegar.'))

    # ------------------------------------------------------------------ ristorante di lusso, terra (mdc-001, mdc-114)
    save('ristorante', V(venue, 'ristorante', 'Gusto 360°', 'Milano',
      'Ristorante gastronomico|Fine dining|Restaurant gastronomique|Restaurante gastronómico',
      'Stagionalità, territorio e un pizzico di fantasia.|Seasonality, local produce and a pinch of imagination.|Saisonnalité, terroir et une pointe de fantaisie.|Temporada, territorio y una pizca de fantasía.',
      'Mar–Sab 19:30–23|Tue–Sat 7:30–11 pm|Mar–Sam 19h30–23h|Mar–Sáb 19:30–23 h', 'Via Montenapoleone 8', [
      S('benvenuto', 'Per iniziare|To begin|Pour commencer|Para empezar', 'Il pane è fatto da noi ogni giorno con lievito madre|Our bread is made daily with sourdough|Notre pain est fait chaque jour au levain|Nuestro pan se hace a diario con masa madre', [
        I('a1', 'Ostriche Gillardeau|Gillardeau oysters|Huîtres Gillardeau|Ostras Gillardeau', 'Tre pezzi, mignonette allo scalogno|Three pieces, shallot mignonette|Trois pièces, mignonnette à l’échalote|Tres piezas, mignonette de chalota', 18, 'molluschi solfiti'),
        I('a2', 'Battuta di fassona|Fassona beef tartare|Tartare de bœuf fassona|Tartar de ternera fassona', 'Tuorlo marinato, nocciole del Piemonte|Cured yolk, Piedmont hazelnuts|Jaune mariné, noisettes du Piémont|Yema curada, avellanas del Piamonte', 22, 'uova frutta senape', flags=['consigliato']),
        I('a3', 'Uovo morbido e tartufo|Soft egg and truffle|Œuf mollet et truffe|Huevo tierno y trufa', 'Fonduta di Castelmagno, tartufo bianco|Castelmagno fondue, white truffle|Fondue de Castelmagno, truffe blanche|Fondue de Castelmagno, trufa blanca', 34, 'uova latte', flags=['stagione']),
        I('a4', 'Foie gras|Foie gras|Foie gras|Foie gras', 'Torchon, pan brioche, fichi al porto|Torchon, brioche, port-soaked figs|Torchon, brioche, figues au porto|Torchon, pan brioche, higos al oporto', 28, 'glutine uova latte solfiti'),
      ]),
      S('primi', 'Primi|First courses|Premiers plats|Primeros', '', [
        I('p1', 'Risotto allo zafferano|Saffron risotto|Risotto au safran|Risotto de azafrán', 'Midollo arrostito, polvere di liquirizia|Roasted marrow, liquorice dust|Moelle rôtie, poudre de réglisse|Tuétano asado, polvo de regaliz', 26, 'latte sedano'),
        I('p2', 'Plin al sugo d’arrosto|Plin with roast jus|Plin au jus de rôti|Plin con jugo de asado', 'Ravioli piemontesi pizzicati a mano|Hand-pinched Piedmont ravioli|Raviolis piémontais pincés à la main|Raviolis piamonteses pellizcados a mano', 24, 'glutine uova latte sedano'),
        I('p3', 'Tagliolini al tartufo bianco|White truffle tagliolini|Tagliolini à la truffe blanche|Tagliolini con trufa blanca', '40 tuorli, burro di malga|40 yolks, mountain butter|40 jaunes, beurre d’alpage|40 yemas, mantequilla de montaña', 48, 'glutine uova latte', flags=['stagione']),
        I('p4', 'Spaghettone al pomodoro|Spaghettone with tomato|Spaghettone à la tomate|Spaghettone con tomate', 'Tre pomodori, basilico, olio del Garda|Three tomatoes, basil, Garda olive oil|Trois tomates, basilic, huile du Garda|Tres tomates, albahaca, aceite del Garda', 22, 'glutine', diet='vegan'),
      ]),
      S('secondi', 'Secondi|Main courses|Plats|Segundos', '', [
        I('s1', 'Guancia di vitello|Veal cheek|Joue de veau|Carrillera de ternera', 'Brasata al Barolo, purè di sedano rapa|Braised in Barolo, celeriac purée|Braisée au Barolo, purée de céleri-rave|Estofada al Barolo, puré de apionabo', 34, 'latte sedano solfiti'),
        I('s2', 'Filetto di manzo Wagyu|Wagyu beef fillet|Filet de bœuf wagyu|Solomillo de ternera wagyu', 'Cento grammi, salsa al pepe verde|One hundred grams, green pepper sauce|Cent grammes, sauce au poivre vert|Cien gramos, salsa de pimienta verde', 68, 'latte solfiti', flags=['consigliato']),
        I('s3', 'Piccione in due cotture|Pigeon two ways|Pigeon en deux cuissons|Pichón en dos cocciones', 'Petto rosato, coscia confit, frutti rossi|Pink breast, confit leg, red berries|Suprême rosé, cuisse confite, fruits rouges|Pechuga rosada, muslo confitado, frutos rojos', 42, 'sedano solfiti'),
        I('s4', 'Rombo al burro nocciola|Turbot in brown butter|Turbot au beurre noisette|Rodaballo con mantequilla tostada', 'Carciofi e limone candito|Artichokes and candied lemon|Artichauts et citron confit|Alcachofas y limón confitado', 44, 'pesce latte'),
        I('s5', 'Sedano rapa al sale|Salt-baked celeriac|Céleri-rave en croûte de sel|Apionabo a la sal', 'Nocciole, tartufo nero, jus vegetale|Hazelnuts, black truffle, vegetable jus|Noisettes, truffe noire, jus végétal|Avellanas, trufa negra, jugo vegetal', 30, 'sedano frutta', diet='vegan'),
      ]),
      S('formaggi', 'Formaggi|Cheese|Fromages|Quesos', '', [
        I('f1', 'Carrello dei formaggi|Cheese trolley|Chariot de fromages|Carro de quesos', 'Cinque affinati scelti per voi, mostarde della casa|Five aged cheeses chosen for you, house mustards|Cinq fromages affinés choisis pour vous, moutardes maison|Cinco quesos curados elegidos para ti, mostazas de la casa', 22, 'latte senape solfiti'),
      ]),
      S('dolci', 'Dolci|Desserts|Desserts|Postres', '', [
        I('d1', 'Tiramisù al cucchiaio|Spoon tiramisù|Tiramisù à la cuillère|Tiramisú a cucharadas', 'Rivisitato con caffè di specialità|Reimagined with specialty coffee|Revisité au café de spécialité|Reinterpretado con café de especialidad', 14, 'glutine uova latte'),
        I('d2', 'Soufflé al Grand Marnier|Grand Marnier soufflé|Soufflé au Grand Marnier|Suflé de Grand Marnier', 'Da ordinare a inizio cena|To be ordered at the start|À commander en début de repas|Para pedir al inicio de la cena', 16, 'glutine uova latte'),
        I('d3', 'Cioccolato in cinque consistenze|Chocolate in five textures|Chocolat en cinq textures|Chocolate en cinco texturas', 'Grand cru 70%, sale di Maldon|70% grand cru, Maldon salt|Grand cru 70 %, sel de Maldon|Grand cru 70 %, sal de Maldon', 15, 'latte uova soia'),
        I('d4', 'Piccola pasticceria|Petits fours|Mignardises|Petits fours', 'Con il caffè|With coffee|Avec le café|Con el café', 8, 'glutine uova latte frutta'),
      ]),
      S('cantina', 'Cantina|Wine cellar|Cave|Bodega', 'Oltre 400 etichette: chiedi al sommelier|Over 400 labels: ask the sommelier|Plus de 400 références : demandez au sommelier|Más de 400 referencias: pregunta al sumiller', [
        I('w1', 'Franciacorta Riserva|Franciacorta Riserva|Franciacorta Riserva|Franciacorta Riserva', 'Calice|Glass|Verre|Copa', 18, 'solfiti'),
        I('w2', 'Champagne Blanc de Blancs|Champagne Blanc de Blancs|Champagne Blanc de Blancs|Champagne Blanc de Blancs', 'Calice|Glass|Verre|Copa', 24, 'solfiti'),
        I('w3', 'Barolo 2016|Barolo 2016|Barolo 2016|Barolo 2016', 'Bottiglia|Bottle|Bouteille|Botella', 140, 'solfiti'),
        I('w4', 'Abbinamento vini|Wine pairing|Accord mets-vins|Maridaje de vinos', 'Cinque calici con il percorso|Five glasses with the tasting menu|Cinq verres avec le menu dégustation|Cinco copas con el menú degustación', 75, 'solfiti'),
        I('w5', 'Acqua minerale|Mineral water|Eau minérale|Agua mineral', '0,75 l|0.75 l|0,75 l|0,75 l', 5, ''),
        I('w6', 'Caffè e piccola pasticceria|Coffee and petits fours|Café et mignardises|Café y petits fours', '', 7, 'glutine uova latte'),
      ]),
    ], tasting={'after': 'secondi', 'title': 'Percorso del territorio', 'price': 140, 'items': ['Battuta di fassona', 'Uovo morbido e tartufo', 'Plin al sugo d’arrosto', 'Piccione in due cotture', 'Cioccolato in cinque consistenze'], 'note': 'Per tutto il tavolo. Abbinamento vini +75 €.',
      'i18n': {'en': {'title': 'Local tasting menu', 'items': ['Fassona beef tartare', 'Soft egg and truffle', 'Plin with roast jus', 'Pigeon two ways', 'Chocolate in five textures'], 'note': 'For the whole table. Wine pairing +€75.'},
               'fr': {'title': 'Parcours du terroir', 'items': ['Tartare de bœuf fassona', 'Œuf mollet et truffe', 'Plin au jus de rôti', 'Pigeon en deux cuissons', 'Chocolat en cinq textures'], 'note': 'Pour toute la table. Accord mets-vins +75 €.'},
               'es': {'title': 'Recorrido del territorio', 'items': ['Tartar de ternera fassona', 'Huevo tierno y trufa', 'Plin con jugo de asado', 'Pichón en dos cocciones', 'Chocolate en cinco texturas'], 'note': 'Para toda la mesa. Maridaje de vinos +75 €.'}}},
      note='Segnalateci allergie e intolleranze: la cucina adatta ogni piatto.|Let us know about allergies and intolerances: the kitchen adapts every dish.|Signalez-nous allergies et intolérances : la cuisine adapte chaque plat.|Avísanos de alergias e intolerancias: la cocina adapta cada plato.'))

    # ------------------------------------------------------------------ ristorante di lusso, mare (mdc-009, mdc-115)
    save('pesce-fine', V(venue, 'pesce-fine', 'Laguna', 'Venezia',
      'Ristorante di pesce|Seafood restaurant|Restaurant de poisson|Restaurante de pescado',
      'Il pescato del giorno, crudo, al vapore o alla griglia.|The day’s catch, raw, steamed or grilled.|La pêche du jour, crue, à la vapeur ou grillée.|La pesca del día, cruda, al vapor o a la parrilla.',
      'Mer–Dom 12:30–14:30 · 19:30–22:30|Wed–Sun 12:30–2:30 pm · 7:30–10:30 pm|Mer–Dim 12h30–14h30 · 19h30–22h30|Mié–Dom 12:30–14:30 · 19:30–22:30 h', 'Fondamenta delle Zattere 12', [
      S('crudi', 'Crudi|Raw bar|Crus|Crudos', 'Il pesce crudo è abbattuto a norma di legge|Raw fish is blast-frozen as required by law|Le poisson cru est surgelé selon la loi|El pescado crudo se ultracongela según la ley', [
        I('c1', 'Plateau royal|Plateau royal|Plateau royal|Plateau royal', 'Ostriche, scampi, gamberi rossi, tartufi di mare, per due|Oysters, langoustines, red prawns, venus clams, for two|Huîtres, langoustines, crevettes rouges, praires, pour deux|Ostras, cigalas, gambas rojas, almejas, para dos', 95, 'molluschi crostacei', flags=['consigliato']),
        I('c2', 'Ostriche|Oysters|Huîtres|Ostras', 'Selezione del giorno, al pezzo|Daily selection, each|Sélection du jour, à la pièce|Selección del día, por unidad', 5, 'molluschi'),
        I('c3', 'Scampi di Chioggia|Chioggia langoustines|Langoustines de Chioggia|Cigalas de Chioggia', 'Crudi, olio e lime|Raw, olive oil and lime|Crues, huile et citron vert|Crudas, aceite y lima', 28, 'crostacei'),
        I('c4', 'Carpaccio di ricciola|Amberjack carpaccio|Carpaccio de sériole|Carpaccio de pez limón', 'Agrumi, finocchio, pepe rosa|Citrus, fennel, pink pepper|Agrumes, fenouil, baies roses|Cítricos, hinojo, pimienta rosa', 22, 'pesce'),
        I('c5', 'Caviale Oscietra|Oscietra caviar|Caviar Oscietra|Caviar Oscietra', 'Trenta grammi, blinis e panna acida|Thirty grams, blinis and sour cream|Trente grammes, blinis et crème aigre|Treinta gramos, blinis y nata agria', 110, 'pesce glutine latte uova'),
      ]),
      S('antipasti', 'Antipasti|Starters|Entrées|Entrantes', '', [
        I('a1', 'Sarde in saor|Sarde in saor|Sardines en saor|Sardinas en saor', 'Cipolla, uvetta, pinoli, polenta bianca|Onion, raisins, pine nuts, white polenta|Oignon, raisins secs, pignons, polenta blanche|Cebolla, pasas, piñones, polenta blanca', 16, 'pesce frutta solfiti'),
        I('a2', 'Capesante gratinate|Gratinated scallops|Saint-Jacques gratinées|Vieiras gratinadas', 'Al burro e prezzemolo|With butter and parsley|Au beurre et persil|Con mantequilla y perejil', 21, 'molluschi latte glutine'),
        I('a3', 'Polpo arrostito|Roast octopus|Poulpe rôti|Pulpo asado', 'Crema di patate affumicate, paprika|Smoked potato cream, paprika|Crème de pommes de terre fumées, paprika|Crema de patata ahumada, pimentón', 19, 'molluschi latte'),
        I('a4', 'Moeche fritte|Fried soft-shell crabs|Crabes mous frits|Cangrejos de muda fritos', 'Granchi di laguna, solo in stagione|Lagoon crabs, only in season|Crabes de la lagune, en saison|Cangrejos de laguna, solo en temporada', 26, 'crostacei glutine uova', flags=['stagione']),
      ]),
      S('primi', 'Primi|First courses|Premiers plats|Primeros', '', [
        I('p1', 'Spaghetti alle vongole|Spaghetti with clams|Spaghetti aux palourdes|Espaguetis con almejas', 'Vongole veraci, bottarga di muggine|Carpet clams, mullet bottarga|Palourdes, poutargue de mulet|Almejas finas, botarga de mújol', 26, 'glutine molluschi pesce'),
        I('p2', 'Risotto al nero di seppia|Squid ink risotto|Risotto à l’encre de seiche|Risotto con tinta de sepia', 'Seppie di laguna|Lagoon cuttlefish|Seiches de la lagune|Sepias de la laguna', 24, 'molluschi latte sedano'),
        I('p3', 'Tagliolini all’astice|Lobster tagliolini|Tagliolini au homard|Tagliolini con bogavante', 'Mezzo astice blu, pomodorino|Half blue lobster, cherry tomato|Demi-homard bleu, tomate cerise|Medio bogavante azul, tomate cherry', 38, 'glutine uova crostacei sedano', flags=['consigliato']),
        I('p4', 'Bigoli in salsa|Bigoli in salsa|Bigoli in salsa|Bigoli in salsa', 'Acciughe e cipolla stufata|Anchovies and stewed onion|Anchois et oignon fondant|Anchoas y cebolla pochada', 20, 'glutine pesce'),
      ]),
      S('secondi', 'Secondi|Main courses|Plats|Segundos', '', [
        I('s1', 'Branzino al sale|Salt-baked sea bass|Bar en croûte de sel|Lubina a la sal', 'Per due, verdure dell’orto|For two, garden vegetables|Pour deux, légumes du potager|Para dos, verduras de la huerta', 70, 'pesce'),
        I('s2', 'Rombo chiodato|Turbot|Turbot|Rodaballo', 'Al forno con patate e olive taggiasche|Baked with potatoes and Taggiasca olives|Au four avec pommes de terre et olives taggiasche|Al horno con patatas y aceitunas taggiasca', 42, 'pesce'),
        I('s3', 'Fritto della laguna|Lagoon fry|Friture de la lagune|Fritura de la laguna', 'Calamari, gamberi, moeche, verdure|Squid, prawns, soft-shell crabs, vegetables|Calamars, crevettes, crabes mous, légumes|Calamares, gambas, cangrejos, verduras', 32, 'glutine molluschi crostacei pesce'),
        I('s4', 'Catalana di astice|Lobster Catalan salad|Homard à la catalane|Bogavante a la catalana', 'Astice intero, cipolla di Tropea, sedano|Whole lobster, Tropea onion, celery|Homard entier, oignon de Tropea, céleri|Bogavante entero, cebolla de Tropea, apio', 64, 'crostacei sedano'),
        I('s5', 'Tonno scottato|Seared tuna|Thon snacké|Atún marcado', 'Crosta di sesamo, salsa ponzu|Sesame crust, ponzu sauce|Croûte de sésame, sauce ponzu|Costra de sésamo, salsa ponzu', 36, 'pesce sesamo soia'),
      ]),
      S('dolci', 'Dolci|Desserts|Desserts|Postres', '', [
        I('d1', 'Tiramisù veneziano|Venetian tiramisù|Tiramisù vénitien|Tiramisú veneciano', '', 12, 'glutine uova latte'),
        I('d2', 'Sorbetto al limone|Lemon sorbet|Sorbet au citron|Sorbete de limón', 'Con vodka alla menta, se volete|With mint vodka, if you like|Avec vodka à la menthe, si vous le souhaitez|Con vodka a la menta, si quieres', 9, ''),
        I('d3', 'Crema fritta e zabaione|Fried custard and zabaglione|Crème frite et sabayon|Crema frita y zabaglione', '', 13, 'glutine uova latte solfiti'),
      ]),
      S('cantina', 'Cantina|Wine cellar|Cave|Bodega', '', [
        I('w1', 'Prosecco Superiore Cartizze|Prosecco Superiore Cartizze|Prosecco Superiore Cartizze|Prosecco Superiore Cartizze', 'Calice|Glass|Verre|Copa', 14, 'solfiti'),
        I('w2', 'Champagne rosé|Rosé champagne|Champagne rosé|Champagne rosado', 'Calice|Glass|Verre|Copa', 26, 'solfiti'),
        I('w3', 'Soave Classico|Soave Classico|Soave Classico|Soave Classico', 'Bottiglia|Bottle|Bouteille|Botella', 48, 'solfiti'),
        I('w4', 'Acqua minerale|Mineral water|Eau minérale|Agua mineral', '0,75 l|0.75 l|0,75 l|0,75 l', 5, ''),
      ]),
    ], note='Il pescato cambia ogni giorno: chiedete al cameriere cosa è arrivato stamattina.|The catch changes daily: ask your waiter what came in this morning.|La pêche change chaque jour : demandez au serveur ce qui est arrivé ce matin.|La pesca cambia cada día: pregunta al camarero qué ha llegado esta mañana.'))
