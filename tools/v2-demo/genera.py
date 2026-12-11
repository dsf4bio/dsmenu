# Menu dimostrativi dei modelli v2 (locali, piatti e prezzi di fantasia) → tools/v2-demo/*.json
# python3 tools/v2-demo/genera.py
import json, os
OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)

def it(id, n, d, p, al, en, fr, es, **kw):
    o = {'id': id, 'name': n, 'description': d, 'price': p, 'allergens': al}
    o.update(kw)
    o['i18n'] = {l: {'name': v[0], 'description': v[1]} for l, v in (('en', en), ('fr', fr), ('es', es)) if v}
    return o

def sec(id, t, sub, tr, items, **kw):
    s = {'id': id, 'title': t, 'subtitle': sub, 'items': items}
    s.update(kw)
    s['i18n'] = {l: {'title': v[0], 'subtitle': v[1]} for l, v in zip(('en', 'fr', 'es'), tr)}
    return s

def venue(slug, name, city, kicker, tagline, hours, address, ktr, ttr, htr, sections, note=None, ntr=None, tasting=None):
    info = {'kicker': kicker, 'tagline': tagline, 'hours': hours, 'address': address, 'phone': '+39 000 000 0000',
            'website': 'https://example.com', 'instagram': 'https://instagram.com/example',
            'i18n': {l: {'kicker': k, 'tagline': t, 'hours': h} for l, k, t, h in zip(('en', 'fr', 'es'), ktr, ttr, htr)}}
    extras = {}
    if note:
        extras['note'] = note
        extras['i18n'] = {l: {'note': v} for l, v in zip(('en', 'fr', 'es'), ntr)}
    if tasting: extras['tasting'] = tasting
    return {'slug': slug, 'name': name, 'city': city, 'lang': 'it', 'info': info, 'data': {'sections': sections, 'extras': extras}}

