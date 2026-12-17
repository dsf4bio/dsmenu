// =====================================================================
// Scritte fisse dei menu v2 nelle quattro lingue (it, fr, en, es).
// Una chiave per ogni scritta: i temi non contengono testo, solo chiavi.
// tests/v2-i18n.test.mjs controlla che ogni lingua abbia tutte le chiavi.
// =====================================================================

export const UI_LANGS = ['it', 'fr', 'en', 'es'];

/** Nome di ogni lingua scritto nella lingua stessa (selettore). */
export const LANG_NAMES = { it: 'Italiano', fr: 'Français', en: 'English', es: 'Español' };

/** Lingua del menu del locale (it, en, es, pt, de, fr nel gestionale) → una delle quattro. */
export function baseLang(l) {
  if (UI_LANGS.includes(l)) return l;
  if (l === 'pt') return 'es';
  return l ? 'en' : 'it';
}

export const ALLERGEN_KEYS = ['glutine', 'crostacei', 'uova', 'pesce', 'arachidi', 'soia', 'latte',
  'frutta', 'sedano', 'senape', 'sesamo', 'solfiti', 'lupini', 'molluschi'];

export const ALLERGEN_NAMES = {
  it: { glutine: 'Glutine', crostacei: 'Crostacei', uova: 'Uova', pesce: 'Pesce', arachidi: 'Arachidi', soia: 'Soia', latte: 'Latte',
    frutta: 'Frutta a guscio', sedano: 'Sedano', senape: 'Senape', sesamo: 'Sesamo', solfiti: 'Solfiti', lupini: 'Lupini', molluschi: 'Molluschi' },
  fr: { glutine: 'Gluten', crostacei: 'Crustacés', uova: 'Œufs', pesce: 'Poisson', arachidi: 'Arachides', soia: 'Soja', latte: 'Lait',
    frutta: 'Fruits à coque', sedano: 'Céleri', senape: 'Moutarde', sesamo: 'Sésame', solfiti: 'Sulfites', lupini: 'Lupin', molluschi: 'Mollusques' },
  en: { glutine: 'Gluten', crostacei: 'Crustaceans', uova: 'Eggs', pesce: 'Fish', arachidi: 'Peanuts', soia: 'Soy', latte: 'Milk',
    frutta: 'Tree nuts', sedano: 'Celery', senape: 'Mustard', sesamo: 'Sesame', solfiti: 'Sulphites', lupini: 'Lupin', molluschi: 'Molluscs' },
  es: { glutine: 'Gluten', crostacei: 'Crustáceos', uova: 'Huevos', pesce: 'Pescado', arachidi: 'Cacahuetes', soia: 'Soja', latte: 'Leche',
    frutta: 'Frutos de cáscara', sedano: 'Apio', senape: 'Mostaza', sesamo: 'Sésamo', solfiti: 'Sulfitos', lupini: 'Altramuces', molluschi: 'Moluscos' },
};

