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
print('ok', sorted(os.listdir(OUT)))
