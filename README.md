# dsmenu.it – menu digitali dei locali

Ogni locale ha il suo indirizzo fisso: `https://www.dsmenu.it/<nome-locale>` (è quello nel QR code).

**I menu NON stanno in questo repository.** Piatti, prezzi, allergeni e dati del locale
si gestiscono dal gestionale (Supabase, migrazione 026): qui ci sono solo il motore e i modelli grafici.

- `api/menu.js` – riceve `/<nome-locale>`, legge da Supabase la versione **pubblicata**
  (`menu_public`) e la mostra con il tema scelto. Le pagine restano in cache circa 1 minuto:
  una modifica pubblicata è online entro un minuto.
- `/anteprima/<token>` – anteprima di una bozza (link segreto, mai in cache, non indicizzata).
- `/prova/<codice>` – anteprima preparata da **Lia** per un ristorante che non è ancora cliente (link segreto di 32 caratteri,
  mai in cache, non indicizzata, scade dopo 30 giorni). In alto la fascia "Attiva gratis 30 giorni" (`assets/lia-prova.js`):
  il ristoratore scrive il suo nome (e il cellulare se vuole) e il gestionale crea il cliente con QUEL menu già online
  (funzioni `lia_preview_public` e `lia_activate`, migrazione 094 del gestionale). Dopo l'attivazione il link porta al menu vero.
- `/anteprima/<token>?tema=mdc-XXX&colore=rrggbb` – la stessa anteprima con un altro modello e un altro colore
  (anteprima dal vivo nei «Dati del locale» del gestionale; `colore=no` = colore del modello).
- Test: `node --test tests/*.test.mjs`.
- **Tutti i 27 modelli usano lo stesso motore** (`engine/`): i 21 modelli storici `mdc-001` … `mdc-021` sono stati rifatti
  sul motore (stessi codici, i menu dei clienti non cambiano indirizzo) e si aggiungono ai sei nuovi `mdc-101` … `mdc-106`.
  Un codice sconosciuto mostra `mdc-101` Carta.
  - `engine/render.js` genera tutta la pagina sul server (si legge subito, anche senza JavaScript, ed è quella che vede Google);
    `assets/v2/menu.js` aggiunge indice attivo, ricerca, esigenze alimentari, scheda del piatto e "la mia scelta" (nessuna libreria);
    `assets/v2/fit-title.js` rimpicciolisce il nome del locale se non sta nello schermo.
  - `engine/i18n.js` – tutte le scritte fisse in **italiano, francese, inglese e spagnolo**, a chiavi.
    Il selettore in alto porta a `/<nome-locale>?lang=fr|en|es`; ogni lingua ha il suo indirizzo collegato alle altre (`hreflang`).
    La lingua di partenza è quella del cliente; un telefono in un'altra lingua riceve un suggerimento, mai un cambio automatico.
  - Traduzioni dei piatti (le prepara Robert quando legge il PDF, si correggono dal gestionale): `sezione.i18n.<lingua>.{title, subtitle}`,
    `piatto.i18n.<lingua>.{name, description, labels}`, `info.i18n.<lingua>.{tagline, kicker, hours}`, `extras.i18n.<lingua>.note`,
    `extras.tasting.i18n.<lingua>.{title, note, items}`. Se una traduzione manca si vede il testo originale, segnato con la sua lingua.
  - **Stessi campi per tutti i modelli** (personalizzazione «prima la tipografia»: ogni modello è completo anche senza foto):
    nome del locale composto dal modello, slogan, frase sopra il nome, **colore del locale** (`info.color`, `engine/color.js`:
    scurito o schiarito finché il contrasto è almeno 4,5:1 sullo sfondo del modello, testo sopra bianco o nero), logo piccolo
    accanto al nome, copertina facoltativa in fondo alla testata, foto dei piatti facoltative, icone social monocromatiche.
    Niente emoji: nei modelli con i disegni (`art` in `engine/themes.js`) il disegno si sceglie dal nome del piatto (`assets/piatti.js`).
  - `engine/themes.js` – elenco dei modelli: i sei nuovi scritti a mano (CSS in `assets/v2/themes/mdc-10X-*.css`) e i 21 storici
    da `engine/themes-remake.js` (generato). Ogni modello è un CSS sopra `assets/v2/base.css`.
    Il database accetta già qualsiasi `mdc-NNN` (migrazione 026): nessuna migrazione per aggiungerne.
  - I 21 storici: `python3 tools/v2-remake/genera.py` (scheda per modello in `SPECS`: colori, caratteri, testata, sezioni, piatti)
    scrive `assets/v2/themes/r-<nome>.css` e `engine/themes-remake.js`.
  - Un modello nuovo: CSS in `assets/v2/themes/`, voce in `engine/themes.js`, menu di fantasia in `tools/v2-demo/`
    (`python3 tools/v2-demo/genera.py`), testi di vetrina in 6 lingue in `tools/v2-catalog.mjs` (storici: `tools/v2-catalog-storici.json`); poi
    `node tools/v2-sync.mjs ../dsfabio ../gestionale-assistenza` aggiorna pagine dimostrative, pagina Modelli, pagina Attiva,
    traduzioni del sito ed elenchi del gestionale (rilanciarlo è sicuro); miniature 390×808 da `/<codice>?anteprima`;
    infine in dsfabio `python3 tools/i18n.py build`.
  - Anteprima senza database: `node tools/v2-anteprima.mjs mdc-101 8123` → http://localhost:8123/ (`?lang=fr`; con
    `SUPABASE_URL=http://localhost:8123` e `/?foto=1` prova anche le foto).
- `assets/piatti.js` – piatti illustrati dei modelli con i disegni e scheda del piatto: il disegno si sceglie dal nome
  del piatto (pizza, pasta, birra, cornetto…); con la foto del piatto si vede la foto; se il nome non dice nulla, niente disegno.
- `assets/fonts`, `favicon.svg` – caratteri e icona usati dai modelli.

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