// {n} {x} {lang}: valori inseriti dal motore
export const T = {
  it: {
    skip: 'Vai al menu', sections: 'Sezioni del menu', menu: 'Menu', search: 'Cerca', searchLabel: 'Cerca nel menu',
    searchPh: 'Un piatto o un ingrediente…', filters: 'Esigenze', filtersTitle: 'Le tue esigenze',
    filtersHint: 'Scegli cosa evitare: vedrai solo i piatti adatti. Per allergie gravi chiedi sempre conferma al personale.',
    avoid: 'Senza', diet: 'Alimentazione', vegetarian: 'Vegetariano', vegan: 'Vegano', spicy: 'Piccante',
    hidden1: '1 piatto nascosto', hiddenN: '{n} piatti nascosti', showAll: 'Mostra tutto', apply: 'Vedi i piatti', reset: 'Azzera',
    noResults: 'Nessun piatto corrisponde. Prova a togliere un filtro o chiedi al personale.',
    close: 'Chiudi', allergens: 'Allergeni', noAllergens: 'Nessun allergene dichiarato', details: 'Dettagli',
    add: 'Aggiungi alla mia scelta', added: 'Nella tua scelta', remove: 'Togli', myList: 'La mia scelta',
    myListEmpty: 'Non hai ancora scelto nulla. Tocca + accanto ai piatti.', total: 'Totale indicativo',
    showWaiter: 'Mostra questa schermata al personale per ordinare. Il menu non invia ordini.', clear: 'Svuota',
    now: 'Ora in servizio', language: 'Lingua', readIn: 'Leggi il menu in italiano', original: 'Testo originale',
    soldout: 'Esaurito', novita: 'Novità', offerta: 'In offerta', consigliato: 'Consigliato', stagione: 'Di stagione', esaurito: 'Esaurito',
    tasting: 'Percorso', perPerson: 'a persona', note: 'Da sapere',
    tel: 'Tel.', call: 'Chiama', where: 'Dove siamo', review: 'Lascia una recensione', web: 'Sito web', contacts: 'Contatti', vat: 'P.IVA',
    follow: 'Seguici', info: 'Informazioni', share: 'Condividi il menu', copyLink: 'Copia link',
    linkCopied: 'Link copiato', copyFailed: 'Impossibile copiare automaticamente. Seleziona e copia il link.',
    al: 'Allergeni (Reg. UE 1169/2011): gli allergeni sono indicati per ogni piatto. Se hai allergie o intolleranze alimentari chiedi sempre al personale prima di ordinare: i piatti possono contenere tracce di altri allergeni per contaminazione durante la preparazione.',
    by: 'Menu digitale by', want: 'Lo vuoi per il tuo locale?', privacy: 'Privacy',
    desc: 'Il menu di {name}{city}: piatti, prezzi e allergeni sempre aggiornati.', in: ' a ',
    preview: 'ANTEPRIMA · versione {n} non ancora pubblicata', items1: '1 proposta', itemsN: '{n} proposte',
  },
  fr: {
    skip: 'Aller au menu', sections: 'Sections du menu', menu: 'Menu', search: 'Chercher', searchLabel: 'Chercher dans le menu',
    searchPh: 'Un plat ou un ingrédient…', filters: 'Besoins', filtersTitle: 'Vos besoins',
    filtersHint: 'Choisissez ce qu’il faut éviter : seuls les plats adaptés resteront visibles. En cas d’allergie grave, demandez toujours confirmation au personnel.',
    avoid: 'Sans', diet: 'Régime', vegetarian: 'Végétarien', vegan: 'Végan', spicy: 'Piquant',
    hidden1: '1 plat masqué', hiddenN: '{n} plats masqués', showAll: 'Tout afficher', apply: 'Voir les plats', reset: 'Réinitialiser',
    noResults: 'Aucun plat ne correspond. Retirez un filtre ou demandez au personnel.',
    close: 'Fermer', allergens: 'Allergènes', noAllergens: 'Aucun allergène déclaré', details: 'Détails',
    add: 'Ajouter à mon choix', added: 'Dans votre choix', remove: 'Retirer', myList: 'Mon choix',
    myListEmpty: 'Vous n’avez encore rien choisi. Touchez + à côté des plats.', total: 'Total indicatif',
    showWaiter: 'Montrez cet écran au personnel pour commander. Le menu n’envoie pas de commandes.', clear: 'Vider',
    now: 'En service', language: 'Langue', readIn: 'Lire le menu en français', original: 'Texte original',
    soldout: 'Épuisé', novita: 'Nouveauté', offerta: 'En promotion', consigliato: 'Conseillé', stagione: 'De saison', esaurito: 'Épuisé',
    tasting: 'Menu', perPerson: 'par personne', note: 'À savoir',
    tel: 'Tél.', call: 'Appeler', where: 'Nous trouver', review: 'Laisser un avis', web: 'Site web', contacts: 'Contacts', vat: 'TVA',
    follow: 'Suivez-nous', info: 'Informations', share: 'Partager le menu', copyLink: 'Copier le lien',
    linkCopied: 'Lien copié', copyFailed: 'Impossible de copier automatiquement. Sélectionnez et copiez le lien.',
    al: 'Allergènes (Règl. UE 1169/2011) : les allergènes sont indiqués pour chaque plat. En cas d’allergies ou d’intolérances alimentaires, demandez toujours au personnel avant de commander : les plats peuvent contenir des traces d’autres allergènes par contamination lors de la préparation.',
    by: 'Menu digital by', want: 'Vous le voulez pour votre établissement ?', privacy: 'Confidentialité',
    desc: 'Le menu de {name}{city} : plats, prix et allergènes toujours à jour.', in: ' à ',
    preview: 'APERÇU · version {n} pas encore publiée', items1: '1 proposition', itemsN: '{n} propositions',
  },
  en: {
    skip: 'Skip to menu', sections: 'Menu sections', menu: 'Menu', search: 'Search', searchLabel: 'Search the menu',
    searchPh: 'A dish or an ingredient…', filters: 'Dietary needs', filtersTitle: 'Your dietary needs',
    filtersHint: 'Choose what to avoid and you will only see suitable dishes. For serious allergies, always check with our staff.',
    avoid: 'No', diet: 'Diet', vegetarian: 'Vegetarian', vegan: 'Vegan', spicy: 'Spicy',
    hidden1: '1 dish hidden', hiddenN: '{n} dishes hidden', showAll: 'Show all', apply: 'See dishes', reset: 'Reset',
    noResults: 'No dishes match. Try removing a filter or ask our staff.',
    close: 'Close', allergens: 'Allergens', noAllergens: 'No allergens declared', details: 'Details',
    add: 'Add to my picks', added: 'In your picks', remove: 'Remove', myList: 'My picks',
    myListEmpty: 'You haven’t picked anything yet. Tap + next to a dish.', total: 'Estimated total',
    showWaiter: 'Show this screen to our staff to order. This menu does not send orders.', clear: 'Clear',
    now: 'Serving now', language: 'Language', readIn: 'Read the menu in English', original: 'Original text',
    soldout: 'Sold out', novita: 'New', offerta: 'On offer', consigliato: 'Recommended', stagione: 'Seasonal', esaurito: 'Sold out',
    tasting: 'Set menu', perPerson: 'per person', note: 'Good to know',
    tel: 'Tel.', call: 'Call', where: 'Find us', review: 'Leave a review', web: 'Website', contacts: 'Contacts', vat: 'VAT',
    follow: 'Follow us', info: 'Information', share: 'Share the menu', copyLink: 'Copy link',
    linkCopied: 'Link copied', copyFailed: 'Could not copy automatically. Select and copy the link.',
    al: 'Allergens (EU Reg. 1169/2011): allergens are shown for every dish. If you have food allergies or intolerances, always ask the staff before ordering: dishes may contain traces of other allergens due to cross-contamination during preparation.',
    by: 'Digital menu by', want: 'Want one for your venue?', privacy: 'Privacy',
    desc: 'The menu of {name}{city}: dishes, prices and allergens always up to date.', in: ' in ',
    preview: 'PREVIEW · version {n} not published yet', items1: '1 item', itemsN: '{n} items',
  },
  es: {
    skip: 'Ir al menú', sections: 'Secciones del menú', menu: 'Menú', search: 'Buscar', searchLabel: 'Buscar en el menú',
    searchPh: 'Un plato o un ingrediente…', filters: 'Necesidades', filtersTitle: 'Tus necesidades',
    filtersHint: 'Elige qué evitar y verás solo los platos adecuados. Si tienes una alergia grave, confírmalo siempre con el personal.',
    avoid: 'Sin', diet: 'Alimentación', vegetarian: 'Vegetariano', vegan: 'Vegano', spicy: 'Picante',
    hidden1: '1 plato oculto', hiddenN: '{n} platos ocultos', showAll: 'Mostrar todo', apply: 'Ver los platos', reset: 'Restablecer',
    noResults: 'Ningún plato coincide. Quita un filtro o pregunta al personal.',
    close: 'Cerrar', allergens: 'Alérgenos', noAllergens: 'Sin alérgenos declarados', details: 'Detalles',
    add: 'Añadir a mi selección', added: 'En tu selección', remove: 'Quitar', myList: 'Mi selección',
    myListEmpty: 'Todavía no has elegido nada. Toca + junto a los platos.', total: 'Total orientativo',
    showWaiter: 'Muestra esta pantalla al personal para pedir. El menú no envía pedidos.', clear: 'Vaciar',
    now: 'Ahora en servicio', language: 'Idioma', readIn: 'Leer el menú en español', original: 'Texto original',
    soldout: 'Agotado', novita: 'Novedad', offerta: 'En oferta', consigliato: 'Recomendado', stagione: 'De temporada', esaurito: 'Agotado',
    tasting: 'Menú', perPerson: 'por persona', note: 'A tener en cuenta',
    tel: 'Tel.', call: 'Llamar', where: 'Dónde estamos', review: 'Deja una reseña', web: 'Sitio web', contacts: 'Contacto', vat: 'NIF/IVA',
    follow: 'Síguenos', info: 'Información', share: 'Compartir el menú', copyLink: 'Copiar enlace',
    linkCopied: 'Enlace copiado', copyFailed: 'No se pudo copiar automáticamente. Selecciona y copia el enlace.',
    al: 'Alérgenos (Reg. UE 1169/2011): los alérgenos se indican en cada plato. Si tienes alergias o intolerancias alimentarias, pregunta siempre al personal antes de pedir: los platos pueden contener trazas de otros alérgenos por contaminación durante la preparación.',
    by: 'Menú digital by', want: '¿Lo quieres para tu local?', privacy: 'Privacidad',
    desc: 'El menú de {name}{city}: platos, precios y alérgenos siempre actualizados.', in: ' en ',
    preview: 'VISTA PREVIA · versión {n} aún no publicada', items1: '1 propuesta', itemsN: '{n} propuestas',
  },
};

/** Testo con i valori {n} {name}… inseriti. */
export const fmt = (s, v = {}) => String(s).replace(/\{(\w+)\}/g, (m, k) => (k in v ? v[k] : m));

const LOCALE = { it: 'it-IT', fr: 'fr-FR', en: 'en-GB', es: 'es-ES' };
export function priceFmt(lang) {
  const nf = new Intl.NumberFormat(LOCALE[lang] || 'it-IT', { style: 'currency', currency: 'EUR', minimumFractionDigits: 2 });
  return (v) => nf.format(v).replace(/ /g, ' ');
}
export const locale = (lang) => LOCALE[lang] || 'it-IT';
