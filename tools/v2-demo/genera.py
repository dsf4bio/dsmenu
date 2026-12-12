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
            'facebook': 'https://facebook.com/example', 'whatsapp': '+39 000 000 0000',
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

# ------------------------------------------------------------------ menu corposi (piadina, kebab, sushi, burger, pasticceria, pub, ristorante, pesce-fine)
import ricchi
ricchi.build(venue, save)
