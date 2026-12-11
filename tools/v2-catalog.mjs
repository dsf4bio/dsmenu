// =====================================================================
// Catalogo dei modelli v2 per dsfabio.com e per il gestionale: i testi di
// vetrina nelle 6 lingue del sito (it, en, es, pt, de, fr), il gruppo della
// pagina Modelli, i colori dei QR e i campi dell'editor del gestionale.
// Usato da tools/v2-sync.mjs. La grafica dei modelli è in engine/themes.js.
// =====================================================================
import fs from 'node:fs';

// i 21 modelli storici rifatti (testi in tools/v2-catalog-storici.json)
const STORICI = JSON.parse(fs.readFileSync(new URL('./v2-catalog-storici.json', import.meta.url), 'utf8'));

export const CATALOG = {
  'mdc-101': {
    group: 'ristorante', emoji: '🍝', bg: 'linear-gradient(160deg,#e8dfcf,#f2ece1 55%,#a9351a)', qr: ['#1d1915', '#a9351a'],
    uses: ['subtitle', 'spicy', 'new', 'hours', 'tasting', 'note'],
    short: { it: 'osteria e trattoria, menu in 4 lingue', en: 'osteria and trattoria, menu in 4 languages', es: 'osteria y trattoria, menú en 4 idiomas', pt: 'osteria e trattoria, menu em 4 línguas', de: 'Osteria und Trattoria, Karte in 4 Sprachen', fr: 'osteria et trattoria, menu en 4 langues' },
    desc: {
      it: 'Osteria e trattoria: il menu composto come una carta stampata, con filtri per allergeni, ricerca e il menu in quattro lingue (italiano, francese, inglese, spagnolo).',
      en: 'Osteria and trattoria: the menu set like a printed card, with allergen filters, search and the menu in four languages (Italian, French, English, Spanish).',
      es: 'Osteria y trattoria: el menú compuesto como una carta impresa, con filtros de alérgenos, búsqueda y el menú en cuatro idiomas (italiano, francés, inglés, español).',
      pt: 'Osteria e trattoria: o menu composto como uma carta impressa, com filtros de alergénios, pesquisa e o menu em quatro línguas (italiano, francês, inglês, espanhol).',
      de: 'Osteria und Trattoria: die Speisekarte gesetzt wie eine gedruckte Karte, mit Allergenfilter, Suche und der Karte in vier Sprachen (Italienisch, Französisch, Englisch, Spanisch).',
      fr: 'Osteria et trattoria : le menu composé comme une carte imprimée, avec filtres d’allergènes, recherche et le menu en quatre langues (italien, français, anglais, espagnol).',
    },
    tags: { it: ['Osteria', 'Trattoria', '4 lingue'], en: ['Osteria', 'Trattoria', '4 languages'], es: ['Osteria', 'Trattoria', '4 idiomas'], pt: ['Osteria', 'Trattoria', '4 línguas'], de: ['Osteria', 'Trattoria', '4 Sprachen'], fr: ['Osteria', 'Trattoria', '4 langues'] },
  },
  'mdc-102': {
    group: 'pizzeria', emoji: '🍕', bg: 'linear-gradient(160deg,#c9241a,#e8501f 55%,#fbf5ea)', qr: ['#c9241a', '#1d5a34'],
    uses: ['subtitle', 'spicy', 'new', 'note'],
    short: { it: 'pizzeria, forno a legna, menu in 4 lingue', en: 'pizzeria, wood-fired oven, menu in 4 languages', es: 'pizzería, horno de leña, menú en 4 idiomas', pt: 'pizzaria, forno a lenha, menu em 4 línguas', de: 'Pizzeria, Holzofen, Karte in 4 Sprachen', fr: 'pizzeria, four à bois, menu en 4 langues' },
    desc: {
      it: 'Pizzeria napoletana: in testata la bocca del forno a legna nel muro di mattoni, con il nome dentro il fuoco; sotto, rosso pomodoro e bianco farina.',
      en: 'Neapolitan pizzeria: the header is the mouth of a wood-fired oven in a brick wall, with the name inside the fire; below, tomato red and flour white.',
      es: 'Pizzería napolitana: en la cabecera, la boca del horno de leña en un muro de ladrillo, con el nombre dentro del fuego; debajo, rojo tomate y blanco harina.',
      pt: 'Pizzaria napolitana: no cabeçalho, a boca do forno a lenha numa parede de tijolo, com o nome dentro do fogo; em baixo, vermelho tomate e branco farinha.',
      de: 'Neapolitanische Pizzeria: im Kopf die Öffnung des Holzofens in einer Ziegelwand, der Name im Feuer; darunter Tomatenrot und Mehlweiß.',
      fr: 'Pizzeria napolitaine : en en-tête, la bouche du four à bois dans un mur de briques, le nom dans le feu ; en dessous, rouge tomate et blanc farine.',
    },
    tags: { it: ['Pizzeria', 'Forno a legna', '4 lingue'], en: ['Pizzeria', 'Wood-fired oven', '4 languages'], es: ['Pizzería', 'Horno de leña', '4 idiomas'], pt: ['Pizzaria', 'Forno a lenha', '4 línguas'], de: ['Pizzeria', 'Holzofen', '4 Sprachen'], fr: ['Pizzeria', 'Four à bois', '4 langues'] },
  },
  'mdc-103': {
    group: 'bar', emoji: '🍸', bg: 'radial-gradient(70% 60% at 50% 20%,#3a3220,#0e1118 70%)', qr: ['#0e1118', '#c9a45c'],
    uses: ['subtitle', 'new', 'hours', 'note'],
    short: { it: 'cocktail bar, art déco, menu in 4 lingue', en: 'cocktail bar, art deco, menu in 4 languages', es: 'coctelería, art déco, menú en 4 idiomas', pt: 'bar de cocktails, art déco, menu em 4 línguas', de: 'Cocktailbar, Art déco, Karte in 4 Sprachen', fr: 'bar à cocktails, art déco, menu en 4 langues' },
    desc: {
      it: 'Cocktail bar e wine bar: blu notte e ottone, impaginazione centrata in stile art déco, drink uno sotto l’altro come una carta stampata, menu in quattro lingue.',
      en: 'Cocktail bar and wine bar: midnight blue and brass, centred art deco layout, drinks listed like a printed card, menu in four languages.',
      es: 'Coctelería y bar de vinos: azul noche y latón, composición centrada estilo art déco, bebidas una debajo de otra como una carta impresa, menú en cuatro idiomas.',
      pt: 'Bar de cocktails e de vinhos: azul-noite e latão, composição centrada em estilo art déco, bebidas umas por baixo das outras como numa carta impressa, menu em quatro línguas.',
      de: 'Cocktailbar und Weinbar: Nachtblau und Messing, zentriertes Art-déco-Layout, Drinks untereinander wie auf einer gedruckten Karte, Karte in vier Sprachen.',
      fr: 'Bar à cocktails et bar à vins : bleu nuit et laiton, mise en page centrée style art déco, cocktails les uns sous les autres comme une carte imprimée, menu en quatre langues.',
    },
    tags: { it: ['Cocktail bar', 'Wine bar', '4 lingue'], en: ['Cocktail bar', 'Wine bar', '4 languages'], es: ['Coctelería', 'Bar de vinos', '4 idiomas'], pt: ['Bar de cocktails', 'Bar de vinhos', '4 línguas'], de: ['Cocktailbar', 'Weinbar', '4 Sprachen'], fr: ['Bar à cocktails', 'Bar à vins', '4 langues'] },
  },
  'mdc-104': {
    group: 'sushi', emoji: '🍣', bg: 'linear-gradient(160deg,#f6f3ec,#ebe6da 60%,#c4342a)', qr: ['#16130f', '#c4342a'],
    uses: ['subtitle', 'spicy', 'new', 'hours', 'note'],
    short: { it: 'sushi, essenziale giapponese, menu in 4 lingue', en: 'sushi, Japanese minimal, menu in 4 languages', es: 'sushi, minimalismo japonés, menú en 4 idiomas', pt: 'sushi, minimalismo japonês, menu em 4 línguas', de: 'Sushi, japanisch-minimal, Karte in 4 Sprachen', fr: 'sushi, épuré japonais, menu en 4 langues' },
    desc: {
      it: 'Sushi e cucina giapponese: carta di riso, inchiostro e un timbro rosso, tanto spazio vuoto e titoli in verticale sugli schermi larghi. Menu in quattro lingue.',
      en: 'Sushi and Japanese cooking: rice paper, ink and a red seal, lots of white space and vertical headings on wide screens. Menu in four languages.',
      es: 'Sushi y cocina japonesa: papel de arroz, tinta y un sello rojo, mucho espacio en blanco y títulos en vertical en pantallas anchas. Menú en cuatro idiomas.',
      pt: 'Sushi e cozinha japonesa: papel de arroz, tinta e um carimbo vermelho, muito espaço em branco e títulos na vertical em ecrãs largos. Menu em quatro línguas.',
      de: 'Sushi und japanische Küche: Reispapier, Tusche und ein roter Stempel, viel Weißraum und senkrechte Überschriften auf breiten Bildschirmen. Karte in vier Sprachen.',
      fr: 'Sushi et cuisine japonaise : papier de riz, encre et un sceau rouge, beaucoup de blanc et des titres verticaux sur grand écran. Menu en quatre langues.',
    },
    tags: { it: ['Sushi', 'Giapponese', '4 lingue'], en: ['Sushi', 'Japanese', '4 languages'], es: ['Sushi', 'Japonés', '4 idiomas'], pt: ['Sushi', 'Japonês', '4 línguas'], de: ['Sushi', 'Japanisch', '4 Sprachen'], fr: ['Sushi', 'Japonais', '4 langues'] },
  },
  'mdc-105': {
    group: 'burger', emoji: '🍔', bg: 'linear-gradient(160deg,#ffd84a,#ff5a1f)', qr: ['#111111', '#ff5a1f'],
    uses: ['subtitle', 'spicy', 'new', 'note'],
    short: { it: 'hamburgeria, neo-brutalista, menu in 4 lingue', en: 'burger bar, neo-brutalist, menu in 4 languages', es: 'hamburguesería, neobrutalista, menú en 4 idiomas', pt: 'hamburgueria, neobrutalista, menu em 4 línguas', de: 'Burgerladen, neo-brutalistisch, Karte in 4 Sprachen', fr: 'burger, néo-brutaliste, menu en 4 langues' },
    desc: {
      it: 'Hamburgeria e street food: giallo pieno, bordi neri spessi, schede che si sollevano al tocco ed etichette storte come adesivi. Menu in quattro lingue.',
      en: 'Burger bar and street food: bold yellow, thick black borders, cards that lift when tapped and labels stuck on like stickers. Menu in four languages.',
      es: 'Hamburguesería y street food: amarillo intenso, bordes negros gruesos, fichas que se levantan al tocarlas y etiquetas torcidas como pegatinas. Menú en cuatro idiomas.',
      pt: 'Hamburgueria e street food: amarelo forte, contornos pretos grossos, cartões que se levantam ao toque e etiquetas tortas como autocolantes. Menu em quatro línguas.',
      de: 'Burgerladen und Streetfood: kräftiges Gelb, dicke schwarze Ränder, Karten, die sich beim Antippen heben, und schief geklebte Etiketten wie Sticker. Karte in vier Sprachen.',
      fr: 'Burger et street food : jaune franc, bordures noires épaisses, fiches qui se soulèvent au toucher et étiquettes de travers comme des autocollants. Menu en quatre langues.',
    },
    tags: { it: ['Burger', 'Street food', '4 lingue'], en: ['Burgers', 'Street food', '4 languages'], es: ['Hamburguesas', 'Street food', '4 idiomas'], pt: ['Hambúrgueres', 'Street food', '4 línguas'], de: ['Burger', 'Streetfood', '4 Sprachen'], fr: ['Burgers', 'Street food', '4 langues'] },
  },
  'mdc-106': {
    group: 'bar', emoji: '🥐', bg: 'linear-gradient(160deg,#f9ece8,#dcead4 55%,#b23f5a)', qr: ['#3a2924', '#b23f5a'],
    uses: ['subtitle', 'new', 'hours', 'note'],
    short: { it: 'bar pasticceria, pastello, menu in 4 lingue', en: 'café and pastry shop, pastel, menu in 4 languages', es: 'cafetería pastelería, pastel, menú en 4 idiomas', pt: 'pastelaria café, pastel, menu em 4 línguas', de: 'Café-Konditorei, Pastell, Karte in 4 Sprachen', fr: 'café pâtisserie, pastel, menu en 4 langues' },
    desc: {
      it: 'Bar, pasticceria e caffetteria: rosa cipria, pistacchio e cacao, schede ad arco come le vetrine, sezioni con orari (colazione, aperitivo). Menu in quattro lingue.',
      en: 'Café, pastry shop and coffee bar: powder pink, pistachio and cocoa, arched cards like shop windows, sections with opening times (breakfast, aperitivo). Menu in four languages.',
      es: 'Bar, pastelería y cafetería: rosa empolvado, pistacho y cacao, fichas en arco como escaparates, secciones con horarios (desayuno, aperitivo). Menú en cuatro idiomas.',
      pt: 'Café, pastelaria e cafetaria: rosa-pó, pistácio e cacau, cartões em arco como montras, secções com horários (pequeno-almoço, aperitivo). Menu em quatro línguas.',
      de: 'Café, Konditorei und Kaffeebar: Puderrosa, Pistazie und Kakao, Karten mit Bogen wie Schaufenster, Bereiche mit Uhrzeiten (Frühstück, Aperitif). Karte in vier Sprachen.',
      fr: 'Café, pâtisserie et salon de thé : rose poudré, pistache et cacao, fiches en arche comme des vitrines, rubriques avec horaires (petit-déjeuner, apéritif). Menu en quatre langues.',
    },
    tags: { it: ['Bar', 'Pasticceria', '4 lingue'], en: ['Café', 'Pastry shop', '4 languages'], es: ['Cafetería', 'Pastelería', '4 idiomas'], pt: ['Café', 'Pastelaria', '4 línguas'], de: ['Café', 'Konditorei', '4 Sprachen'], fr: ['Café', 'Pâtisserie', '4 langues'] },
  },
  ...STORICI,
};

// gruppi della pagina Modelli di dsfabio.com (le etichette sono già tradotte nel sito)
export const GROUP_LABEL = {
  ristorante: '🍷 Ristoranti e trattorie', pizzeria: '🍕 Pizzerie', sushi: '🐟 Pesce e sushi', burger: '🍔 Hamburgerie',
  street: '🥙 Piadine e kebab', bar: '🍺 Bar, pub e caffetterie', bistrot: '🥗 Bistrot',
};
