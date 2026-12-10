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
- Test: `node --test tests/lia-prova.test.mjs`.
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
