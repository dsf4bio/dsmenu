# dsmenu.it – menu digitali dei locali

Ogni locale ha il suo indirizzo fisso: `https://www.dsmenu.it/<nome-locale>` (è quello nel QR code).

**I menu NON stanno in questo repository.** Piatti, prezzi, allergeni e dati del locale
si gestiscono dal gestionale (Supabase, migrazione 026): qui ci sono solo i temi grafici.

- `api/menu.js` – riceve `/<nome-locale>`, legge da Supabase la versione **pubblicata**
  (`menu_public`) e la mostra con il tema scelto. Le pagine restano in cache circa 1 minuto:
  una modifica pubblicata è online entro un minuto.
- `/anteprima/<token>` – anteprima di una bozza (link segreto, mai in cache, non indicizzata).
- `/prova/<codice>` – anteprima preparata da **Lia** per un ristorante che non è ancora cliente (link segreto di 32 caratteri,
  mai in cache, non indicizzata, scade dopo 30 giorni). In alto la fascia "Attiva gratis 30 giorni" (`assets/lia-prova.js`):
  il ristoratore scrive il suo nome (e il cellulare se vuole) e il gestionale crea il cliente con QUEL menu già online
  (funzioni `lia_preview_public` e `lia_activate`, migrazione 094 del gestionale). Dopo l'attivazione il link porta al menu vero.
- Lingua dei temi: per i menu in **francese e inglese** le scritte fisse dei temi (legenda allergeni, filtri, etichette,
  pulsanti) sono tradotte in `api/menu.js` (`UI_TR`, `AL_NAMES`, `TAG_TR`) prima di inserire i piatti: i nomi dei piatti non si toccano.
- Test: `node --test tests/*.test.mjs`.
- **Modelli v2 (`mdc-101` e seguenti)** – nuova collezione, un motore comune per tutti:
  - `engine/render.js` genera tutta la pagina sul server (si legge subito, anche senza JavaScript, ed è quella che vede Google);
    `assets/v2/menu.js` aggiunge indice attivo, ricerca, esigenze alimentari, scheda del piatto e "la mia scelta" (nessuna libreria).
  - `engine/i18n.js` – tutte le scritte fisse in **italiano, francese, inglese e spagnolo**, a chiavi (non più frasi cercate e sostituite).
    Il selettore in alto porta a `/<nome-locale>?lang=fr|en|es`; ogni lingua ha il suo indirizzo collegato alle altre (`hreflang`).
    La lingua di partenza è quella del cliente; un telefono in un'altra lingua riceve un suggerimento, mai un cambio automatico.
  - Traduzioni dei piatti (facoltative, dal gestionale): `sezione.i18n.<lingua>.{title, subtitle}`, `piatto.i18n.<lingua>.{name, description}`,
    `info.i18n.<lingua>.{tagline, kicker, hours}`, `extras.i18n.<lingua>.note`, `extras.tasting.i18n.<lingua>.{title, note, items}`.
    Se una traduzione manca si vede il testo originale, segnato con la sua lingua.
  - `engine/themes.js` – elenco dei modelli; ognuno è solo un CSS in `assets/v2/themes/` sopra `assets/v2/base.css`.
    Il database accetta già qualsiasi `mdc-NNN` (migrazione 026): nessuna migrazione per aggiungerne.
  - Modelli: `mdc-101` **Carta** (osteria, carta stampata), `mdc-102` **Fornace** (pizzeria, manifesto), `mdc-103` **Notturno**
    (cocktail bar, art déco), `mdc-104` **Washi** (sushi, essenziale giapponese), `mdc-105` **Smash** (hamburgeria, neo-brutalista),
    `mdc-106` **Vetrina** (bar pasticceria, pastello). Caratteri in `assets/fonts/v2-*` (tutti con licenza OFL, file accanto).
  - Un modello nuovo: CSS in `assets/v2/themes/`, voce in `engine/themes.js`, menu di fantasia in `tools/v2-demo/`
    (`python3 tools/v2-demo/genera.py`), testi di vetrina in 6 lingue in `tools/v2-catalog.mjs`; poi
    `node tools/v2-sync.mjs ../dsfabio ../gestionale-assistenza` aggiorna pagine dimostrative, pagina Modelli, pagina Attiva,
    traduzioni del sito ed elenco del gestionale (rilanciarlo è sicuro); miniature 390×808 da `/<codice>?anteprima`;
    infine in dsfabio `python3 tools/i18n.py build`.
  - Anteprima senza database: `node tools/v2-anteprima.mjs mdc-101 8123` → http://localhost:8123/ (`?lang=fr`; con
    `SUPABASE_URL=http://localhost:8123` e `/?foto=1` prova anche le foto). Test: `node --test tests/*.test.mjs`.
- `themes/mdc-XXX.html` – i temi (gli stessi modelli di dsfabio.com). Dei modelli si usano
  la grafica e il codice: piatti, intestazione e piè di pagina vengono sostituiti con i dati del locale.
  I temi mdc-005 … mdc-021 si rigenerano dai modelli con `python3 tools/prepara_temi.py ../dsfabio`
  (mdc-014 = Fuoco & Brace, mdc-015 = Sakura Neon; mdc-016 … mdc-021 = Aura, Il Focolare, Vesuvio,
  La Piadaia, Zucchero Velo, The Copper Fox, dalle pagine mdc-014 … mdc-019 di dsfabio.com):
  toglie i dati di fantasia e mette i segnaposto.
- `assets/piatti.js` – piatti illustrati e animati dei temi mdc-016 … mdc-021 e scheda del piatto:
  il disegno si sceglie dal nome del piatto (pizza, pasta, birra, cornetto…); se il locale ha caricato
  la foto si vede la foto, se il nome non dice nulla si vede l'emoji del piatto. Copiato dallo script.
- `assets/fonts`, `assets/vendor`, `favicon.svg` – caratteri, librerie e icona usati dai temi.

Stati di una pagina:
| Situazione | Cosa vede chi inquadra il QR |
| --- | --- |
| menu pubblicato e abbonamento attivo o in prova | il menu |
| abbonamento sospeso | "menu momentaneamente non disponibile" (torna da solo al pagamento) |
| menu creato ma non ancora pubblicato | "menu in preparazione" |
| vecchio indirizzo dopo un cambio nome | rimando permanente al nuovo indirizzo |
| indirizzo inesistente | pagina "menu non trovato" (404) |

Sicurezza: tutti i testi vengono resi innocui prima di essere inseriti nella pagina; il sito usa
solo la chiave pubblica di Supabase, che può leggere esclusivamente i menu pubblicati.

Facoltativo su Vercel: `SUPABASE_URL` e `SUPABASE_PUBLISHABLE_KEY` (altrimenti usa quelle del gestionale).