def save(key, v):
    json.dump(v, open(f'{OUT}/{key}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ pizzeria
save('pizzeria', venue('fornace-1959', 'Fornace 1959', 'Napoli', 'Pizzeria napoletana', 'Impasto a lunga lievitazione, forno a legna a 450 gradi.', 'Tutti i giorni 19–24',
  'Via dei Tribunali 59',
  ['Neapolitan pizzeria', 'Pizzeria napolitaine', 'Pizzería napolitana'],
  ['Long-rise dough, wood-fired oven at 450 degrees.', 'Pâte à longue fermentation, four à bois à 450 degrés.', 'Masa de larga fermentación, horno de leña a 450 grados.'],
  ['Every day 7 pm–midnight', 'Tous les jours 19h–24h', 'Todos los días 19–24 h'],
  [
    sec('classiche', 'Le classiche', 'Come si fanno a Napoli da sempre', [('The classics', 'The way Naples has always made them'), ('Les classiques', 'Comme on les fait à Naples depuis toujours'), ('Las clásicas', 'Como se han hecho siempre en Nápoles')], [
      it('c1', 'Marinara', 'Pomodoro San Marzano, aglio, origano, olio extravergine', 6, ['glutine'], ('Marinara', 'San Marzano tomato, garlic, oregano, extra virgin olive oil'), ('Marinara', 'Tomate San Marzano, ail, origan, huile d’olive vierge extra'), ('Marinara', 'Tomate San Marzano, ajo, orégano, aceite de oliva virgen extra'), diet='vegan'),
      it('c2', 'Margherita', 'Pomodoro San Marzano, fior di latte, basilico', 7, ['glutine', 'latte'], ('Margherita', 'San Marzano tomato, fior di latte, basil'), ('Margherita', 'Tomate San Marzano, fior di latte, basilic'), ('Margarita', 'Tomate San Marzano, fior di latte, albahaca'), diet='veg', flags=['consigliato']),
      it('c3', 'Diavola', 'Pomodoro, fior di latte, salame piccante, olio al peperoncino', 9, ['glutine', 'latte'], ('Diavola', 'Tomato, fior di latte, spicy salami, chilli oil'), ('Diavola', 'Tomate, fior di latte, salami piquant, huile pimentée'), ('Diavola', 'Tomate, fior di latte, salami picante, aceite de guindilla'), spicy=True),
      it('c4', 'Capricciosa', 'Pomodoro, fior di latte, prosciutto cotto, funghi, carciofi, olive', 10, ['glutine', 'latte'], ('Capricciosa', 'Tomato, fior di latte, ham, mushrooms, artichokes, olives'), ('Capricciosa', 'Tomate, fior di latte, jambon, champignons, artichauts, olives'), ('Capricciosa', 'Tomate, fior di latte, jamón cocido, setas, alcachofas, aceitunas')),
    ]),
    sec('speciali', 'Le speciali', 'Cambiano con le stagioni', [('Specials', 'They change with the seasons'), ('Les spéciales', 'Elles changent avec les saisons'), ('Las especiales', 'Cambian con las estaciones')], [
      it('s1', 'Fornace', 'Provola affumicata, salsiccia, friarielli, peperoncino', 12, ['glutine', 'latte'], ('Fornace', 'Smoked provola, sausage, friarielli greens, chilli'), ('Fornace', 'Provola fumée, saucisse, friarielli, piment'), ('Fornace', 'Provola ahumada, salchicha, friarielli, guindilla'), spicy=True, flags=['consigliato']),
      it('s2', 'Zucca e guanciale', 'Crema di zucca, fior di latte, guanciale croccante, pecorino', 12, ['glutine', 'latte'], ('Pumpkin and guanciale', 'Pumpkin cream, fior di latte, crispy guanciale, pecorino'), ('Courge et guanciale', 'Crème de courge, fior di latte, guanciale croustillant, pecorino'), ('Calabaza y guanciale', 'Crema de calabaza, fior di latte, guanciale crujiente, pecorino'), flags=['stagione']),
      it('s3', 'Bufala e pomodorini', 'Pomodorini del piennolo, mozzarella di bufala a crudo, basilico', 13, ['glutine', 'latte'], ('Buffalo and cherry tomatoes', 'Piennolo cherry tomatoes, raw buffalo mozzarella, basil'), ('Bufflonne et tomates cerises', 'Tomates cerises du piennolo, mozzarella de bufflonne crue, basilic'), ('Búfala y tomates cherry', 'Tomates cherry del piennolo, mozzarella de búfala en crudo, albahaca'), diet='veg', flags=['novita']),
    ]),
    sec('fritti', 'Fritti', 'Per cominciare, all’uso napoletano', [('Fried', 'To start, Neapolitan style'), ('Fritures', 'Pour commencer, à la napolitaine'), ('Fritos', 'Para empezar, al estilo napolitano')], [
      it('f1', 'Frittatina di pasta', 'Bucatini, besciamella, piselli e carne', 4, ['glutine', 'latte', 'uova'], ('Pasta frittatina', 'Bucatini, béchamel, peas and meat'), ('Frittatina de pâtes', 'Bucatini, béchamel, petits pois et viande'), ('Frittatina de pasta', 'Bucatini, bechamel, guisantes y carne')),
      it('f2', 'Montanara', 'Pizzetta fritta con pomodoro e parmigiano', 4, ['glutine', 'latte'], ('Montanara', 'Small fried pizza with tomato and parmesan'), ('Montanara', 'Petite pizza frite à la tomate et au parmesan'), ('Montanara', 'Pizzeta frita con tomate y parmesano'), diet='veg'),
      it('f3', 'Crocchè di patate', 'Patate, fior di latte, pepe', 3, ['glutine', 'latte', 'uova'], ('Potato croquettes', 'Potatoes, fior di latte, pepper'), ('Croquettes de pommes de terre', 'Pommes de terre, fior di latte, poivre'), ('Croquetas de patata', 'Patata, fior di latte, pimienta'), diet='veg'),
    ]),
    sec('bere', 'Da bere e dolci', '', [('Drinks and desserts', ''), ('Boissons et desserts', ''), ('Bebidas y postres', '')], [
      it('b1', 'Birra artigianale', 'Bionda, 0,4 l', 6, ['glutine'], ('Craft beer', 'Lager, 0.4 l'), ('Bière artisanale', 'Blonde, 0,4 l'), ('Cerveza artesanal', 'Rubia, 0,4 l')),
      it('b2', 'Babà al rum', 'Con crema e amarene', 6, ['glutine', 'uova', 'latte'], ('Rum babà', 'With custard and sour cherries'), ('Baba au rhum', 'Avec crème et griottes'), ('Babá al ron', 'Con crema y guindas')),
      it('b3', 'Acqua', '0,75 l', 2.5, [], ('Water', '0.75 l'), ('Eau', '0,75 l'), ('Agua', '0,75 l')),
    ]),
  ],
  note='Impasto anche **senza glutine** su richiesta, cotto in un forno separato.',
  ntr=['**Gluten-free** dough on request, baked in a separate oven.', 'Pâte **sans gluten** sur demande, cuite dans un four séparé.', 'Masa **sin gluten** bajo pedido, horneada en un horno aparte.']))

# ------------------------------------------------------------------ cocktail bar
save('cocktail', venue('velluto', 'Velluto', 'Milano', 'Cocktail bar', 'Drink d’autore, musica bassa, luce calda. Dal tramonto in poi.', 'Mar–Dom 18–2',
  'Corso Garibaldi 7',
  ['Cocktail bar', 'Bar à cocktails', 'Coctelería'],
  ['Signature drinks, low music, warm light. From sunset onwards.', 'Cocktails d’auteur, musique douce, lumière chaude. Dès le coucher du soleil.', 'Cócteles de autor, música baja, luz cálida. Desde el atardecer.'],
  ['Tue–Sun 6 pm–2 am', 'Mar–Dim 18h–2h', 'Mar–Dom 18–2 h'],
  [
    sec('signature', 'Signature', 'Nati al nostro bancone', [('Signature', 'Born at our bar'), ('Signature', 'Nés à notre comptoir'), ('De autor', 'Nacidos en nuestra barra')], [
      it('g1', 'Velluto Rosso', 'Gin, bitter, vermouth al cacao, scorza d’arancia', 12, ['solfiti'], ('Red Velvet', 'Gin, bitter, cocoa vermouth, orange peel'), ('Velours Rouge', 'Gin, bitter, vermouth au cacao, zeste d’orange'), ('Terciopelo Rojo', 'Ginebra, bitter, vermut de cacao, piel de naranja'), flags=['consigliato']),
      it('g2', 'Nebbia', 'Vodka, sakè, cetriolo, fiori di sambuco', 12, [], ('Fog', 'Vodka, sake, cucumber, elderflower'), ('Brume', 'Vodka, saké, concombre, fleur de sureau'), ('Niebla', 'Vodka, sake, pepino, flor de saúco')),
      it('g3', 'Ultima Luce', 'Rum invecchiato, miele, lime, pepe rosa', 13, [], ('Last Light', 'Aged rum, honey, lime, pink pepper'), ('Dernière Lueur', 'Rhum vieux, miel, citron vert, baies roses'), ('Última Luz', 'Ron añejo, miel, lima, pimienta rosa'), flags=['novita']),
    ]),
    sec('classici', 'Classici', 'Le ricette di sempre, fatte bene', [('Classics', 'The timeless recipes, done right'), ('Classiques', 'Les recettes de toujours, bien faites'), ('Clásicos', 'Las recetas de siempre, bien hechas')], [
      it('k1', 'Negroni', 'Gin, Campari, vermouth rosso', 10, ['solfiti'], ('Negroni', 'Gin, Campari, red vermouth'), ('Negroni', 'Gin, Campari, vermouth rouge'), ('Negroni', 'Ginebra, Campari, vermut rojo')),
      it('k2', 'Old Fashioned', 'Bourbon, zucchero, angostura', 11, [], ('Old Fashioned', 'Bourbon, sugar, Angostura'), ('Old Fashioned', 'Bourbon, sucre, Angostura'), ('Old Fashioned', 'Bourbon, azúcar, Angostura')),
      it('k3', 'Martini', 'Gin o vodka, vermouth secco, oliva o scorza', 11, ['solfiti'], ('Martini', 'Gin or vodka, dry vermouth, olive or twist'), ('Martini', 'Gin ou vodka, vermouth sec, olive ou zeste'), ('Martini', 'Ginebra o vodka, vermut seco, aceituna o piel')),
      it('k4', 'Whisky Sour', 'Whisky, limone, zucchero, albume', 10, ['uova'], ('Whisky Sour', 'Whisky, lemon, sugar, egg white'), ('Whisky Sour', 'Whisky, citron, sucre, blanc d’œuf'), ('Whisky Sour', 'Whisky, limón, azúcar, clara de huevo')),
    ]),
    sec('zero', 'Analcolici', 'Stessa cura, zero alcol', [('Alcohol-free', 'Same care, zero alcohol'), ('Sans alcool', 'Même soin, zéro alcool'), ('Sin alcohol', 'El mismo cuidado, cero alcohol')], [
      it('z1', 'Giardino', 'Basilico, mela verde, lime, acqua tonica', 8, [], ('Garden', 'Basil, green apple, lime, tonic water'), ('Jardin', 'Basilic, pomme verte, citron vert, tonic'), ('Jardín', 'Albahaca, manzana verde, lima, tónica'), diet='vegan'),
      it('z2', 'Spritz Zero', 'Aperitivo analcolico, soda, arancia', 7, [], ('Spritz Zero', 'Alcohol-free aperitif, soda, orange'), ('Spritz Zéro', 'Apéritif sans alcool, soda, orange'), ('Spritz Cero', 'Aperitivo sin alcohol, soda, naranja'), diet='vegan'),
    ]),
    sec('cucina', 'Da mangiare', 'Piccoli piatti da condividere', [('To eat', 'Small plates to share'), ('À grignoter', 'Petites assiettes à partager'), ('Para comer', 'Platos pequeños para compartir')], [
      it('m1', 'Olive e mandorle tostate', '', 5, ['frutta'], ('Olives and toasted almonds', ''), ('Olives et amandes grillées', ''), ('Aceitunas y almendras tostadas', ''), diet='vegan'),
      it('m2', 'Tagliere di salumi e formaggi', 'Per due persone', 16, ['latte', 'solfiti'], ('Cured meats and cheese board', 'For two'), ('Planche de charcuterie et fromages', 'Pour deux personnes'), ('Tabla de embutidos y quesos', 'Para dos personas')),
      it('m3', 'Tartare di tonno', 'Avocado, sesamo, lime', 14, ['pesce', 'sesamo', 'soia'], ('Tuna tartare', 'Avocado, sesame, lime'), ('Tartare de thon', 'Avocat, sésame, citron vert'), ('Tartar de atún', 'Aguacate, sésamo, lima')),
    ]),
  ],
  note='Chiedi al barman: ogni drink si può fare **anche analcolico**.',
  ntr=['Ask the bartender: every drink can also be made **alcohol-free**.', 'Demandez au barman : chaque cocktail existe aussi **sans alcool**.', 'Pregunta al barman: cualquier cóctel se puede hacer **sin alcohol**.']))

# ------------------------------------------------------------------ sushi
save('sushi', venue('hanami', 'Hanami', 'Torino', 'Sushi e cucina giapponese', 'Pesce scelto ogni mattina, riso condito al momento.', 'Mar–Dom 12–14:30 · 19–23',
  'Via Po 21',
  ['Sushi and Japanese cooking', 'Sushi et cuisine japonaise', 'Sushi y cocina japonesa'],
  ['Fish chosen every morning, rice seasoned to order.', 'Poisson choisi chaque matin, riz assaisonné à la minute.', 'Pescado elegido cada mañana, arroz aliñado al momento.'],
  ['Tue–Sun 12–2:30 pm · 7–11 pm', 'Mar–Dim 12h–14h30 · 19h–23h', 'Mar–Dom 12–14:30 · 19–23 h'],
  [
    sec('nigiri', 'Nigiri', 'Due pezzi per porzione', [('Nigiri', 'Two pieces per serving'), ('Nigiri', 'Deux pièces par portion'), ('Nigiri', 'Dos piezas por ración')], [
      it('n1', 'Sake', 'Salmone', 5, ['pesce'], ('Sake', 'Salmon'), ('Sake', 'Saumon'), ('Sake', 'Salmón')),
      it('n2', 'Maguro', 'Tonno', 6, ['pesce'], ('Maguro', 'Tuna'), ('Maguro', 'Thon'), ('Maguro', 'Atún')),
      it('n3', 'Ebi', 'Gambero cotto', 5, ['crostacei'], ('Ebi', 'Cooked prawn'), ('Ebi', 'Crevette cuite'), ('Ebi', 'Gamba cocida')),
      it('n4', 'Unagi', 'Anguilla laccata, salsa kabayaki', 7, ['pesce', 'soia', 'glutine'], ('Unagi', 'Glazed eel, kabayaki sauce'), ('Unagi', 'Anguille laquée, sauce kabayaki'), ('Unagi', 'Anguila lacada, salsa kabayaki'), flags=['consigliato']),
    ]),
    sec('maki', 'Uramaki', 'Otto pezzi', [('Uramaki', 'Eight pieces'), ('Uramaki', 'Huit pièces'), ('Uramaki', 'Ocho piezas')], [
      it('u1', 'California', 'Granchio, avocado, cetriolo, sesamo', 10, ['crostacei', 'sesamo', 'uova'], ('California', 'Crab, avocado, cucumber, sesame'), ('California', 'Crabe, avocat, concombre, sésame'), ('California', 'Cangrejo, aguacate, pepino, sésamo')),
      it('u2', 'Ebiten', 'Gambero in tempura, maionese piccante', 12, ['crostacei', 'glutine', 'uova'], ('Ebiten', 'Tempura prawn, spicy mayo'), ('Ebiten', 'Crevette tempura, mayonnaise épicée'), ('Ebiten', 'Gamba en tempura, mayonesa picante'), spicy=True),
      it('u3', 'Yasai', 'Avocado, cetriolo, mango, sesamo', 9, ['sesamo'], ('Yasai', 'Avocado, cucumber, mango, sesame'), ('Yasai', 'Avocat, concombre, mangue, sésame'), ('Yasai', 'Aguacate, pepino, mango, sésamo'), diet='vegan'),
    ]),
    sec('sashimi', 'Sashimi', 'Tagliato al momento', [('Sashimi', 'Sliced to order'), ('Sashimi', 'Tranché à la minute'), ('Sashimi', 'Cortado al momento')], [
      it('h1', 'Sashimi misto', 'Dodici fette: salmone, tonno, ricciola', 18, ['pesce'], ('Mixed sashimi', 'Twelve slices: salmon, tuna, amberjack'), ('Sashimi mixte', 'Douze tranches : saumon, thon, sériole'), ('Sashimi variado', 'Doce lonchas: salmón, atún, pez limón')),
      it('h2', 'Ricciola e yuzu', 'Sei fette, ponzu, peperoncino fresco', 14, ['pesce', 'soia', 'glutine'], ('Amberjack and yuzu', 'Six slices, ponzu, fresh chilli'), ('Sériole et yuzu', 'Six tranches, ponzu, piment frais'), ('Pez limón y yuzu', 'Seis lonchas, ponzu, guindilla fresca'), flags=['stagione']),
    ]),
    sec('caldi', 'Piatti caldi', '', [('Hot dishes', ''), ('Plats chauds', ''), ('Platos calientes', '')], [
      it('w1', 'Ramen tonkotsu', 'Brodo di maiale, chashu, uovo marinato', 15, ['glutine', 'uova', 'soia', 'sesamo'], ('Tonkotsu ramen', 'Pork broth, chashu, marinated egg'), ('Ramen tonkotsu', 'Bouillon de porc, chashu, œuf mariné'), ('Ramen tonkotsu', 'Caldo de cerdo, chashu, huevo marinado'), flags=['consigliato']),
      it('w2', 'Gyoza', 'Sei ravioli alla piastra, maiale e verza', 8, ['glutine', 'soia'], ('Gyoza', 'Six pan-fried dumplings, pork and cabbage'), ('Gyoza', 'Six raviolis grillés, porc et chou'), ('Gyoza', 'Seis empanadillas a la plancha, cerdo y col')),
      it('w3', 'Edamame', 'Sale marino', 5, ['soia'], ('Edamame', 'Sea salt'), ('Edamame', 'Sel marin'), ('Edamame', 'Sal marina'), diet='vegan'),
    ]),
  ]))

# ------------------------------------------------------------------ burger
save('burger', venue('smash-club', 'Smash Club', 'Bologna', 'Burger e street food', 'Carne schiacciata sulla piastra rovente, pane brioche fatto da noi.', 'Tutti i giorni 12–15 · 18:30–24',
  'Via Zamboni 33',
  ['Burgers and street food', 'Burgers et street food', 'Hamburguesas y street food'],
  ['Beef smashed on a scorching griddle, brioche buns baked in-house.', 'Viande écrasée sur la plaque brûlante, pain brioché maison.', 'Carne aplastada en la plancha ardiente, pan brioche hecho por nosotros.'],
  ['Every day 12–3 pm · 6:30 pm–midnight', 'Tous les jours 12h–15h · 18h30–24h', 'Todos los días 12–15 · 18:30–24 h'],
  [
    sec('burger', 'Burger', 'Doppia carne, pane brioche, patatine incluse', [('Burgers', 'Double patty, brioche bun, fries included'), ('Burgers', 'Double steak, pain brioché, frites incluses'), ('Hamburguesas', 'Doble carne, pan brioche, patatas incluidas')], [
      it('b1', 'Classic Smash', 'Doppio manzo, cheddar, cipolla, pickles, salsa della casa', 11, ['glutine', 'latte', 'uova', 'senape', 'sesamo'], ('Classic Smash', 'Double beef, cheddar, onion, pickles, house sauce'), ('Classic Smash', 'Double bœuf, cheddar, oignon, pickles, sauce maison'), ('Classic Smash', 'Doble ternera, cheddar, cebolla, pepinillos, salsa de la casa'), flags=['consigliato']),
      it('b2', 'Bacon Bomb', 'Doppio manzo, bacon croccante, cheddar, salsa BBQ', 13, ['glutine', 'latte', 'sesamo'], ('Bacon Bomb', 'Double beef, crispy bacon, cheddar, BBQ sauce'), ('Bacon Bomb', 'Double bœuf, bacon croustillant, cheddar, sauce BBQ'), ('Bacon Bomb', 'Doble ternera, bacon crujiente, cheddar, salsa BBQ')),
      it('b3', 'Hot Hot Hot', 'Doppio manzo, jalapeño, pepper jack, maionese al chipotle', 13, ['glutine', 'latte', 'uova', 'sesamo'], ('Hot Hot Hot', 'Double beef, jalapeño, pepper jack, chipotle mayo'), ('Hot Hot Hot', 'Double bœuf, jalapeño, pepper jack, mayonnaise au chipotle'), ('Hot Hot Hot', 'Doble ternera, jalapeño, pepper jack, mayonesa de chipotle'), spicy=True, flags=['novita']),
      it('b4', 'Green Smash', 'Burger di ceci e barbabietola, avocado, insalata', 12, ['glutine', 'sesamo'], ('Green Smash', 'Chickpea and beetroot patty, avocado, lettuce'), ('Green Smash', 'Galette de pois chiches et betterave, avocat, salade'), ('Green Smash', 'Hamburguesa de garbanzos y remolacha, aguacate, lechuga'), diet='vegan'),
    ]),
    sec('fritti', 'Fritti', '', [('Sides', ''), ('Fritures', ''), ('Fritos', '')], [
      it('f1', 'Patatine stick', 'Con sale affumicato', 4, [], ('Fries', 'With smoked salt'), ('Frites', 'Au sel fumé'), ('Patatas fritas', 'Con sal ahumada'), diet='vegan'),
      it('f2', 'Cheese fries', 'Patatine, cheddar fuso, bacon', 7, ['latte'], ('Cheese fries', 'Fries, melted cheddar, bacon'), ('Cheese fries', 'Frites, cheddar fondu, bacon'), ('Cheese fries', 'Patatas, cheddar fundido, bacon')),
      it('f3', 'Alette piccanti', 'Sei pezzi, salsa buffalo', 8, ['latte', 'sedano'], ('Hot wings', 'Six pieces, buffalo sauce'), ('Ailes épicées', 'Six pièces, sauce buffalo'), ('Alitas picantes', 'Seis piezas, salsa buffalo'), spicy=True),
    ]),
    sec('bibite', 'Da bere', '', [('Drinks', ''), ('Boissons', ''), ('Bebidas', '')], [
      it('d1', 'Milkshake', 'Vaniglia, cioccolato o fragola', 6, ['latte'], ('Milkshake', 'Vanilla, chocolate or strawberry'), ('Milkshake', 'Vanille, chocolat ou fraise'), ('Batido', 'Vainilla, chocolate o fresa'), diet='veg'),
      it('d2', 'Birra alla spina', 'Lager, 0,4 l', 5, ['glutine'], ('Draught beer', 'Lager, 0.4 l'), ('Bière pression', 'Lager, 0,4 l'), ('Cerveza de barril', 'Lager, 0,4 l')),
      it('d3', 'Lemonade della casa', 'Limone, zenzero, menta', 4, [], ('House lemonade', 'Lemon, ginger, mint'), ('Limonade maison', 'Citron, gingembre, menthe'), ('Limonada de la casa', 'Limón, jengibre, menta'), diet='vegan'),
    ]),
  ],
  note='Pane **senza glutine** disponibile per tutti i burger (+1,50 €).',
  ntr=['**Gluten-free** bun available for every burger (+€1.50).', 'Pain **sans gluten** disponible pour tous les burgers (+1,50 €).', 'Pan **sin gluten** disponible para todas las hamburguesas (+1,50 €).']))

# ------------------------------------------------------------------ pasticceria
save('pasticceria', venue('caffe-vetrina', 'Caffè Vetrina', 'Firenze', 'Bar e pasticceria', 'Lievitati sfornati ogni mattina, caffè tostato in piccoli lotti.', 'Tutti i giorni 7–20',
  'Borgo degli Albizi 12',
  ['Café and pastry shop', 'Café et pâtisserie', 'Cafetería y pastelería'],
  ['Pastries baked every morning, coffee roasted in small batches.', 'Viennoiseries sorties du four chaque matin, café torréfié en petits lots.', 'Bollería recién horneada cada mañana, café tostado en pequeños lotes.'],
  ['Every day 7 am–8 pm', 'Tous les jours 7h–20h', 'Todos los días 7–20 h'],
  [
    sec('colazione', 'Colazione', 'Dalle 7, finché ce n’è', [('Breakfast', 'From 7 am, while stocks last'), ('Petit-déjeuner', 'Dès 7h, jusqu’à épuisement'), ('Desayuno', 'Desde las 7, hasta agotar existencias')], [
      it('c1', 'Cornetto', 'Vuoto, alla crema o all’albicocca', 1.6, ['glutine', 'uova', 'latte'], ('Cornetto', 'Plain, custard or apricot'), ('Cornetto', 'Nature, à la crème ou à l’abricot'), ('Cornetto', 'Solo, de crema o de albaricoque'), diet='veg'),
      it('c2', 'Bomba alla crema', 'Fritta e zuccherata', 2.2, ['glutine', 'uova', 'latte'], ('Custard doughnut', 'Fried and sugared'), ('Beignet à la crème', 'Frit et sucré'), ('Bomba de crema', 'Frita y azucarada'), diet='veg', flags=['consigliato']),
      it('c3', 'Toast', 'Prosciutto cotto e formaggio', 4, ['glutine', 'latte'], ('Toast', 'Ham and cheese'), ('Toast', 'Jambon et fromage'), ('Tostada', 'Jamón cocido y queso')),
    ], **{'from': 7, 'to': 11}),
    sec('pasticceria', 'Pasticceria', 'Fatta qui dietro, ogni giorno', [('Pastries', 'Made right here, every day'), ('Pâtisserie', 'Faite ici même, chaque jour'), ('Pastelería', 'Hecha aquí mismo, cada día')], [
      it('p1', 'Torta della nonna', 'Frolla, crema, pinoli', 4.5, ['glutine', 'uova', 'latte', 'frutta'], ('Grandma’s tart', 'Shortcrust, custard, pine nuts'), ('Tarte de grand-mère', 'Pâte sablée, crème, pignons'), ('Tarta de la abuela', 'Masa quebrada, crema, piñones'), diet='veg'),
      it('p2', 'Bignè al pistacchio', 'Tre pezzi', 4, ['glutine', 'uova', 'latte', 'frutta'], ('Pistachio cream puffs', 'Three pieces'), ('Choux à la pistache', 'Trois pièces'), ('Profiteroles de pistacho', 'Tres piezas'), diet='veg', flags=['novita']),
      it('p3', 'Crostata di frutta', 'Frutta di stagione, crema leggera', 4.5, ['glutine', 'uova', 'latte'], ('Fruit tart', 'Seasonal fruit, light custard'), ('Tarte aux fruits', 'Fruits de saison, crème légère'), ('Tarta de frutas', 'Fruta de temporada, crema ligera'), diet='veg', flags=['stagione']),
    ]),
    sec('caffe', 'Caffetteria', '', [('Coffee', ''), ('Caféterie', ''), ('Cafetería', '')], [
      it('k1', 'Espresso', 'Miscela della casa o monorigine', 1.3, [], ('Espresso', 'House blend or single origin'), ('Espresso', 'Mélange maison ou pure origine'), ('Espresso', 'Mezcla de la casa u origen único')),
      it('k2', 'Cappuccino', 'Anche con latte vegetale', 1.8, ['latte'], ('Cappuccino', 'Plant milk also available'), ('Cappuccino', 'Aussi au lait végétal'), ('Capuchino', 'También con bebida vegetal')),
      it('k3', 'Cioccolata calda', 'Densa, con panna a parte', 3.5, ['latte'], ('Hot chocolate', 'Thick, cream on the side'), ('Chocolat chaud', 'Épais, chantilly à part'), ('Chocolate caliente', 'Espeso, nata aparte'), diet='veg'),
    ]),
    sec('aperitivo', 'Aperitivo', 'Dalle 18', [('Aperitivo', 'From 6 pm'), ('Apéritif', 'Dès 18h'), ('Aperitivo', 'Desde las 18')], [
      it('a1', 'Spritz', 'Con stuzzichini', 6, ['solfiti'], ('Spritz', 'With nibbles'), ('Spritz', 'Avec amuse-bouches'), ('Spritz', 'Con aperitivos')),
      it('a2', 'Calice di vino', 'Bianco o rosso toscano', 5, ['solfiti'], ('Glass of wine', 'Tuscan white or red'), ('Verre de vin', 'Blanc ou rouge de Toscane'), ('Copa de vino', 'Blanco o tinto toscano')),
    ], **{'from': 18, 'to': 20}),
  ]))
# ================================================================== menu dei modelli ridisegnati (dicembre 2026)
# ogni modello ha il suo locale, diverso dai modelli dello stesso tipo

# ------------------------------------------------------------------ caffè (mdc-004 «Linea»)
save('caffe', venue('caffe-centrale', 'Caffè Centrale', 'Milano', 'Bar e caffetteria', 'Dal primo espresso all’ultimo aperitivo, sotto la galleria.', 'Lun–Sab 7–21',
  'Galleria del Corso 2',
  ['Café and coffee bar', 'Bar et café', 'Bar y cafetería'],
  ['From the first espresso to the last aperitivo, under the arcade.', 'Du premier espresso au dernier apéritif, sous la galerie.', 'Del primer espresso al último aperitivo, bajo la galería.'],
  ['Mon–Sat 7 am–9 pm', 'Lun–sam 7h–21h', 'Lun–sáb 7–21 h'],
  [
    sec('caffe', 'Caffetteria', 'Miscela 80% arabica, tostata a Milano', [('Coffee', '80% arabica blend, roasted in Milan'), ('Cafés', 'Mélange 80 % arabica, torréfié à Milan'), ('Cafetería', 'Mezcla 80% arábica, tostada en Milán')], [
      it('c1', 'Espresso', 'Al banco o al tavolo', 1.3, [], ('Espresso', 'At the bar or at the table'), ('Espresso', 'Au comptoir ou à table'), ('Espresso', 'En barra o en mesa')),
      it('c2', 'Cappuccino', 'Latte intero o di avena', 1.8, ['latte'], ('Cappuccino', 'Whole or oat milk'), ('Cappuccino', 'Lait entier ou d’avoine'), ('Capuchino', 'Leche entera o de avena'), flags=['consigliato']),
      it('c3', 'Marocchino', 'Espresso, cacao, schiuma di latte', 2, ['latte'], ('Marocchino', 'Espresso, cocoa, milk foam'), ('Marocchino', 'Espresso, cacao, mousse de lait'), ('Marocchino', 'Espresso, cacao, espuma de leche')),
      it('c4', 'Cold brew', 'Infuso a freddo 18 ore', 3.5, [], ('Cold brew', 'Steeped cold for 18 hours'), ('Cold brew', 'Infusé à froid 18 heures'), ('Cold brew', 'Infusionado en frío 18 horas'), flags=['novita']),
    ], **{'from': 7, 'to': 21}),
    sec('banco', 'Dal banco', 'Brioche sfornate ogni mattina', [('From the counter', 'Pastries baked every morning'), ('Au comptoir', 'Viennoiseries cuites chaque matin'), ('Del mostrador', 'Bollería recién horneada cada mañana')], [
      it('b1', 'Brioche vuota', 'Burro e lievito madre', 1.3, ['glutine', 'latte', 'uova'], ('Plain brioche', 'Butter and sourdough'), ('Brioche nature', 'Beurre et levain'), ('Brioche sola', 'Mantequilla y masa madre'), diet='veg'),
      it('b2', 'Toast', 'Prosciutto cotto e fontina', 4.5, ['glutine', 'latte'], ('Toastie', 'Ham and fontina'), ('Croque', 'Jambon et fontina'), ('Sándwich tostado', 'Jamón cocido y fontina')),
      it('b3', 'Spremuta', 'Arance di Sicilia', 4, [], ('Fresh orange juice', 'Sicilian oranges'), ('Jus d’orange pressé', 'Oranges de Sicile'), ('Zumo natural', 'Naranjas de Sicilia'), flags=['stagione']),
    ], **{'from': 7, 'to': 12}),
    sec('aperitivo', 'Aperitivo', 'Con stuzzichini, dalle 18', [('Aperitivo', 'With nibbles, from 6 pm'), ('Apéritif', 'Avec amuse-bouches, dès 18h'), ('Aperitivo', 'Con picoteo, desde las 18')], [
      it('a1', 'Negroni sbagliato', 'Campari, vermouth rosso, spumante', 9, ['solfiti'], ('Negroni sbagliato', 'Campari, red vermouth, sparkling wine'), ('Negroni sbagliato', 'Campari, vermouth rouge, mousseux'), ('Negroni sbagliato', 'Campari, vermut rojo, espumoso'), flags=['consigliato']),
      it('a2', 'Spritz', 'Aperitivo, prosecco, soda', 8, ['solfiti'], ('Spritz', 'Aperitivo, prosecco, soda'), ('Spritz', 'Apéritif, prosecco, soda'), ('Spritz', 'Aperitivo, prosecco, soda')),
      it('a3', 'Analcolico al bergamotto', 'Bergamotto, tonica, rosmarino', 6, [], ('Bergamot soft drink', 'Bergamot, tonic, rosemary'), ('Sans alcool à la bergamote', 'Bergamote, tonic, romarin'), ('Sin alcohol de bergamota', 'Bergamota, tónica, romero')),
    ], **{'from': 18, 'to': 21}),
  ]))

# ------------------------------------------------------------------ griglia (mdc-014 «Brace»)
save('griglia', venue('fuoco-e-brace', 'Fuoco & Brace', 'Firenze', 'Carne alla brace', 'Tagli frollati da noi e cotti sulla brace di quercia.', 'Mar–Dom 19–23',
  'Via dei Macci 14',
  ['Wood-fire grill', 'Viandes à la braise', 'Carne a la brasa'],
  ['Cuts we dry-age ourselves, cooked over oak embers.', 'Pièces maturées par nos soins, cuites sur la braise de chêne.', 'Cortes madurados por nosotros y asados sobre brasas de roble.'],
  ['Tue–Sun 7–11 pm', 'Mar–dim 19h–23h', 'Mar–dom 19–23 h'],
  [
    sec('tagli', 'Tagli alla brace', 'Prezzo all’etto, minimo 3 etti', [('Grilled cuts', 'Price per 100 g, min. 300 g'), ('Pièces à la braise', 'Prix aux 100 g, minimum 300 g'), ('Cortes a la brasa', 'Precio por 100 g, mínimo 300 g')], [
      it('t1', 'Fiorentina di Chianina', 'Frollata 30 giorni, all’etto', 6.5, [], ('Chianina T-bone', 'Dry-aged 30 days, per 100 g'), ('Côte florentine de Chianina', 'Maturée 30 jours, aux 100 g'), ('Chuletón de Chianina', 'Madurado 30 días, por 100 g'), flags=['consigliato']),
      it('t2', 'Costata di Scottona', 'Frollata 21 giorni, all’etto', 5.5, [], ('Scottona rib steak', 'Dry-aged 21 days, per 100 g'), ('Entrecôte de génisse', 'Maturée 21 jours, aux 100 g'), ('Chuleta de ternera', 'Madurada 21 días, por 100 g')),
      it('t3', 'Tagliata di manzo', 'Rucola, grana, aceto balsamico', 22, ['latte', 'solfiti'], ('Sliced beef steak', 'Rocket, grana cheese, balsamic vinegar'), ('Bœuf tranché', 'Roquette, grana, vinaigre balsamique'), ('Tagliata de ternera', 'Rúcula, grana, vinagre balsámico')),
      it('t4', 'Salsiccia di cinta', 'Cinta senese, finocchietto', 14, [], ('Cinta sausage', 'Cinta senese pork, wild fennel'), ('Saucisse de cinta', 'Porc cinta senese, fenouil sauvage'), ('Salchicha de cinta', 'Cerdo cinta senese, hinojo silvestre'), spicy=True),
    ]),
    sec('contorni', 'Contorni', 'Dalla stessa brace', [('Sides', 'From the same embers'), ('Accompagnements', 'De la même braise'), ('Guarniciones', 'De la misma brasa')], [
      it('c1', 'Patate sotto la cenere', 'Burro alle erbe', 6, ['latte'], ('Ember-baked potatoes', 'Herb butter'), ('Pommes de terre sous la cendre', 'Beurre aux herbes'), ('Patatas bajo la ceniza', 'Mantequilla a las hierbas'), diet='veg'),
      it('c2', 'Fagioli all’uccelletto', 'Salvia e pomodoro', 6, [], ('Beans all’uccelletto', 'Sage and tomato'), ('Haricots all’uccelletto', 'Sauge et tomate'), ('Alubias all’uccelletto', 'Salvia y tomate'), diet='vegan'),
      it('c3', 'Cicoria ripassata', 'Aglio e peperoncino', 6, [], ('Sautéed chicory', 'Garlic and chilli'), ('Chicorée sautée', 'Ail et piment'), ('Achicoria salteada', 'Ajo y guindilla'), diet='vegan', spicy=True),
    ]),
    sec('vini', 'Vini rossi', 'Al calice', [('Red wines', 'By the glass'), ('Vins rouges', 'Au verre'), ('Vinos tintos', 'Por copa')], [
      it('v1', 'Chianti Classico', 'Calice 7 € · Bottiglia 28 €', 7, ['solfiti'], ('Chianti Classico', 'Glass €7 · Bottle €28'), ('Chianti Classico', 'Verre 7 € · Bouteille 28 €'), ('Chianti Classico', 'Copa 7 € · Botella 28 €')),
      it('v2', 'Brunello di Montalcino', 'Calice 14 € · Bottiglia 70 €', 14, ['solfiti'], ('Brunello di Montalcino', 'Glass €14 · Bottle €70'), ('Brunello di Montalcino', 'Verre 14 € · Bouteille 70 €'), ('Brunello di Montalcino', 'Copa 14 € · Botella 70 €'), flags=['consigliato']),
    ]),
  ],
  note='Le carni sono pesate crude, prima della cottura. Cottura consigliata: **al sangue**.',
  ntr=['Meat is weighed raw, before cooking. Recommended: **rare**.', 'Les viandes sont pesées crues, avant cuisson. Cuisson conseillée : **saignante**.', 'La carne se pesa en crudo, antes de cocinarla. Punto recomendado: **poco hecha**.']))

# ------------------------------------------------------------------ cucina contemporanea (mdc-016 «Aura»)
save('contemporaneo', venue('aura', 'Aura', 'Bologna', 'Cucina contemporanea', 'Tre stagioni nell’orto, una sola cucina.', 'Mer–Dom 19:30–23',
  'Via Santo Stefano 31',
  ['Contemporary cuisine', 'Cuisine contemporaine', 'Cocina contemporánea'],
  ['Three seasons in the garden, one kitchen.', 'Trois saisons au potager, une seule cuisine.', 'Tres estaciones en el huerto, una sola cocina.'],
  ['Wed–Sun 7:30–11 pm', 'Mer–dim 19h30–23h', 'Mié–dom 19:30–23 h'],
  [
    sec('orto', 'Orto', 'Verdure di Casalecchio', [('Garden', 'Vegetables from Casalecchio'), ('Potager', 'Légumes de Casalecchio'), ('Huerto', 'Verduras de Casalecchio')], [
      it('o1', 'Barbabietola', 'Cotta nel sale, kefir, nocciole', 14, ['latte', 'frutta'], ('Beetroot', 'Salt-baked, kefir, hazelnuts'), ('Betterave', 'Cuite en croûte de sel, kéfir, noisettes'), ('Remolacha', 'A la sal, kéfir, avellanas'), diet='veg', flags=['consigliato']),
      it('o2', 'Sedano rapa', 'Arrosto, burro nocciola, tartufo nero', 18, ['latte', 'sedano'], ('Celeriac', 'Roasted, brown butter, black truffle'), ('Céleri-rave', 'Rôti, beurre noisette, truffe noire'), ('Apionabo', 'Asado, mantequilla tostada, trufa negra'), diet='veg'),
      it('o3', 'Cavolo nero', 'Crudo e fermentato, olio al fumo', 12, [], ('Black kale', 'Raw and fermented, smoked oil'), ('Chou noir', 'Cru et fermenté, huile fumée'), ('Col negra', 'Cruda y fermentada, aceite ahumado'), diet='vegan', flags=['stagione']),
    ]),
    sec('pasta', 'Pasta', 'Tirata a mano ogni mattina', [('Pasta', 'Rolled by hand every morning'), ('Pâtes', 'Abaissées à la main chaque matin'), ('Pasta', 'Estirada a mano cada mañana')], [
      it('p1', 'Tortelli di zucca', 'Burro, salvia, amaretto', 16, ['glutine', 'uova', 'latte', 'frutta'], ('Pumpkin tortelli', 'Butter, sage, amaretto biscuit'), ('Tortelli à la courge', 'Beurre, sauge, amaretto'), ('Tortelli de calabaza', 'Mantequilla, salvia, amaretto'), diet='veg'),
      it('p2', 'Tagliolini', 'Ragù bianco di cortile, limone', 18, ['glutine', 'uova', 'sedano'], ('Tagliolini', 'White poultry ragù, lemon'), ('Tagliolini', 'Ragoût blanc de volaille, citron'), ('Tagliolini', 'Ragú blanco de corral, limón')),
    ]),
    sec('fuoco', 'Fuoco', 'Carne e pesce', [('Fire', 'Meat and fish'), ('Feu', 'Viande et poisson'), ('Fuego', 'Carne y pescado')], [
      it('f1', 'Piccione', 'Rapa, mirtilli, jus al ginepro', 28, ['solfiti'], ('Pigeon', 'Turnip, blueberries, juniper jus'), ('Pigeon', 'Navet, myrtilles, jus au genièvre'), ('Pichón', 'Nabo, arándanos, jugo de enebro')),
      it('f2', 'Rombo', 'Cavolfiore, capperi, burro al vino', 26, ['pesce', 'latte', 'solfiti'], ('Turbot', 'Cauliflower, capers, wine butter'), ('Turbot', 'Chou-fleur, câpres, beurre au vin'), ('Rodaballo', 'Coliflor, alcaparras, mantequilla al vino')),
    ]),
  ]))

# ------------------------------------------------------------------ trattoria toscana (mdc-017 «Il Focolare»)
save('trattoria', venue('il-focolare', 'Il Focolare', 'Arezzo', 'Trattoria di famiglia', 'Le ricette della nonna Lina, scritte sul quaderno.', 'Gio–Mar 12–14:30 · 19–22',
  'Via della Fonte 7',
  ['Family trattoria', 'Trattoria familiale', 'Trattoria familiar'],
  ['Grandma Lina’s recipes, written in her notebook.', 'Les recettes de mamie Lina, écrites dans son cahier.', 'Las recetas de la abuela Lina, escritas en su cuaderno.'],
  ['Thu–Tue 12–2:30 pm · 7–10 pm', 'Jeu–mar 12h–14h30 · 19h–22h', 'Jue–mar 12–14:30 · 19–22 h'],
  [
    sec('primi', 'Primi', 'Come li faceva lei', [('First courses', 'The way she made them'), ('Primi', 'Comme elle les faisait'), ('Primeros', 'Como los hacía ella')], [
      it('p1', 'Pici all’aglione', 'Pomodoro, aglione della Valdichiana', 11, ['glutine'], ('Pici all’aglione', 'Tomato, Valdichiana giant garlic'), ('Pici all’aglione', 'Tomate, ail géant du Valdichiana'), ('Pici all’aglione', 'Tomate, ajo gigante de la Valdichiana'), diet='vegan', flags=['consigliato']),
      it('p2', 'Ribollita', 'Pane, cavolo nero, fagioli', 10, ['glutine', 'sedano'], ('Ribollita', 'Bread, black kale, beans'), ('Ribollita', 'Pain, chou noir, haricots'), ('Ribollita', 'Pan, col negra, alubias'), diet='vegan', flags=['stagione']),
      it('p3', 'Pappardelle al cinghiale', 'Sugo cotto quattro ore', 13, ['glutine', 'uova', 'sedano', 'solfiti'], ('Pappardelle with wild boar', 'Sauce cooked for four hours'), ('Pappardelle au sanglier', 'Sauce mijotée quatre heures'), ('Pappardelle de jabalí', 'Salsa cocinada cuatro horas')),
    ]),
    sec('secondi', 'Secondi', 'Dal camino', [('Main courses', 'From the fireplace'), ('Plats', 'De la cheminée'), ('Segundos', 'De la chimenea')], [
      it('s1', 'Peposo', 'Manzo al vino rosso e pepe nero', 16, ['solfiti'], ('Peposo', 'Beef in red wine and black pepper'), ('Peposo', 'Bœuf au vin rouge et poivre noir'), ('Peposo', 'Ternera al vino tinto y pimienta negra'), spicy=True),
      it('s2', 'Coniglio in porchetta', 'Finocchietto e lardo', 15, [], ('Rabbit in porchetta', 'Wild fennel and lard'), ('Lapin en porchetta', 'Fenouil sauvage et lard'), ('Conejo en porchetta', 'Hinojo silvestre y tocino')),
    ]),
    sec('dolci', 'Dolci', '', [('Desserts', ''), ('Desserts', ''), ('Postres', '')], [
      it('d1', 'Cantucci e vin santo', 'Mandorle, vin santo del Chianti', 7, ['glutine', 'uova', 'frutta', 'solfiti'], ('Cantucci and vin santo', 'Almonds, Chianti vin santo'), ('Cantucci et vin santo', 'Amandes, vin santo du Chianti'), ('Cantucci y vin santo', 'Almendras, vin santo del Chianti')),
      it('d2', 'Zuppa inglese', 'Alchermes, crema, cioccolato', 6, ['glutine', 'uova', 'latte'], ('Zuppa inglese', 'Alchermes, custard, chocolate'), ('Zuppa inglese', 'Alchermes, crème, chocolat'), ('Zuppa inglese', 'Alchermes, crema, chocolate'), diet='veg'),
    ]),
  ],
  note='Coperto 2 €. Il pane è **fatto in casa**, senza sale come vuole la tradizione toscana.',
  ntr=['Cover charge €2. Our bread is **home-made**, without salt as Tuscan tradition wants.', 'Couvert 2 €. Le pain est **fait maison**, sans sel comme le veut la tradition toscane.', 'Cubierto 2 €. El pan es **casero**, sin sal como manda la tradición toscana.']))

# ------------------------------------------------------------------ pizza fritta (mdc-018 «Vesuvio»)
save('friggitoria', venue('vesuvio', 'Vesuvio', 'Napoli', 'Pizza fritta e friggitoria', 'Fritta come al Pallonetto, mangiata a portafoglio.', 'Tutti i giorni 12–24',
  'Via Toledo 205',
  ['Fried pizza and street food', 'Pizza frite et friture', 'Pizza frita y freiduría'],
  ['Fried like in the Pallonetto, eaten folded.', 'Frite comme au Pallonetto, à manger pliée.', 'Frita como en el Pallonetto, para comer doblada.'],
  ['Every day noon–midnight', 'Tous les jours 12h–24h', 'Todos los días 12–24 h'],
  [
    sec('fritte', 'Pizze fritte', 'Impasto di 24 ore, fritte al momento', [('Fried pizzas', '24-hour dough, fried to order'), ('Pizzas frites', 'Pâte de 24 heures, frites minute'), ('Pizzas fritas', 'Masa de 24 horas, fritas al momento')], [
      it('f1', 'Montanara', 'Pomodoro, parmigiano, basilico', 6, ['glutine', 'latte'], ('Montanara', 'Tomato, parmesan, basil'), ('Montanara', 'Tomate, parmesan, basilic'), ('Montanara', 'Tomate, parmesano, albahaca'), diet='veg', flags=['consigliato']),
      it('f2', 'Ripieno classico', 'Ricotta, cicoli, provola, pepe', 7, ['glutine', 'latte'], ('Classic filled', 'Ricotta, pork cracklings, provola, pepper'), ('Fourrée classique', 'Ricotta, grattons, provola, poivre'), ('Rellena clásica', 'Ricotta, chicharrones, provola, pimienta')),
      it('f3', 'Scarola', 'Scarola, olive, capperi, uvetta', 7, ['glutine'], ('Escarole', 'Escarole, olives, capers, raisins'), ('Scarole', 'Scarole, olives, câpres, raisins secs'), ('Escarola', 'Escarola, aceitunas, alcaparras, pasas'), diet='vegan'),
    ]),
    sec('cuoppo', 'Il cuoppo', 'Il cono di carta del fritto napoletano', [('The cuoppo', 'Neapolitan fried food in a paper cone'), ('Le cuoppo', 'Le cornet en papier de la friture napolitaine'), ('El cuoppo', 'El cucurucho de papel de la fritura napolitana')], [
      it('c1', 'Cuoppo di terra', 'Crocchè, arancini, zeppoline, frittatina', 8, ['glutine', 'latte', 'uova'], ('Land cuoppo', 'Croquettes, arancini, dough balls, pasta frittata'), ('Cuoppo de la terre', 'Croquettes, arancini, beignets, frittatina'), ('Cuoppo de tierra', 'Croquetas, arancini, buñuelos, frittatina'), flags=['consigliato']),
      it('c2', 'Cuoppo di mare', 'Alici, calamari, gamberi', 12, ['glutine', 'pesce', 'molluschi', 'crostacei'], ('Sea cuoppo', 'Anchovies, squid, prawns'), ('Cuoppo de la mer', 'Anchois, calamars, crevettes'), ('Cuoppo de mar', 'Boquerones, calamares, gambas')),
      it('c3', 'Frittatina di pasta', 'Bucatini, besciamella, piselli', 4, ['glutine', 'latte', 'uova'], ('Pasta frittata', 'Bucatini, béchamel, peas'), ('Frittatina de pâtes', 'Bucatini, béchamel, petits pois'), ('Frittatina de pasta', 'Bucatini, bechamel, guisantes')),
    ]),
    sec('bibite', 'Da bere', '', [('Drinks', ''), ('Boissons', ''), ('Bebidas', '')], [
      it('b1', 'Birra Peroni', 'Bottiglia 0,33 l', 3, ['glutine'], ('Peroni beer', 'Bottle 0.33 l'), ('Bière Peroni', 'Bouteille 0,33 l'), ('Cerveza Peroni', 'Botella 0,33 l')),
      it('b2', 'Limonata', 'Limoni di Sorrento', 3.5, [], ('Lemonade', 'Sorrento lemons'), ('Citronnade', 'Citrons de Sorrente'), ('Limonada', 'Limones de Sorrento')),
    ]),
  ]))

# ------------------------------------------------------------------ chiosco al mare (mdc-019 «La Piadaia»)
save('chiosco', venue('la-piadaia', 'La Piadaia', 'Cesenatico', 'Chiosco di piadine sul mare', 'Piadina, ombrellone e un tuffo prima del caffè.', 'Mag–Set 10–1',
  'Lungomare Carducci, bagno 41',
  ['Beach piadina kiosk', 'Kiosque à piadine sur la plage', 'Quiosco de piadinas en la playa'],
  ['Piadina, a beach umbrella and a swim before coffee.', 'Piadina, parasol et une baignade avant le café.', 'Piadina, sombrilla y un baño antes del café.'],
  ['May–Sep 10 am–1 am', 'Mai–sept 10h–1h', 'May–sep 10–1 h'],
  [
    sec('piadine', 'Piadine', 'Cotte sul testo davanti a te', [('Piadinas', 'Cooked on the griddle in front of you'), ('Piadine', 'Cuites sur le testo devant vous'), ('Piadinas', 'Cocidas en el testo delante de ti')], [
      it('p1', 'Bagnina', 'Squacquerone, rucola, pomodorini', 7, ['glutine', 'latte'], ('Lifeguard', 'Squacquerone cheese, rocket, cherry tomatoes'), ('Maître-nageuse', 'Squacquerone, roquette, tomates cerises'), ('Socorrista', 'Squacquerone, rúcula, tomatitos'), diet='veg', flags=['consigliato']),
      it('p2', 'Pescatora', 'Sardoncini alla griglia, cipolla, radicchio', 9, ['glutine', 'pesce'], ('Fisherwoman', 'Grilled sardines, onion, radicchio'), ('Pêcheuse', 'Sardines grillées, oignon, trévise'), ('Pescadora', 'Sardinas a la parrilla, cebolla, radicchio')),
      it('p3', 'Mora', 'Mora romagnola, scalogno, fichi', 9, ['glutine'], ('Mora', 'Mora romagnola ham, shallot, figs'), ('Mora', 'Jambon de mora romagnola, échalote, figues'), ('Mora', 'Jamón de mora romagnola, chalota, higos'), flags=['stagione']),
    ]),
    sec('freddo', 'Freschi', 'Dal frigo del chiosco', [('Cold', 'From the kiosk fridge'), ('Frais', 'Du frigo du kiosque'), ('Frescos', 'De la nevera del quiosco')], [
      it('f1', 'Granita al limone', 'Limoni di Siracusa', 3.5, [], ('Lemon granita', 'Syracuse lemons'), ('Granité au citron', 'Citrons de Syracuse'), ('Granizado de limón', 'Limones de Siracusa'), diet='vegan'),
      it('f2', 'Anguria a fette', 'Due fette', 3, [], ('Watermelon slices', 'Two slices'), ('Tranches de pastèque', 'Deux tranches'), ('Sandía en rodajas', 'Dos rodajas'), diet='vegan'),
      it('f3', 'Sangiovese fresco', 'Calice', 4.5, ['solfiti'], ('Chilled Sangiovese', 'Glass'), ('Sangiovese frais', 'Verre'), ('Sangiovese fresco', 'Copa')),
    ]),
  ]))

# ------------------------------------------------------------------ caffè storico (mdc-020 «Zucchero Velo»)
save('caffe-storico', venue('zucchero-velo', 'Zucchero Velo', 'Torino', 'Caffè storico dal 1903', 'Cioccolata in tazza, specchi dorati e torte di casa.', 'Tutti i giorni 8–20',
  'Piazza Carignano 4',
  ['Historic café since 1903', 'Café historique depuis 1903', 'Café histórico desde 1903'],
  ['Hot chocolate, gilded mirrors and home-made cakes.', 'Chocolat chaud, miroirs dorés et gâteaux maison.', 'Chocolate a la taza, espejos dorados y tartas caseras.'],
  ['Every day 8 am–8 pm', 'Tous les jours 8h–20h', 'Todos los días 8–20 h'],
  [
    sec('tazza', 'In tazza', 'La specialità del caffè', [('In the cup', 'The café’s speciality'), ('En tasse', 'La spécialité du café'), ('En taza', 'La especialidad del café')], [
      it('t1', 'Bicerin', 'Caffè, cioccolato e crema di latte', 6, ['latte'], ('Bicerin', 'Coffee, chocolate and cream'), ('Bicerin', 'Café, chocolat et crème de lait'), ('Bicerin', 'Café, chocolate y crema de leche'), flags=['consigliato']),
      it('t2', 'Cioccolata calda', 'Fondente 70%, panna a parte', 5.5, ['latte'], ('Hot chocolate', '70% dark, cream on the side'), ('Chocolat chaud', 'Noir 70 %, chantilly à part'), ('Chocolate caliente', 'Negro 70%, nata aparte')),
      it('t3', 'Tè del pomeriggio', 'Miscela della casa, limone o latte', 4.5, [], ('Afternoon tea', 'House blend, lemon or milk'), ('Thé de l’après-midi', 'Mélange maison, citron ou lait'), ('Té de la tarde', 'Mezcla de la casa, limón o leche')),
    ]),
    sec('torte', 'Torte', 'Una fetta', [('Cakes', 'A slice'), ('Gâteaux', 'Une part'), ('Tartas', 'Una porción')], [
      it('d1', 'Torta gianduia', 'Nocciole del Piemonte e cacao', 5.5, ['glutine', 'uova', 'latte', 'frutta'], ('Gianduia cake', 'Piedmont hazelnuts and cocoa'), ('Gâteau gianduja', 'Noisettes du Piémont et cacao'), ('Tarta gianduia', 'Avellanas del Piamonte y cacao'), diet='veg', flags=['consigliato']),
      it('d2', 'Sacher', 'Albicocca e glassa al cioccolato', 5.5, ['glutine', 'uova', 'latte'], ('Sacher', 'Apricot and chocolate glaze'), ('Sacher', 'Abricot et glaçage au chocolat'), ('Sacher', 'Albaricoque y glaseado de chocolate'), diet='veg'),
      it('d3', 'Bonet', 'Amaretti, cacao, caramello', 5, ['uova', 'latte', 'frutta', 'glutine'], ('Bonet', 'Amaretti, cocoa, caramel'), ('Bonet', 'Amaretti, cacao, caramel'), ('Bonet', 'Amaretti, cacao, caramelo'), diet='veg'),
    ]),
    sec('salato', 'Salato', 'Fino alle 15', [('Savoury', 'Until 3 pm'), ('Salé', 'Jusqu’à 15h'), ('Salado', 'Hasta las 15')], [
      it('s1', 'Tramezzino', 'Tonno, uovo e capperi', 4, ['glutine', 'pesce', 'uova'], ('Tramezzino', 'Tuna, egg and capers'), ('Tramezzino', 'Thon, œuf et câpres'), ('Tramezzino', 'Atún, huevo y alcaparras')),
      it('s2', 'Vitello tonnato', 'Salsa tonnata alla piemontese', 12, ['pesce', 'uova'], ('Vitello tonnato', 'Piedmont-style tuna sauce'), ('Vitello tonnato', 'Sauce au thon à la piémontaise'), ('Vitello tonnato', 'Salsa de atún al estilo piamontés')),
    ]),
  ]))

# ------------------------------------------------------------------ birrificio (mdc-021 «The Copper Fox»)
save('birrificio', venue('copper-fox', 'The Copper Fox', 'Milano', 'Birrificio artigianale', 'Le nostre birre, dal tino al bicchiere in dieci metri.', 'Mar–Dom 17–1',
  'Via Tortona 33',
  ['Craft brewery', 'Brasserie artisanale', 'Cervecería artesanal'],
  ['Our beers, from the tank to your glass in ten metres.', 'Nos bières, de la cuve au verre en dix mètres.', 'Nuestras cervezas, del tanque al vaso en diez metros.'],
  ['Tue–Sun 5 pm–1 am', 'Mar–dim 17h–1h', 'Mar–dom 17–1 h'],
  [
    sec('nostre', 'Le nostre birre', 'Prodotte qui · 0,4 l', [('Our beers', 'Brewed here · 0.4 l'), ('Nos bières', 'Brassées ici · 0,4 l'), ('Nuestras cervezas', 'Elaboradas aquí · 0,4 l')], [
      it('b1', 'Copper Ale', 'Amber ale · 5,4% · amaro medio', 6, ['glutine'], ('Copper Ale', 'Amber ale · 5.4% · medium bitter'), ('Copper Ale', 'Amber ale · 5,4 % · amertume moyenne'), ('Copper Ale', 'Amber ale · 5,4% · amargor medio'), flags=['consigliato']),
      it('b2', 'Fox Weiss', 'Weizen · 5% · banana e chiodi di garofano', 6, ['glutine'], ('Fox Weiss', 'Weizen · 5% · banana and clove'), ('Fox Weiss', 'Weizen · 5 % · banane et clou de girofle'), ('Fox Weiss', 'Weizen · 5% · plátano y clavo')),
      it('b3', 'Navigli IPA', 'West coast IPA · 6,8% · molto amara', 7, ['glutine'], ('Navigli IPA', 'West coast IPA · 6.8% · very bitter'), ('Navigli IPA', 'West coast IPA · 6,8 % · très amère'), ('Navigli IPA', 'West coast IPA · 6,8% · muy amarga'), flags=['novita']),
      it('b4', 'Ruggine', 'Porter affumicata · 6,2%', 6.5, ['glutine'], ('Ruggine', 'Smoked porter · 6.2%'), ('Ruggine', 'Porter fumée · 6,2 %'), ('Ruggine', 'Porter ahumada · 6,2%')),
    ]),
    sec('assaggi', 'Da mangiare con la birra', '', [('Food to go with beer', ''), ('À manger avec la bière', ''), ('Para comer con la cerveza', '')], [
      it('m1', 'Pretzel', 'Senape alla birra', 4, ['glutine', 'senape'], ('Pretzel', 'Beer mustard'), ('Bretzel', 'Moutarde à la bière'), ('Pretzel', 'Mostaza a la cerveza'), diet='vegan'),
      it('m2', 'Tagliere del birrificio', 'Salumi, formaggi, giardiniera', 16, ['latte', 'solfiti'], ('Brewery board', 'Cured meats, cheeses, pickled vegetables'), ('Planche de la brasserie', 'Charcuterie, fromages, légumes au vinaigre'), ('Tabla de la cervecería', 'Embutidos, quesos, encurtidos'), flags=['consigliato']),
      it('m3', 'Stinco alla birra', 'Patate al forno', 18, ['glutine', 'sedano'], ('Beer-braised pork shank', 'Roast potatoes'), ('Jarret à la bière', 'Pommes de terre au four'), ('Codillo a la cerveza', 'Patatas al horno')),
    ]),
  ],
  note='Visita al birrificio ogni sabato alle 17, con **degustazione** di quattro birre.',
  ntr=['Brewery tour every Saturday at 5 pm, with a **tasting** of four beers.', 'Visite de la brasserie chaque samedi à 17h, avec **dégustation** de quatre bières.', 'Visita a la cervecería cada sábado a las 17, con **cata** de cuatro cervezas.']))

# ------------------------------------------------------------------ izakaya (mdc-015 «Sakura»)
save('izakaya', venue('sakura', 'Sakura', 'Milano', 'Sushi e izakaya', 'Sushi, ramen e gyoza come in una sera a Shibuya.', 'Mar–Dom 18:30–24',
  'Via Paolo Sarpi 22',
  ['Sushi and izakaya', 'Sushi et izakaya', 'Sushi e izakaya'],
  ['Sushi, ramen and gyoza like a night out in Shibuya.', 'Sushi, ramen et gyoza comme un soir à Shibuya.', 'Sushi, ramen y gyozas como una noche en Shibuya.'],
  ['Tue–Sun 6:30 pm–midnight', 'Mar–dim 18h30–24h', 'Mar–dom 18:30–24 h'],
  [
    sec('sushi', 'Sushi', 'Tagliato al banco', [('Sushi', 'Cut at the counter'), ('Sushi', 'Découpé au comptoir'), ('Sushi', 'Cortado en la barra')], [
      it('s1', 'Nigiri di salmone', 'Due pezzi, salmone scottato', 5, ['pesce'], ('Salmon nigiri', 'Two pieces, seared salmon'), ('Nigiri au saumon', 'Deux pièces, saumon snacké'), ('Nigiri de salmón', 'Dos piezas, salmón marcado'), flags=['consigliato']),
      it('s2', 'Dragon roll', 'Tempura di gambero, avocado, salsa teriyaki', 14, ['crostacei', 'glutine', 'soia', 'sesamo', 'uova'], ('Dragon roll', 'Prawn tempura, avocado, teriyaki sauce'), ('Dragon roll', 'Tempura de crevette, avocat, sauce teriyaki'), ('Dragon roll', 'Tempura de gamba, aguacate, salsa teriyaki')),
      it('s3', 'Hosomaki di cetriolo', 'Sei pezzi', 4, ['sesamo'], ('Cucumber hosomaki', 'Six pieces'), ('Hosomaki au concombre', 'Six pièces'), ('Hosomaki de pepino', 'Seis piezas'), diet='vegan'),
    ]),
    sec('ramen', 'Ramen', 'Brodo cotto 12 ore', [('Ramen', 'Broth simmered for 12 hours'), ('Ramen', 'Bouillon mijoté 12 heures'), ('Ramen', 'Caldo cocinado 12 horas')], [
      it('r1', 'Tonkotsu', 'Maiale, uovo marinato, cipollotto', 15, ['glutine', 'uova', 'soia', 'sesamo'], ('Tonkotsu', 'Pork, marinated egg, spring onion'), ('Tonkotsu', 'Porc, œuf mariné, cébette'), ('Tonkotsu', 'Cerdo, huevo marinado, cebolleta'), flags=['consigliato']),
      it('r2', 'Miso piccante', 'Tofu, mais, olio al peperoncino', 14, ['glutine', 'soia', 'sesamo'], ('Spicy miso', 'Tofu, corn, chilli oil'), ('Miso épicé', 'Tofu, maïs, huile pimentée'), ('Miso picante', 'Tofu, maíz, aceite de guindilla'), diet='vegan', spicy=True),
    ]),
    sec('izakaya', 'Izakaya', 'Da dividere', [('Izakaya', 'To share'), ('Izakaya', 'À partager'), ('Izakaya', 'Para compartir')], [
      it('i1', 'Gyoza', 'Cinque ravioli di maiale alla piastra', 7, ['glutine', 'soia', 'sesamo'], ('Gyoza', 'Five pan-fried pork dumplings'), ('Gyoza', 'Cinq raviolis de porc grillés'), ('Gyozas', 'Cinco empanadillas de cerdo a la plancha')),
      it('i2', 'Edamame', 'Sale grosso', 4.5, ['soia'], ('Edamame', 'Coarse salt'), ('Edamame', 'Gros sel'), ('Edamame', 'Sal gruesa'), diet='vegan'),
      it('i3', 'Karaage', 'Pollo fritto, maionese al lime', 8, ['glutine', 'uova', 'soia'], ('Karaage', 'Fried chicken, lime mayo'), ('Karaage', 'Poulet frit, mayonnaise au citron vert'), ('Karaage', 'Pollo frito, mayonesa de lima'), flags=['novita']),
    ]),
  ]))

print('ok', sorted(os.listdir(OUT)))

# ------------------------------------------------------------------ ristorante elegante
save('ristorante', venue('gusto', 'Gusto 360°', 'Milano', 'Ristorante', 'Stagionalità, territorio e un pizzico di fantasia.', 'Mar–Sab 19:30–23',
  'Via Brera 9',
  ['Restaurant', 'Restaurant', 'Restaurante'],
  ['Seasonality, local produce and a touch of imagination.', 'Saisonnalité, terroir et une pincée de fantaisie.', 'Temporada, territorio y una pizca de fantasía.'],
  ['Tue–Sat 7:30–11 pm', 'Mar–Sam 19h30–23h', 'Mar–Sáb 19:30–23 h'],
  [
    sec('antipasti', 'Antipasti', 'Per cominciare', [('Starters', 'To begin'), ('Entrées', 'Pour commencer'), ('Entrantes', 'Para empezar')], [
      it('a1', 'Battuta di fassona', 'Tuorlo marinato, nocciole tostate, senape antica', 16, ['uova', 'frutta', 'senape'], ('Fassona beef tartare', 'Cured yolk, toasted hazelnuts, wholegrain mustard'), ('Tartare de bœuf fassona', 'Jaune mariné, noisettes grillées, moutarde à l’ancienne'), ('Tartar de ternera fassona', 'Yema curada, avellanas tostadas, mostaza antigua'), flags=['consigliato']),
      it('a2', 'Capasanta scottata', 'Crema di topinambur, nocciole, tartufo nero', 18, ['molluschi', 'latte', 'frutta'], ('Seared scallop', 'Jerusalem artichoke cream, hazelnuts, black truffle'), ('Saint-Jacques snackée', 'Crème de topinambour, noisettes, truffe noire'), ('Vieira a la plancha', 'Crema de aguaturma, avellanas, trufa negra'), flags=['stagione']),
      it('a3', 'Uovo morbido', 'Patate affumicate, spinaci, parmigiano 36 mesi', 14, ['uova', 'latte'], ('Soft egg', 'Smoked potatoes, spinach, 36-month parmesan'), ('Œuf parfait', 'Pommes de terre fumées, épinards, parmesan 36 mois'), ('Huevo a baja temperatura', 'Patatas ahumadas, espinacas, parmesano de 36 meses'), diet='veg'),
    ]),
    sec('primi', 'Primi', 'Pasta fresca fatta da noi', [('Pasta', 'Fresh pasta made here'), ('Pâtes', 'Pâtes fraîches maison'), ('Pastas', 'Pasta fresca hecha en casa')], [
      it('p1', 'Risotto allo zafferano', 'Midollo arrostito, gremolada', 22, ['latte', 'sedano'], ('Saffron risotto', 'Roasted marrow, gremolata'), ('Risotto au safran', 'Moelle rôtie, gremolata'), ('Risotto al azafrán', 'Tuétano asado, gremolata'), flags=['consigliato']),
      it('p2', 'Tortelli di zucca', 'Burro nocciola, salvia, amaretto', 19, ['glutine', 'uova', 'latte', 'frutta'], ('Pumpkin tortelli', 'Brown butter, sage, amaretto'), ('Tortelli à la courge', 'Beurre noisette, sauge, amaretto'), ('Tortelli de calabaza', 'Mantequilla avellana, salvia, amaretto'), diet='veg'),
      it('p3', 'Tagliolini al ragù di cortile', 'Ragù bianco di faraona e coniglio', 20, ['glutine', 'uova', 'sedano'], ('Tagliolini with farmyard ragù', 'White ragù of guinea fowl and rabbit'), ('Tagliolini au ragù de basse-cour', 'Ragù blanc de pintade et lapin'), ('Tagliolini con ragú de corral', 'Ragú blanco de pintada y conejo')),
    ]),
    sec('secondi', 'Secondi', '', [('Mains', ''), ('Plats', ''), ('Segundos', '')], [
      it('s1', 'Guancia di vitello', 'Brasata al Barolo, purè di sedano rapa', 28, ['solfiti', 'sedano', 'latte'], ('Veal cheek', 'Braised in Barolo, celeriac purée'), ('Joue de veau', 'Braisée au Barolo, purée de céleri-rave'), ('Carrillera de ternera', 'Estofada al Barolo, puré de apionabo')),
      it('s2', 'Rombo in crosta di sale', 'Verdure di stagione, olio al limone', 32, ['pesce'], ('Turbot in salt crust', 'Seasonal vegetables, lemon oil'), ('Turbot en croûte de sel', 'Légumes de saison, huile au citron'), ('Rodaballo a la sal', 'Verduras de temporada, aceite de limón')),
    ]),
    sec('dolci', 'Dolci', '', [('Desserts', ''), ('Desserts', ''), ('Postres', '')], [
      it('d1', 'Tiramisù al cucchiaio', 'Savoiardi fatti da noi', 9, ['glutine', 'uova', 'latte'], ('Spoon tiramisù', 'Homemade ladyfingers'), ('Tiramisù à la cuillère', 'Biscuits à la cuillère maison'), ('Tiramisú a la cuchara', 'Bizcochos hechos en casa'), diet='veg'),
      it('d2', 'Cioccolato e lampone', 'Cremoso fondente, sorbetto al lampone', 10, ['latte', 'uova'], ('Chocolate and raspberry', 'Dark chocolate cream, raspberry sorbet'), ('Chocolat et framboise', 'Crémeux noir, sorbet framboise'), ('Chocolate y frambuesa', 'Cremoso de chocolate negro, sorbete de frambuesa'), diet='veg'),
    ]),
  ],
  tasting={'after': 'secondi', 'title': 'Percorso del territorio', 'price': 65, 'items': ['Battuta di fassona', 'Risotto allo zafferano', 'Guancia di vitello', 'Tiramisù al cucchiaio'], 'note': 'Per tutto il tavolo. Abbinamento vini +30 €.',
           'i18n': {'en': {'title': 'Local tasting menu', 'items': ['Fassona beef tartare', 'Saffron risotto', 'Veal cheek', 'Spoon tiramisù'], 'note': 'For the whole table. Wine pairing +€30.'},
                    'fr': {'title': 'Parcours du terroir', 'items': ['Tartare de bœuf fassona', 'Risotto au safran', 'Joue de veau', 'Tiramisù à la cuillère'], 'note': 'Pour toute la table. Accord mets et vins +30 €.'},
                    'es': {'title': 'Menú del territorio', 'items': ['Tartar de ternera fassona', 'Risotto al azafrán', 'Carrillera de ternera', 'Tiramisú a la cuchara'], 'note': 'Para toda la mesa. Maridaje +30 €.'}}}))

# ------------------------------------------------------------------ bistrot
save('bistrot', venue('bistrot', 'Bistrot Urbano', 'Torino', 'Bistrot e caffetteria', 'Dalla colazione all’aperitivo, tutto fatto in casa.', 'Tutti i giorni 7–23',
  'Corso Vittorio 21',
  ['Bistro and café', 'Bistrot et café', 'Bistró y cafetería'],
  ['From breakfast to aperitivo, everything homemade.', 'Du petit-déjeuner à l’apéritif, tout fait maison.', 'Del desayuno al aperitivo, todo hecho en casa.'],
  ['Every day 7 am–11 pm', 'Tous les jours 7h–23h', 'Todos los días 7–23 h'],
  [
    sec('colazione', 'Colazione', 'Uova, pancake e lievitati', [('Breakfast', 'Eggs, pancakes and pastries'), ('Petit-déjeuner', 'Œufs, pancakes et viennoiseries'), ('Desayuno', 'Huevos, tortitas y bollería')], [
      it('c1', 'Avocado toast', 'Pane di segale, uovo in camicia, semi', 9, ['glutine', 'uova', 'sesamo'], ('Avocado toast', 'Rye bread, poached egg, seeds'), ('Avocado toast', 'Pain de seigle, œuf poché, graines'), ('Tostada de aguacate', 'Pan de centeno, huevo poché, semillas'), diet='veg', flags=['consigliato']),
      it('c2', 'Pancake', 'Sciroppo d’acero, frutti di bosco', 8, ['glutine', 'uova', 'latte'], ('Pancakes', 'Maple syrup, berries'), ('Pancakes', 'Sirop d’érable, fruits rouges'), ('Tortitas', 'Sirope de arce, frutos del bosque'), diet='veg'),
      it('c3', 'Yogurt bowl', 'Granola della casa, miele, frutta', 7, ['latte', 'frutta', 'glutine'], ('Yogurt bowl', 'House granola, honey, fruit'), ('Bol de yaourt', 'Granola maison, miel, fruits'), ('Bol de yogur', 'Granola de la casa, miel, fruta'), diet='veg'),
    ], **{'from': 7, 'to': 11.5}),
    sec('pranzo', 'Pranzo', 'Bowl e piatti del giorno', [('Lunch', 'Bowls and daily dishes'), ('Déjeuner', 'Bowls et plats du jour'), ('Almuerzo', 'Bowls y platos del día')], [
      it('l1', 'Buddha bowl', 'Riso venere, ceci, verdure arrosto, tahina', 12, ['sesamo'], ('Buddha bowl', 'Black rice, chickpeas, roast vegetables, tahini'), ('Buddha bowl', 'Riz noir, pois chiches, légumes rôtis, tahini'), ('Buddha bowl', 'Arroz negro, garbanzos, verduras asadas, tahini'), diet='vegan'),
      it('l2', 'Club sandwich', 'Pollo, bacon, uovo, maionese, patatine', 13, ['glutine', 'uova', 'senape'], ('Club sandwich', 'Chicken, bacon, egg, mayo, fries'), ('Club sandwich', 'Poulet, bacon, œuf, mayonnaise, frites'), ('Sándwich club', 'Pollo, bacon, huevo, mayonesa, patatas')),
      it('l3', 'Insalata di stagione', 'Pere, noci, gorgonzola, songino', 11, ['latte', 'frutta'], ('Seasonal salad', 'Pears, walnuts, gorgonzola, lamb’s lettuce'), ('Salade de saison', 'Poires, noix, gorgonzola, mâche'), ('Ensalada de temporada', 'Peras, nueces, gorgonzola, canónigos'), diet='veg', flags=['stagione']),
    ], **{'from': 12, 'to': 15}),
    sec('aperitivo', 'Aperitivo', 'Con il tagliere della casa', [('Aperitivo', 'With the house board'), ('Apéritif', 'Avec la planche maison'), ('Aperitivo', 'Con la tabla de la casa')], [
      it('p1', 'Spritz', 'Aperol, prosecco, soda', 7, ['solfiti'], ('Spritz', 'Aperol, prosecco, soda'), ('Spritz', 'Aperol, prosecco, soda'), ('Spritz', 'Aperol, prosecco, soda')),
      it('p2', 'Negroni', 'Gin, Campari, vermouth', 8, ['solfiti'], ('Negroni', 'Gin, Campari, vermouth'), ('Negroni', 'Gin, Campari, vermouth'), ('Negroni', 'Ginebra, Campari, vermut')),
      it('p3', 'Kombucha della casa', 'Zenzero e limone', 5, [], ('House kombucha', 'Ginger and lemon'), ('Kombucha maison', 'Gingembre et citron'), ('Kombucha de la casa', 'Jengibre y limón'), diet='vegan', flags=['novita']),
    ], **{'from': 17.5, 'to': 21}),
    sec('caffe', 'Caffetteria', '', [('Coffee', ''), ('Café', ''), ('Cafetería', '')], [
      it('k1', 'Espresso', '', 1.3, [], ('Espresso', ''), ('Espresso', ''), ('Espresso', '')),
      it('k2', 'Cappuccino', 'Anche con latte d’avena', 1.8, ['latte'], ('Cappuccino', 'Oat milk available'), ('Cappuccino', 'Aussi au lait d’avoine'), ('Capuchino', 'También con bebida de avena')),
      it('k3', 'Flat white', '', 3, ['latte'], ('Flat white', ''), ('Flat white', ''), ('Flat white', '')),
    ]),
  ]))

# ------------------------------------------------------------------ pesce
save('pesce', venue('onda-blu', 'Onda Blu', 'Cesenatico', 'Cucina di mare', 'Il pescato del giorno, dalla barca alla tavola.', 'Tutti i giorni 12–15 · 19–23',
  'Porto Canale 14',
  ['Seafood restaurant', 'Cuisine de la mer', 'Cocina de mar'],
  ['The catch of the day, from boat to table.', 'La pêche du jour, du bateau à la table.', 'La pesca del día, del barco a la mesa.'],
  ['Every day 12–3 pm · 7–11 pm', 'Tous les jours 12h–15h · 19h–23h', 'Todos los días 12–15 · 19–23 h'],
  [
    sec('crudi', 'Crudi', 'Pescato della notte', [('Raw', 'Caught last night'), ('Crus', 'Pêche de la nuit'), ('Crudos', 'Pescado esta noche')], [
      it('r1', 'Tartare di tonno', 'Avocado, lime, sesamo', 16, ['pesce', 'sesamo'], ('Tuna tartare', 'Avocado, lime, sesame'), ('Tartare de thon', 'Avocat, citron vert, sésame'), ('Tartar de atún', 'Aguacate, lima, sésamo'), flags=['consigliato']),
      it('r2', 'Ostriche', 'Sei pezzi, limone e scalogno', 18, ['molluschi'], ('Oysters', 'Six pieces, lemon and shallot'), ('Huîtres', 'Six pièces, citron et échalote'), ('Ostras', 'Seis piezas, limón y chalota')),
      it('r3', 'Carpaccio di ricciola', 'Agrumi, finocchio, pepe rosa', 15, ['pesce'], ('Amberjack carpaccio', 'Citrus, fennel, pink pepper'), ('Carpaccio de sériole', 'Agrumes, fenouil, baies roses'), ('Carpaccio de pez limón', 'Cítricos, hinojo, pimienta rosa')),
    ]),
    sec('primi', 'Primi', '', [('Pasta', ''), ('Pâtes', ''), ('Pastas', '')], [
      it('p1', 'Spaghetti alle vongole', 'Vongole veraci, aglio, prezzemolo', 16, ['glutine', 'molluschi'], ('Spaghetti with clams', 'Clams, garlic, parsley'), ('Spaghetti aux palourdes', 'Palourdes, ail, persil'), ('Espaguetis con almejas', 'Almejas, ajo, perejil'), flags=['consigliato']),
      it('p2', 'Risotto alla pescatora', 'Cozze, vongole, gamberi, calamari', 19, ['crostacei', 'molluschi', 'latte', 'sedano'], ('Seafood risotto', 'Mussels, clams, prawns, squid'), ('Risotto de la mer', 'Moules, palourdes, crevettes, calamars'), ('Risotto marinero', 'Mejillones, almejas, gambas, calamares')),
      it('p3', 'Passatelli con seppie e piselli', 'Ricetta romagnola', 17, ['glutine', 'uova', 'latte', 'molluschi'], ('Passatelli with cuttlefish and peas', 'A Romagna recipe'), ('Passatelli seiche et petits pois', 'Recette de Romagne'), ('Passatelli con sepia y guisantes', 'Receta de la Romaña'), flags=['stagione']),
    ]),
    sec('secondi', 'Secondi', '', [('Mains', ''), ('Plats', ''), ('Segundos', '')], [
      it('s1', 'Grigliata mista', 'Pesce del giorno, gamberoni, calamari', 26, ['pesce', 'crostacei', 'molluschi'], ('Mixed grill', 'Fish of the day, king prawns, squid'), ('Grillade mixte', 'Poisson du jour, gambas, calamars'), ('Parrillada mixta', 'Pescado del día, langostinos, calamares')),
      it('s2', 'Fritto di paranza', 'Pesce piccolo dell’Adriatico, limone', 18, ['pesce', 'glutine'], ('Fried small fish', 'Small Adriatic fish, lemon'), ('Friture du golfe', 'Petits poissons de l’Adriatique, citron'), ('Fritura de pescaíto', 'Pescado pequeño del Adriático, limón')),
      it('s3', 'Branzino al forno', 'Patate, olive, pomodorini', 24, ['pesce'], ('Baked sea bass', 'Potatoes, olives, cherry tomatoes'), ('Bar au four', 'Pommes de terre, olives, tomates cerises'), ('Lubina al horno', 'Patatas, aceitunas, tomates cherry')),
    ]),
  ],
  note='Il pesce cambia ogni giorno: **chiedi il pescato** al personale.',
  ntr=['The fish changes every day: **ask our staff about the catch**.', 'Le poisson change chaque jour : **demandez la pêche du jour** au personnel.', 'El pescado cambia cada día: **pregunta por la pesca del día** al personal.']))

# ------------------------------------------------------------------ pub
save('pub', venue('hop-house', 'Hop House', 'Bergamo', 'Pub e birre artigianali', '12 spine che ruotano ogni settimana, cucina fino a tardi.', 'Tutti i giorni 18–2',
  'Via Borgo Palazzo 40',
  ['Pub and craft beer', 'Pub et bières artisanales', 'Pub y cervezas artesanas'],
  ['12 taps that change every week, kitchen open late.', '12 tireuses qui changent chaque semaine, cuisine ouverte tard.', '12 grifos que cambian cada semana, cocina hasta tarde.'],
  ['Every day 6 pm–2 am', 'Tous les jours 18h–2h', 'Todos los días 18–2 h'],
  [
    sec('spina', 'Alla spina', 'Media 0,4 l', [('On tap', 'Pint 0.4 l'), ('Pression', 'Pinte 0,4 l'), ('De barril', 'Pinta 0,4 l')], [
      it('t1', 'Golden Hop', 'Blonde ale, 4,8%', 6, ['glutine'], ('Golden Hop', 'Blonde ale, 4.8%'), ('Golden Hop', 'Blonde ale, 4,8 %'), ('Golden Hop', 'Blonde ale, 4,8 %'), flags=['consigliato']),
      it('t2', 'Hazy Days', 'New England IPA, 6,5%', 7, ['glutine'], ('Hazy Days', 'New England IPA, 6.5%'), ('Hazy Days', 'New England IPA, 6,5 %'), ('Hazy Days', 'New England IPA, 6,5 %'), flags=['novita']),
      it('t3', 'Red Fox', 'Irish red ale, 5,2%', 6, ['glutine'], ('Red Fox', 'Irish red ale, 5.2%'), ('Red Fox', 'Irish red ale, 5,2 %'), ('Red Fox', 'Irish red ale, 5,2 %')),
      it('t4', 'Black Velvet', 'Stout, 6%', 6.5, ['glutine'], ('Black Velvet', 'Stout, 6%'), ('Black Velvet', 'Stout, 6 %'), ('Black Velvet', 'Stout, 6 %')),
    ]),
    sec('cucina', 'Cucina', 'Fino all’una', [('Kitchen', 'Until 1 am'), ('Cuisine', 'Jusqu’à 1h'), ('Cocina', 'Hasta la una')], [
      it('c1', 'Hop Burger', 'Manzo, cheddar, cipolla alla birra, bacon', 13, ['glutine', 'latte', 'senape', 'sesamo'], ('Hop Burger', 'Beef, cheddar, beer onions, bacon'), ('Hop Burger', 'Bœuf, cheddar, oignons à la bière, bacon'), ('Hop Burger', 'Ternera, cheddar, cebolla a la cerveza, bacon'), flags=['consigliato']),
      it('c2', 'Fish & chips', 'Merluzzo in pastella alla birra, salsa tartara', 14, ['pesce', 'glutine', 'uova'], ('Fish & chips', 'Beer-battered cod, tartare sauce'), ('Fish & chips', 'Cabillaud en pâte à la bière, sauce tartare'), ('Fish & chips', 'Bacalao rebozado en cerveza, salsa tártara')),
      it('c3', 'Alette piccanti', 'Otto pezzi, salsa blue cheese', 9, ['latte', 'sedano'], ('Hot wings', 'Eight pieces, blue cheese dip'), ('Ailes épicées', 'Huit pièces, sauce bleu'), ('Alitas picantes', 'Ocho piezas, salsa de queso azul'), spicy=True),
      it('c4', 'Nachos', 'Formaggio fuso, jalapeño, guacamole', 8, ['latte'], ('Nachos', 'Melted cheese, jalapeño, guacamole'), ('Nachos', 'Fromage fondu, jalapeño, guacamole'), ('Nachos', 'Queso fundido, jalapeño, guacamole'), diet='veg', spicy=True),
    ]),
    sec('altro', 'Altro da bere', '', [('Other drinks', ''), ('Autres boissons', ''), ('Otras bebidas', '')], [
      it('d1', 'Whisky torbato', '4 cl', 8, [], ('Peated whisky', '4 cl'), ('Whisky tourbé', '4 cl'), ('Whisky turbado', '4 cl')),
      it('d2', 'Sidro', 'Bottiglia 0,33 l', 5, ['solfiti'], ('Cider', 'Bottle 0.33 l'), ('Cidre', 'Bouteille 0,33 l'), ('Sidra', 'Botella 0,33 l')),
    ]),
  ],
  note='Tutte le birre contengono **glutine**. Chiedi la lista delle spine della settimana.',
  ntr=['All beers contain **gluten**. Ask for this week’s tap list.', 'Toutes les bières contiennent du **gluten**. Demandez la liste des pressions de la semaine.', 'Todas las cervezas contienen **gluten**. Pide la lista de grifos de la semana.']))

# ------------------------------------------------------------------ piadineria
save('piadina', venue('al-testo', 'Al Testo', 'Rimini', 'Piadineria romagnola', 'Piadina tirata a mano e cotta sul testo di terracotta.', 'Tutti i giorni 11–23',
  'Via Garibaldi 3',
  ['Romagna piadina bar', 'Piadineria de Romagne', 'Piadinería romañola'],
  ['Piadina rolled by hand and cooked on a terracotta griddle.', 'Piadina abaissée à la main et cuite sur le testo en terre cuite.', 'Piadina estirada a mano y cocida en el testo de barro.'],
  ['Every day 11 am–11 pm', 'Tous les jours 11h–23h', 'Todos los días 11–23 h'],
  [
    sec('piadine', 'Piadine', 'Farcite e piegate a metà', [('Piadinas', 'Filled and folded in half'), ('Piadine', 'Garnies et pliées en deux'), ('Piadinas', 'Rellenas y dobladas por la mitad')], [
      it('p1', 'Crudo, squacquerone e rucola', 'Il grande classico romagnolo', 7.5, ['glutine', 'latte'], ('Parma ham, squacquerone and rocket', 'The great Romagna classic'), ('Jambon cru, squacquerone et roquette', 'Le grand classique de Romagne'), ('Jamón, squacquerone y rúcula', 'El gran clásico de la Romaña'), flags=['consigliato']),
      it('p2', 'Salsiccia e cipolla', 'Salsiccia alla piastra, cipolla stufata', 8, ['glutine'], ('Sausage and onion', 'Grilled sausage, stewed onion'), ('Saucisse et oignon', 'Saucisse grillée, oignon fondant'), ('Salchicha y cebolla', 'Salchicha a la plancha, cebolla pochada')),
      it('p3', 'Verdure grigliate', 'Zucchine, melanzane, peperoni, stracchino', 7, ['glutine', 'latte'], ('Grilled vegetables', 'Courgette, aubergine, peppers, stracchino'), ('Légumes grillés', 'Courgette, aubergine, poivrons, stracchino'), ('Verduras a la parrilla', 'Calabacín, berenjena, pimientos, stracchino'), diet='veg'),
    ]),
    sec('crescioni', 'Crescioni', 'Chiusi e cotti sul testo', [('Crescioni', 'Sealed and cooked on the griddle'), ('Crescioni', 'Fermés et cuits sur le testo'), ('Crescioni', 'Cerrados y cocidos en el testo')], [
      it('c1', 'Erbe di campo', 'Bietole, spinaci, pecorino', 7, ['glutine', 'latte'], ('Wild greens', 'Chard, spinach, pecorino'), ('Herbes des champs', 'Blettes, épinards, pecorino'), ('Hierbas del campo', 'Acelgas, espinacas, pecorino'), diet='veg', flags=['stagione']),
      it('c2', 'Pomodoro e mozzarella', 'Origano', 6.5, ['glutine', 'latte'], ('Tomato and mozzarella', 'Oregano'), ('Tomate et mozzarella', 'Origan'), ('Tomate y mozzarella', 'Orégano'), diet='veg'),
      it('c3', 'Patate e salsiccia', 'Rosmarino', 7.5, ['glutine'], ('Potato and sausage', 'Rosemary'), ('Pommes de terre et saucisse', 'Romarin'), ('Patata y salchicha', 'Romero')),
    ]),
    sec('dolci', 'Dolci', '', [('Sweet', ''), ('Desserts', ''), ('Dulces', '')], [
      it('d1', 'Piadina alla Nutella', '', 5, ['glutine', 'latte', 'frutta', 'soia'], ('Nutella piadina', ''), ('Piadina au Nutella', ''), ('Piadina de Nutella', ''), diet='veg'),
      it('d2', 'Sangiovese', 'Calice', 4.5, ['solfiti'], ('Sangiovese', 'Glass'), ('Sangiovese', 'Verre'), ('Sangiovese', 'Copa')),
    ]),
  ]))

# ------------------------------------------------------------------ kebab
save('kebab', venue('bosforo', 'Bosforo Kebab', 'Bologna', 'Kebab e street food', 'Carne marinata 24 ore, pane cotto nel forno a pietra.', 'Tutti i giorni 11–2',
  'Via Indipendenza 70',
  ['Kebab and street food', 'Kebab et street food', 'Kebab y street food'],
  ['Meat marinated for 24 hours, bread baked in a stone oven.', 'Viande marinée 24 heures, pain cuit au four à pierre.', 'Carne marinada 24 horas, pan cocido en horno de piedra.'],
  ['Every day 11 am–2 am', 'Tous les jours 11h–2h', 'Todos los días 11–2 h'],
  [
    sec('kebab', 'Kebab', 'Nel pane pita o nella piadina dürüm', [('Kebab', 'In pita or dürüm wrap'), ('Kebab', 'En pain pita ou en dürüm'), ('Kebab', 'En pan de pita o en dürüm')], [
      it('k1', 'Kebab classico', 'Vitello e tacchino, insalata, pomodoro, salsa yogurt', 6.5, ['glutine', 'latte', 'sesamo'], ('Classic kebab', 'Veal and turkey, lettuce, tomato, yogurt sauce'), ('Kebab classique', 'Veau et dinde, salade, tomate, sauce yaourt'), ('Kebab clásico', 'Ternera y pavo, lechuga, tomate, salsa de yogur'), flags=['consigliato']),
      it('k2', 'Kebab piccante', 'Con peperoncino e salsa harissa', 7, ['glutine', 'latte', 'sesamo'], ('Spicy kebab', 'With chilli and harissa'), ('Kebab épicé', 'Avec piment et harissa'), ('Kebab picante', 'Con guindilla y harissa'), spicy=True),
      it('k3', 'Adana kebab', 'Spiedino di agnello speziato, bulgur', 10, ['glutine'], ('Adana kebab', 'Spiced lamb skewer, bulgur'), ('Adana kebab', 'Brochette d’agneau épicée, boulgour'), ('Adana kebab', 'Brocheta de cordero especiada, bulgur'), spicy=True),
    ]),
    sec('veg', 'Falafel e veg', '', [('Falafel and veggie', ''), ('Falafels et végé', ''), ('Falafel y veggie', '')], [
      it('v1', 'Falafel', 'Ceci, erbe, salsa tahina', 6, ['glutine', 'sesamo'], ('Falafel', 'Chickpeas, herbs, tahini sauce'), ('Falafels', 'Pois chiches, herbes, sauce tahini'), ('Falafel', 'Garbanzos, hierbas, salsa tahini'), diet='vegan'),
      it('v2', 'Halloumi alla griglia', 'Verdure, menta, melograno', 7.5, ['latte', 'glutine'], ('Grilled halloumi', 'Vegetables, mint, pomegranate'), ('Halloumi grillé', 'Légumes, menthe, grenade'), ('Halloumi a la plancha', 'Verduras, menta, granada'), diet='veg', flags=['novita']),
    ]),
    sec('piatti', 'Al piatto', 'Con riso, insalata e patatine', [('Plates', 'With rice, salad and fries'), ('Assiettes', 'Avec riz, salade et frites'), ('Platos', 'Con arroz, ensalada y patatas')], [
      it('p1', 'Piatto kebab', 'Doppia carne', 11, ['latte', 'sesamo'], ('Kebab plate', 'Double meat'), ('Assiette kebab', 'Double viande'), ('Plato de kebab', 'Doble carne')),
      it('p2', 'Iskender', 'Kebab su pane, salsa di pomodoro, yogurt, burro', 12, ['glutine', 'latte'], ('Iskender', 'Kebab on bread, tomato sauce, yogurt, butter'), ('Iskender', 'Kebab sur pain, sauce tomate, yaourt, beurre'), ('Iskender', 'Kebab sobre pan, salsa de tomate, yogur, mantequilla')),
      it('p3', 'Baklava', 'Tre pezzi, pistacchio', 4, ['glutine', 'frutta', 'latte'], ('Baklava', 'Three pieces, pistachio'), ('Baklava', 'Trois pièces, pistache'), ('Baklava', 'Tres piezas, pistacho'), diet='veg'),
    ]),
  ]))
# ================================================================== menu dei modelli ridisegnati (dicembre 2026)
# ogni modello ha il suo locale, diverso dai modelli dello stesso tipo

# ------------------------------------------------------------------ caffè (mdc-004 «Linea»)
save('caffe', venue('caffe-centrale', 'Caffè Centrale', 'Milano', 'Bar e caffetteria', 'Dal primo espresso all’ultimo aperitivo, sotto la galleria.', 'Lun–Sab 7–21',
  'Galleria del Corso 2',
  ['Café and coffee bar', 'Bar et café', 'Bar y cafetería'],
  ['From the first espresso to the last aperitivo, under the arcade.', 'Du premier espresso au dernier apéritif, sous la galerie.', 'Del primer espresso al último aperitivo, bajo la galería.'],
  ['Mon–Sat 7 am–9 pm', 'Lun–sam 7h–21h', 'Lun–sáb 7–21 h'],
  [
    sec('caffe', 'Caffetteria', 'Miscela 80% arabica, tostata a Milano', [('Coffee', '80% arabica blend, roasted in Milan'), ('Cafés', 'Mélange 80 % arabica, torréfié à Milan'), ('Cafetería', 'Mezcla 80% arábica, tostada en Milán')], [
      it('c1', 'Espresso', 'Al banco o al tavolo', 1.3, [], ('Espresso', 'At the bar or at the table'), ('Espresso', 'Au comptoir ou à table'), ('Espresso', 'En barra o en mesa')),
      it('c2', 'Cappuccino', 'Latte intero o di avena', 1.8, ['latte'], ('Cappuccino', 'Whole or oat milk'), ('Cappuccino', 'Lait entier ou d’avoine'), ('Capuchino', 'Leche entera o de avena'), flags=['consigliato']),
      it('c3', 'Marocchino', 'Espresso, cacao, schiuma di latte', 2, ['latte'], ('Marocchino', 'Espresso, cocoa, milk foam'), ('Marocchino', 'Espresso, cacao, mousse de lait'), ('Marocchino', 'Espresso, cacao, espuma de leche')),
      it('c4', 'Cold brew', 'Infuso a freddo 18 ore', 3.5, [], ('Cold brew', 'Steeped cold for 18 hours'), ('Cold brew', 'Infusé à froid 18 heures'), ('Cold brew', 'Infusionado en frío 18 horas'), flags=['novita']),
    ], **{'from': 7, 'to': 21}),
    sec('banco', 'Dal banco', 'Brioche sfornate ogni mattina', [('From the counter', 'Pastries baked every morning'), ('Au comptoir', 'Viennoiseries cuites chaque matin'), ('Del mostrador', 'Bollería recién horneada cada mañana')], [
      it('b1', 'Brioche vuota', 'Burro e lievito madre', 1.3, ['glutine', 'latte', 'uova'], ('Plain brioche', 'Butter and sourdough'), ('Brioche nature', 'Beurre et levain'), ('Brioche sola', 'Mantequilla y masa madre'), diet='veg'),
      it('b2', 'Toast', 'Prosciutto cotto e fontina', 4.5, ['glutine', 'latte'], ('Toastie', 'Ham and fontina'), ('Croque', 'Jambon et fontina'), ('Sándwich tostado', 'Jamón cocido y fontina')),
      it('b3', 'Spremuta', 'Arance di Sicilia', 4, [], ('Fresh orange juice', 'Sicilian oranges'), ('Jus d’orange pressé', 'Oranges de Sicile'), ('Zumo natural', 'Naranjas de Sicilia'), flags=['stagione']),
    ], **{'from': 7, 'to': 12}),
    sec('aperitivo', 'Aperitivo', 'Con stuzzichini, dalle 18', [('Aperitivo', 'With nibbles, from 6 pm'), ('Apéritif', 'Avec amuse-bouches, dès 18h'), ('Aperitivo', 'Con picoteo, desde las 18')], [
      it('a1', 'Negroni sbagliato', 'Campari, vermouth rosso, spumante', 9, ['solfiti'], ('Negroni sbagliato', 'Campari, red vermouth, sparkling wine'), ('Negroni sbagliato', 'Campari, vermouth rouge, mousseux'), ('Negroni sbagliato', 'Campari, vermut rojo, espumoso'), flags=['consigliato']),
      it('a2', 'Spritz', 'Aperitivo, prosecco, soda', 8, ['solfiti'], ('Spritz', 'Aperitivo, prosecco, soda'), ('Spritz', 'Apéritif, prosecco, soda'), ('Spritz', 'Aperitivo, prosecco, soda')),
      it('a3', 'Analcolico al bergamotto', 'Bergamotto, tonica, rosmarino', 6, [], ('Bergamot soft drink', 'Bergamot, tonic, rosemary'), ('Sans alcool à la bergamote', 'Bergamote, tonic, romarin'), ('Sin alcohol de bergamota', 'Bergamota, tónica, romero')),
    ], **{'from': 18, 'to': 21}),
  ]))

# ------------------------------------------------------------------ griglia (mdc-014 «Brace»)
save('griglia', venue('fuoco-e-brace', 'Fuoco & Brace', 'Firenze', 'Carne alla brace', 'Tagli frollati da noi e cotti sulla brace di quercia.', 'Mar–Dom 19–23',
  'Via dei Macci 14',
  ['Wood-fire grill', 'Viandes à la braise', 'Carne a la brasa'],
  ['Cuts we dry-age ourselves, cooked over oak embers.', 'Pièces maturées par nos soins, cuites sur la braise de chêne.', 'Cortes madurados por nosotros y asados sobre brasas de roble.'],
  ['Tue–Sun 7–11 pm', 'Mar–dim 19h–23h', 'Mar–dom 19–23 h'],
  [
    sec('tagli', 'Tagli alla brace', 'Prezzo all’etto, minimo 3 etti', [('Grilled cuts', 'Price per 100 g, min. 300 g'), ('Pièces à la braise', 'Prix aux 100 g, minimum 300 g'), ('Cortes a la brasa', 'Precio por 100 g, mínimo 300 g')], [
      it('t1', 'Fiorentina di Chianina', 'Frollata 30 giorni, all’etto', 6.5, [], ('Chianina T-bone', 'Dry-aged 30 days, per 100 g'), ('Côte florentine de Chianina', 'Maturée 30 jours, aux 100 g'), ('Chuletón de Chianina', 'Madurado 30 días, por 100 g'), flags=['consigliato']),
      it('t2', 'Costata di Scottona', 'Frollata 21 giorni, all’etto', 5.5, [], ('Scottona rib steak', 'Dry-aged 21 days, per 100 g'), ('Entrecôte de génisse', 'Maturée 21 jours, aux 100 g'), ('Chuleta de ternera', 'Madurada 21 días, por 100 g')),
      it('t3', 'Tagliata di manzo', 'Rucola, grana, aceto balsamico', 22, ['latte', 'solfiti'], ('Sliced beef steak', 'Rocket, grana cheese, balsamic vinegar'), ('Bœuf tranché', 'Roquette, grana, vinaigre balsamique'), ('Tagliata de ternera', 'Rúcula, grana, vinagre balsámico')),
      it('t4', 'Salsiccia di cinta', 'Cinta senese, finocchietto', 14, [], ('Cinta sausage', 'Cinta senese pork, wild fennel'), ('Saucisse de cinta', 'Porc cinta senese, fenouil sauvage'), ('Salchicha de cinta', 'Cerdo cinta senese, hinojo silvestre'), spicy=True),
    ]),
    sec('contorni', 'Contorni', 'Dalla stessa brace', [('Sides', 'From the same embers'), ('Accompagnements', 'De la même braise'), ('Guarniciones', 'De la misma brasa')], [
      it('c1', 'Patate sotto la cenere', 'Burro alle erbe', 6, ['latte'], ('Ember-baked potatoes', 'Herb butter'), ('Pommes de terre sous la cendre', 'Beurre aux herbes'), ('Patatas bajo la ceniza', 'Mantequilla a las hierbas'), diet='veg'),
      it('c2', 'Fagioli all’uccelletto', 'Salvia e pomodoro', 6, [], ('Beans all’uccelletto', 'Sage and tomato'), ('Haricots all’uccelletto', 'Sauge et tomate'), ('Alubias all’uccelletto', 'Salvia y tomate'), diet='vegan'),
      it('c3', 'Cicoria ripassata', 'Aglio e peperoncino', 6, [], ('Sautéed chicory', 'Garlic and chilli'), ('Chicorée sautée', 'Ail et piment'), ('Achicoria salteada', 'Ajo y guindilla'), diet='vegan', spicy=True),
    ]),
    sec('vini', 'Vini rossi', 'Al calice', [('Red wines', 'By the glass'), ('Vins rouges', 'Au verre'), ('Vinos tintos', 'Por copa')], [
      it('v1', 'Chianti Classico', 'Calice 7 € · Bottiglia 28 €', 7, ['solfiti'], ('Chianti Classico', 'Glass €7 · Bottle €28'), ('Chianti Classico', 'Verre 7 € · Bouteille 28 €'), ('Chianti Classico', 'Copa 7 € · Botella 28 €')),
      it('v2', 'Brunello di Montalcino', 'Calice 14 € · Bottiglia 70 €', 14, ['solfiti'], ('Brunello di Montalcino', 'Glass €14 · Bottle €70'), ('Brunello di Montalcino', 'Verre 14 € · Bouteille 70 €'), ('Brunello di Montalcino', 'Copa 14 € · Botella 70 €'), flags=['consigliato']),
    ]),
  ],
  note='Le carni sono pesate crude, prima della cottura. Cottura consigliata: **al sangue**.',
  ntr=['Meat is weighed raw, before cooking. Recommended: **rare**.', 'Les viandes sont pesées crues, avant cuisson. Cuisson conseillée : **saignante**.', 'La carne se pesa en crudo, antes de cocinarla. Punto recomendado: **poco hecha**.']))

# ------------------------------------------------------------------ cucina contemporanea (mdc-016 «Aura»)
save('contemporaneo', venue('aura', 'Aura', 'Bologna', 'Cucina contemporanea', 'Tre stagioni nell’orto, una sola cucina.', 'Mer–Dom 19:30–23',
  'Via Santo Stefano 31',
  ['Contemporary cuisine', 'Cuisine contemporaine', 'Cocina contemporánea'],
  ['Three seasons in the garden, one kitchen.', 'Trois saisons au potager, une seule cuisine.', 'Tres estaciones en el huerto, una sola cocina.'],
  ['Wed–Sun 7:30–11 pm', 'Mer–dim 19h30–23h', 'Mié–dom 19:30–23 h'],
  [
    sec('orto', 'Orto', 'Verdure di Casalecchio', [('Garden', 'Vegetables from Casalecchio'), ('Potager', 'Légumes de Casalecchio'), ('Huerto', 'Verduras de Casalecchio')], [
      it('o1', 'Barbabietola', 'Cotta nel sale, kefir, nocciole', 14, ['latte', 'frutta'], ('Beetroot', 'Salt-baked, kefir, hazelnuts'), ('Betterave', 'Cuite en croûte de sel, kéfir, noisettes'), ('Remolacha', 'A la sal, kéfir, avellanas'), diet='veg', flags=['consigliato']),
      it('o2', 'Sedano rapa', 'Arrosto, burro nocciola, tartufo nero', 18, ['latte', 'sedano'], ('Celeriac', 'Roasted, brown butter, black truffle'), ('Céleri-rave', 'Rôti, beurre noisette, truffe noire'), ('Apionabo', 'Asado, mantequilla tostada, trufa negra'), diet='veg'),
      it('o3', 'Cavolo nero', 'Crudo e fermentato, olio al fumo', 12, [], ('Black kale', 'Raw and fermented, smoked oil'), ('Chou noir', 'Cru et fermenté, huile fumée'), ('Col negra', 'Cruda y fermentada, aceite ahumado'), diet='vegan', flags=['stagione']),
    ]),
    sec('pasta', 'Pasta', 'Tirata a mano ogni mattina', [('Pasta', 'Rolled by hand every morning'), ('Pâtes', 'Abaissées à la main chaque matin'), ('Pasta', 'Estirada a mano cada mañana')], [
      it('p1', 'Tortelli di zucca', 'Burro, salvia, amaretto', 16, ['glutine', 'uova', 'latte', 'frutta'], ('Pumpkin tortelli', 'Butter, sage, amaretto biscuit'), ('Tortelli à la courge', 'Beurre, sauge, amaretto'), ('Tortelli de calabaza', 'Mantequilla, salvia, amaretto'), diet='veg'),
      it('p2', 'Tagliolini', 'Ragù bianco di cortile, limone', 18, ['glutine', 'uova', 'sedano'], ('Tagliolini', 'White poultry ragù, lemon'), ('Tagliolini', 'Ragoût blanc de volaille, citron'), ('Tagliolini', 'Ragú blanco de corral, limón')),
    ]),
    sec('fuoco', 'Fuoco', 'Carne e pesce', [('Fire', 'Meat and fish'), ('Feu', 'Viande et poisson'), ('Fuego', 'Carne y pescado')], [
      it('f1', 'Piccione', 'Rapa, mirtilli, jus al ginepro', 28, ['solfiti'], ('Pigeon', 'Turnip, blueberries, juniper jus'), ('Pigeon', 'Navet, myrtilles, jus au genièvre'), ('Pichón', 'Nabo, arándanos, jugo de enebro')),
      it('f2', 'Rombo', 'Cavolfiore, capperi, burro al vino', 26, ['pesce', 'latte', 'solfiti'], ('Turbot', 'Cauliflower, capers, wine butter'), ('Turbot', 'Chou-fleur, câpres, beurre au vin'), ('Rodaballo', 'Coliflor, alcaparras, mantequilla al vino')),
    ]),
  ]))

# ------------------------------------------------------------------ trattoria toscana (mdc-017 «Il Focolare»)
save('trattoria', venue('il-focolare', 'Il Focolare', 'Arezzo', 'Trattoria di famiglia', 'Le ricette della nonna Lina, scritte sul quaderno.', 'Gio–Mar 12–14:30 · 19–22',
  'Via della Fonte 7',
  ['Family trattoria', 'Trattoria familiale', 'Trattoria familiar'],
  ['Grandma Lina’s recipes, written in her notebook.', 'Les recettes de mamie Lina, écrites dans son cahier.', 'Las recetas de la abuela Lina, escritas en su cuaderno.'],
  ['Thu–Tue 12–2:30 pm · 7–10 pm', 'Jeu–mar 12h–14h30 · 19h–22h', 'Jue–mar 12–14:30 · 19–22 h'],
  [
    sec('primi', 'Primi', 'Come li faceva lei', [('First courses', 'The way she made them'), ('Primi', 'Comme elle les faisait'), ('Primeros', 'Como los hacía ella')], [
      it('p1', 'Pici all’aglione', 'Pomodoro, aglione della Valdichiana', 11, ['glutine'], ('Pici all’aglione', 'Tomato, Valdichiana giant garlic'), ('Pici all’aglione', 'Tomate, ail géant du Valdichiana'), ('Pici all’aglione', 'Tomate, ajo gigante de la Valdichiana'), diet='vegan', flags=['consigliato']),
      it('p2', 'Ribollita', 'Pane, cavolo nero, fagioli', 10, ['glutine', 'sedano'], ('Ribollita', 'Bread, black kale, beans'), ('Ribollita', 'Pain, chou noir, haricots'), ('Ribollita', 'Pan, col negra, alubias'), diet='vegan', flags=['stagione']),
      it('p3', 'Pappardelle al cinghiale', 'Sugo cotto quattro ore', 13, ['glutine', 'uova', 'sedano', 'solfiti'], ('Pappardelle with wild boar', 'Sauce cooked for four hours'), ('Pappardelle au sanglier', 'Sauce mijotée quatre heures'), ('Pappardelle de jabalí', 'Salsa cocinada cuatro horas')),
    ]),
    sec('secondi', 'Secondi', 'Dal camino', [('Main courses', 'From the fireplace'), ('Plats', 'De la cheminée'), ('Segundos', 'De la chimenea')], [
      it('s1', 'Peposo', 'Manzo al vino rosso e pepe nero', 16, ['solfiti'], ('Peposo', 'Beef in red wine and black pepper'), ('Peposo', 'Bœuf au vin rouge et poivre noir'), ('Peposo', 'Ternera al vino tinto y pimienta negra'), spicy=True),
      it('s2', 'Coniglio in porchetta', 'Finocchietto e lardo', 15, [], ('Rabbit in porchetta', 'Wild fennel and lard'), ('Lapin en porchetta', 'Fenouil sauvage et lard'), ('Conejo en porchetta', 'Hinojo silvestre y tocino')),
    ]),
    sec('dolci', 'Dolci', '', [('Desserts', ''), ('Desserts', ''), ('Postres', '')], [
      it('d1', 'Cantucci e vin santo', 'Mandorle, vin santo del Chianti', 7, ['glutine', 'uova', 'frutta', 'solfiti'], ('Cantucci and vin santo', 'Almonds, Chianti vin santo'), ('Cantucci et vin santo', 'Amandes, vin santo du Chianti'), ('Cantucci y vin santo', 'Almendras, vin santo del Chianti')),
      it('d2', 'Zuppa inglese', 'Alchermes, crema, cioccolato', 6, ['glutine', 'uova', 'latte'], ('Zuppa inglese', 'Alchermes, custard, chocolate'), ('Zuppa inglese', 'Alchermes, crème, chocolat'), ('Zuppa inglese', 'Alchermes, crema, chocolate'), diet='veg'),
    ]),
  ],
  note='Coperto 2 €. Il pane è **fatto in casa**, senza sale come vuole la tradizione toscana.',
  ntr=['Cover charge €2. Our bread is **home-made**, without salt as Tuscan tradition wants.', 'Couvert 2 €. Le pain est **fait maison**, sans sel comme le veut la tradition toscane.', 'Cubierto 2 €. El pan es **casero**, sin sal como manda la tradición toscana.']))

# ------------------------------------------------------------------ pizza fritta (mdc-018 «Vesuvio»)
save('friggitoria', venue('vesuvio', 'Vesuvio', 'Napoli', 'Pizza fritta e friggitoria', 'Fritta come al Pallonetto, mangiata a portafoglio.', 'Tutti i giorni 12–24',
  'Via Toledo 205',
  ['Fried pizza and street food', 'Pizza frite et friture', 'Pizza frita y freiduría'],
  ['Fried like in the Pallonetto, eaten folded.', 'Frite comme au Pallonetto, à manger pliée.', 'Frita como en el Pallonetto, para comer doblada.'],
  ['Every day noon–midnight', 'Tous les jours 12h–24h', 'Todos los días 12–24 h'],
  [
    sec('fritte', 'Pizze fritte', 'Impasto di 24 ore, fritte al momento', [('Fried pizzas', '24-hour dough, fried to order'), ('Pizzas frites', 'Pâte de 24 heures, frites minute'), ('Pizzas fritas', 'Masa de 24 horas, fritas al momento')], [
      it('f1', 'Montanara', 'Pomodoro, parmigiano, basilico', 6, ['glutine', 'latte'], ('Montanara', 'Tomato, parmesan, basil'), ('Montanara', 'Tomate, parmesan, basilic'), ('Montanara', 'Tomate, parmesano, albahaca'), diet='veg', flags=['consigliato']),
      it('f2', 'Ripieno classico', 'Ricotta, cicoli, provola, pepe', 7, ['glutine', 'latte'], ('Classic filled', 'Ricotta, pork cracklings, provola, pepper'), ('Fourrée classique', 'Ricotta, grattons, provola, poivre'), ('Rellena clásica', 'Ricotta, chicharrones, provola, pimienta')),
      it('f3', 'Scarola', 'Scarola, olive, capperi, uvetta', 7, ['glutine'], ('Escarole', 'Escarole, olives, capers, raisins'), ('Scarole', 'Scarole, olives, câpres, raisins secs'), ('Escarola', 'Escarola, aceitunas, alcaparras, pasas'), diet='vegan'),
    ]),
    sec('cuoppo', 'Il cuoppo', 'Il cono di carta del fritto napoletano', [('The cuoppo', 'Neapolitan fried food in a paper cone'), ('Le cuoppo', 'Le cornet en papier de la friture napolitaine'), ('El cuoppo', 'El cucurucho de papel de la fritura napolitana')], [
      it('c1', 'Cuoppo di terra', 'Crocchè, arancini, zeppoline, frittatina', 8, ['glutine', 'latte', 'uova'], ('Land cuoppo', 'Croquettes, arancini, dough balls, pasta frittata'), ('Cuoppo de la terre', 'Croquettes, arancini, beignets, frittatina'), ('Cuoppo de tierra', 'Croquetas, arancini, buñuelos, frittatina'), flags=['consigliato']),
      it('c2', 'Cuoppo di mare', 'Alici, calamari, gamberi', 12, ['glutine', 'pesce', 'molluschi', 'crostacei'], ('Sea cuoppo', 'Anchovies, squid, prawns'), ('Cuoppo de la mer', 'Anchois, calamars, crevettes'), ('Cuoppo de mar', 'Boquerones, calamares, gambas')),
      it('c3', 'Frittatina di pasta', 'Bucatini, besciamella, piselli', 4, ['glutine', 'latte', 'uova'], ('Pasta frittata', 'Bucatini, béchamel, peas'), ('Frittatina de pâtes', 'Bucatini, béchamel, petits pois'), ('Frittatina de pasta', 'Bucatini, bechamel, guisantes')),
    ]),
    sec('bibite', 'Da bere', '', [('Drinks', ''), ('Boissons', ''), ('Bebidas', '')], [
      it('b1', 'Birra Peroni', 'Bottiglia 0,33 l', 3, ['glutine'], ('Peroni beer', 'Bottle 0.33 l'), ('Bière Peroni', 'Bouteille 0,33 l'), ('Cerveza Peroni', 'Botella 0,33 l')),
      it('b2', 'Limonata', 'Limoni di Sorrento', 3.5, [], ('Lemonade', 'Sorrento lemons'), ('Citronnade', 'Citrons de Sorrente'), ('Limonada', 'Limones de Sorrento')),
    ]),
  ]))

# ------------------------------------------------------------------ chiosco al mare (mdc-019 «La Piadaia»)
save('chiosco', venue('la-piadaia', 'La Piadaia', 'Cesenatico', 'Chiosco di piadine sul mare', 'Piadina, ombrellone e un tuffo prima del caffè.', 'Mag–Set 10–1',
  'Lungomare Carducci, bagno 41',
  ['Beach piadina kiosk', 'Kiosque à piadine sur la plage', 'Quiosco de piadinas en la playa'],
  ['Piadina, a beach umbrella and a swim before coffee.', 'Piadina, parasol et une baignade avant le café.', 'Piadina, sombrilla y un baño antes del café.'],
  ['May–Sep 10 am–1 am', 'Mai–sept 10h–1h', 'May–sep 10–1 h'],
  [
    sec('piadine', 'Piadine', 'Cotte sul testo davanti a te', [('Piadinas', 'Cooked on the griddle in front of you'), ('Piadine', 'Cuites sur le testo devant vous'), ('Piadinas', 'Cocidas en el testo delante de ti')], [
      it('p1', 'Bagnina', 'Squacquerone, rucola, pomodorini', 7, ['glutine', 'latte'], ('Lifeguard', 'Squacquerone cheese, rocket, cherry tomatoes'), ('Maître-nageuse', 'Squacquerone, roquette, tomates cerises'), ('Socorrista', 'Squacquerone, rúcula, tomatitos'), diet='veg', flags=['consigliato']),
      it('p2', 'Pescatora', 'Sardoncini alla griglia, cipolla, radicchio', 9, ['glutine', 'pesce'], ('Fisherwoman', 'Grilled sardines, onion, radicchio'), ('Pêcheuse', 'Sardines grillées, oignon, trévise'), ('Pescadora', 'Sardinas a la parrilla, cebolla, radicchio')),
      it('p3', 'Mora', 'Mora romagnola, scalogno, fichi', 9, ['glutine'], ('Mora', 'Mora romagnola ham, shallot, figs'), ('Mora', 'Jambon de mora romagnola, échalote, figues'), ('Mora', 'Jamón de mora romagnola, chalota, higos'), flags=['stagione']),
    ]),
    sec('freddo', 'Freschi', 'Dal frigo del chiosco', [('Cold', 'From the kiosk fridge'), ('Frais', 'Du frigo du kiosque'), ('Frescos', 'De la nevera del quiosco')], [
      it('f1', 'Granita al limone', 'Limoni di Siracusa', 3.5, [], ('Lemon granita', 'Syracuse lemons'), ('Granité au citron', 'Citrons de Syracuse'), ('Granizado de limón', 'Limones de Siracusa'), diet='vegan'),
      it('f2', 'Anguria a fette', 'Due fette', 3, [], ('Watermelon slices', 'Two slices'), ('Tranches de pastèque', 'Deux tranches'), ('Sandía en rodajas', 'Dos rodajas'), diet='vegan'),
      it('f3', 'Sangiovese fresco', 'Calice', 4.5, ['solfiti'], ('Chilled Sangiovese', 'Glass'), ('Sangiovese frais', 'Verre'), ('Sangiovese fresco', 'Copa')),
    ]),
  ]))

# ------------------------------------------------------------------ caffè storico (mdc-020 «Zucchero Velo»)
save('caffe-storico', venue('zucchero-velo', 'Zucchero Velo', 'Torino', 'Caffè storico dal 1903', 'Cioccolata in tazza, specchi dorati e torte di casa.', 'Tutti i giorni 8–20',
  'Piazza Carignano 4',
  ['Historic café since 1903', 'Café historique depuis 1903', 'Café histórico desde 1903'],
  ['Hot chocolate, gilded mirrors and home-made cakes.', 'Chocolat chaud, miroirs dorés et gâteaux maison.', 'Chocolate a la taza, espejos dorados y tartas caseras.'],
  ['Every day 8 am–8 pm', 'Tous les jours 8h–20h', 'Todos los días 8–20 h'],
  [
    sec('tazza', 'In tazza', 'La specialità del caffè', [('In the cup', 'The café’s speciality'), ('En tasse', 'La spécialité du café'), ('En taza', 'La especialidad del café')], [
      it('t1', 'Bicerin', 'Caffè, cioccolato e crema di latte', 6, ['latte'], ('Bicerin', 'Coffee, chocolate and cream'), ('Bicerin', 'Café, chocolat et crème de lait'), ('Bicerin', 'Café, chocolate y crema de leche'), flags=['consigliato']),
      it('t2', 'Cioccolata calda', 'Fondente 70%, panna a parte', 5.5, ['latte'], ('Hot chocolate', '70% dark, cream on the side'), ('Chocolat chaud', 'Noir 70 %, chantilly à part'), ('Chocolate caliente', 'Negro 70%, nata aparte')),
      it('t3', 'Tè del pomeriggio', 'Miscela della casa, limone o latte', 4.5, [], ('Afternoon tea', 'House blend, lemon or milk'), ('Thé de l’après-midi', 'Mélange maison, citron ou lait'), ('Té de la tarde', 'Mezcla de la casa, limón o leche')),
    ]),
    sec('torte', 'Torte', 'Una fetta', [('Cakes', 'A slice'), ('Gâteaux', 'Une part'), ('Tartas', 'Una porción')], [
      it('d1', 'Torta gianduia', 'Nocciole del Piemonte e cacao', 5.5, ['glutine', 'uova', 'latte', 'frutta'], ('Gianduia cake', 'Piedmont hazelnuts and cocoa'), ('Gâteau gianduja', 'Noisettes du Piémont et cacao'), ('Tarta gianduia', 'Avellanas del Piamonte y cacao'), diet='veg', flags=['consigliato']),
      it('d2', 'Sacher', 'Albicocca e glassa al cioccolato', 5.5, ['glutine', 'uova', 'latte'], ('Sacher', 'Apricot and chocolate glaze'), ('Sacher', 'Abricot et glaçage au chocolat'), ('Sacher', 'Albaricoque y glaseado de chocolate'), diet='veg'),
      it('d3', 'Bonet', 'Amaretti, cacao, caramello', 5, ['uova', 'latte', 'frutta', 'glutine'], ('Bonet', 'Amaretti, cocoa, caramel'), ('Bonet', 'Amaretti, cacao, caramel'), ('Bonet', 'Amaretti, cacao, caramelo'), diet='veg'),
    ]),
    sec('salato', 'Salato', 'Fino alle 15', [('Savoury', 'Until 3 pm'), ('Salé', 'Jusqu’à 15h'), ('Salado', 'Hasta las 15')], [
      it('s1', 'Tramezzino', 'Tonno, uovo e capperi', 4, ['glutine', 'pesce', 'uova'], ('Tramezzino', 'Tuna, egg and capers'), ('Tramezzino', 'Thon, œuf et câpres'), ('Tramezzino', 'Atún, huevo y alcaparras')),
      it('s2', 'Vitello tonnato', 'Salsa tonnata alla piemontese', 12, ['pesce', 'uova'], ('Vitello tonnato', 'Piedmont-style tuna sauce'), ('Vitello tonnato', 'Sauce au thon à la piémontaise'), ('Vitello tonnato', 'Salsa de atún al estilo piamontés')),
    ]),
  ]))

# ------------------------------------------------------------------ birrificio (mdc-021 «The Copper Fox»)
save('birrificio', venue('copper-fox', 'The Copper Fox', 'Milano', 'Birrificio artigianale', 'Le nostre birre, dal tino al bicchiere in dieci metri.', 'Mar–Dom 17–1',
  'Via Tortona 33',
  ['Craft brewery', 'Brasserie artisanale', 'Cervecería artesanal'],
  ['Our beers, from the tank to your glass in ten metres.', 'Nos bières, de la cuve au verre en dix mètres.', 'Nuestras cervezas, del tanque al vaso en diez metros.'],
  ['Tue–Sun 5 pm–1 am', 'Mar–dim 17h–1h', 'Mar–dom 17–1 h'],
  [
    sec('nostre', 'Le nostre birre', 'Prodotte qui · 0,4 l', [('Our beers', 'Brewed here · 0.4 l'), ('Nos bières', 'Brassées ici · 0,4 l'), ('Nuestras cervezas', 'Elaboradas aquí · 0,4 l')], [
      it('b1', 'Copper Ale', 'Amber ale · 5,4% · amaro medio', 6, ['glutine'], ('Copper Ale', 'Amber ale · 5.4% · medium bitter'), ('Copper Ale', 'Amber ale · 5,4 % · amertume moyenne'), ('Copper Ale', 'Amber ale · 5,4% · amargor medio'), flags=['consigliato']),
      it('b2', 'Fox Weiss', 'Weizen · 5% · banana e chiodi di garofano', 6, ['glutine'], ('Fox Weiss', 'Weizen · 5% · banana and clove'), ('Fox Weiss', 'Weizen · 5 % · banane et clou de girofle'), ('Fox Weiss', 'Weizen · 5% · plátano y clavo')),
      it('b3', 'Navigli IPA', 'West coast IPA · 6,8% · molto amara', 7, ['glutine'], ('Navigli IPA', 'West coast IPA · 6.8% · very bitter'), ('Navigli IPA', 'West coast IPA · 6,8 % · très amère'), ('Navigli IPA', 'West coast IPA · 6,8% · muy amarga'), flags=['novita']),
      it('b4', 'Ruggine', 'Porter affumicata · 6,2%', 6.5, ['glutine'], ('Ruggine', 'Smoked porter · 6.2%'), ('Ruggine', 'Porter fumée · 6,2 %'), ('Ruggine', 'Porter ahumada · 6,2%')),
    ]),
    sec('assaggi', 'Da mangiare con la birra', '', [('Food to go with beer', ''), ('À manger avec la bière', ''), ('Para comer con la cerveza', '')], [
      it('m1', 'Pretzel', 'Senape alla birra', 4, ['glutine', 'senape'], ('Pretzel', 'Beer mustard'), ('Bretzel', 'Moutarde à la bière'), ('Pretzel', 'Mostaza a la cerveza'), diet='vegan'),
      it('m2', 'Tagliere del birrificio', 'Salumi, formaggi, giardiniera', 16, ['latte', 'solfiti'], ('Brewery board', 'Cured meats, cheeses, pickled vegetables'), ('Planche de la brasserie', 'Charcuterie, fromages, légumes au vinaigre'), ('Tabla de la cervecería', 'Embutidos, quesos, encurtidos'), flags=['consigliato']),
      it('m3', 'Stinco alla birra', 'Patate al forno', 18, ['glutine', 'sedano'], ('Beer-braised pork shank', 'Roast potatoes'), ('Jarret à la bière', 'Pommes de terre au four'), ('Codillo a la cerveza', 'Patatas al horno')),
    ]),
  ],
  note='Visita al birrificio ogni sabato alle 17, con **degustazione** di quattro birre.',
  ntr=['Brewery tour every Saturday at 5 pm, with a **tasting** of four beers.', 'Visite de la brasserie chaque samedi à 17h, avec **dégustation** de quatre bières.', 'Visita a la cervecería cada sábado a las 17, con **cata** de cuatro cervezas.']))

# ------------------------------------------------------------------ izakaya (mdc-015 «Sakura»)
save('izakaya', venue('sakura', 'Sakura', 'Milano', 'Sushi e izakaya', 'Sushi, ramen e gyoza come in una sera a Shibuya.', 'Mar–Dom 18:30–24',
  'Via Paolo Sarpi 22',
  ['Sushi and izakaya', 'Sushi et izakaya', 'Sushi e izakaya'],
  ['Sushi, ramen and gyoza like a night out in Shibuya.', 'Sushi, ramen et gyoza comme un soir à Shibuya.', 'Sushi, ramen y gyozas como una noche en Shibuya.'],
  ['Tue–Sun 6:30 pm–midnight', 'Mar–dim 18h30–24h', 'Mar–dom 18:30–24 h'],
  [
    sec('sushi', 'Sushi', 'Tagliato al banco', [('Sushi', 'Cut at the counter'), ('Sushi', 'Découpé au comptoir'), ('Sushi', 'Cortado en la barra')], [
      it('s1', 'Nigiri di salmone', 'Due pezzi, salmone scottato', 5, ['pesce'], ('Salmon nigiri', 'Two pieces, seared salmon'), ('Nigiri au saumon', 'Deux pièces, saumon snacké'), ('Nigiri de salmón', 'Dos piezas, salmón marcado'), flags=['consigliato']),
      it('s2', 'Dragon roll', 'Tempura di gambero, avocado, salsa teriyaki', 14, ['crostacei', 'glutine', 'soia', 'sesamo', 'uova'], ('Dragon roll', 'Prawn tempura, avocado, teriyaki sauce'), ('Dragon roll', 'Tempura de crevette, avocat, sauce teriyaki'), ('Dragon roll', 'Tempura de gamba, aguacate, salsa teriyaki')),
      it('s3', 'Hosomaki di cetriolo', 'Sei pezzi', 4, ['sesamo'], ('Cucumber hosomaki', 'Six pieces'), ('Hosomaki au concombre', 'Six pièces'), ('Hosomaki de pepino', 'Seis piezas'), diet='vegan'),
    ]),
    sec('ramen', 'Ramen', 'Brodo cotto 12 ore', [('Ramen', 'Broth simmered for 12 hours'), ('Ramen', 'Bouillon mijoté 12 heures'), ('Ramen', 'Caldo cocinado 12 horas')], [
      it('r1', 'Tonkotsu', 'Maiale, uovo marinato, cipollotto', 15, ['glutine', 'uova', 'soia', 'sesamo'], ('Tonkotsu', 'Pork, marinated egg, spring onion'), ('Tonkotsu', 'Porc, œuf mariné, cébette'), ('Tonkotsu', 'Cerdo, huevo marinado, cebolleta'), flags=['consigliato']),
      it('r2', 'Miso piccante', 'Tofu, mais, olio al peperoncino', 14, ['glutine', 'soia', 'sesamo'], ('Spicy miso', 'Tofu, corn, chilli oil'), ('Miso épicé', 'Tofu, maïs, huile pimentée'), ('Miso picante', 'Tofu, maíz, aceite de guindilla'), diet='vegan', spicy=True),
    ]),
    sec('izakaya', 'Izakaya', 'Da dividere', [('Izakaya', 'To share'), ('Izakaya', 'À partager'), ('Izakaya', 'Para compartir')], [
      it('i1', 'Gyoza', 'Cinque ravioli di maiale alla piastra', 7, ['glutine', 'soia', 'sesamo'], ('Gyoza', 'Five pan-fried pork dumplings'), ('Gyoza', 'Cinq raviolis de porc grillés'), ('Gyozas', 'Cinco empanadillas de cerdo a la plancha')),
      it('i2', 'Edamame', 'Sale grosso', 4.5, ['soia'], ('Edamame', 'Coarse salt'), ('Edamame', 'Gros sel'), ('Edamame', 'Sal gruesa'), diet='vegan'),
      it('i3', 'Karaage', 'Pollo fritto, maionese al lime', 8, ['glutine', 'uova', 'soia'], ('Karaage', 'Fried chicken, lime mayo'), ('Karaage', 'Poulet frit, mayonnaise au citron vert'), ('Karaage', 'Pollo frito, mayonesa de lima'), flags=['novita']),
    ]),
  ]))

print('ok', sorted(os.listdir(OUT)))
