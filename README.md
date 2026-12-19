# [GUIDA] qBittorrent Search Plugins su Windows — Per chi parte da zero (stile anni 2000!)

Non sai nulla di programmazione o scripting e usi solo Windows normalmente? **Tranquillo, sei nel posto giusto!**

Questa guida è scritta come i tutorial dei forum italiani anni 2000: parole semplici, passaggi numerati clic-per-clic e istruzioni chiarissime su **dove mettere le mani nei file** se vuoi personalizzare cartelle e impostazioni per il tuo PC.

### Come è divisa la guida

1. **PARTE 1 (Preparazione base):** installare Python 3 (senza scherzi del Microsoft Store) e accendere la scheda *Ricerca* di qBittorrent.
2. **PARTE 2 (Il cuore della guida):** scaricare tutti i plugin `.py` che collegano i fornitori di torrent a qBittorrent con `scarica_plugin.py`, controllarli con `ispeziona_plugin.py` e importarli in qBittorrent (anche tutti insieme con `Ctrl + A`!).
3. **PARTE 3 (Opzionale / Avanzata):** **Jackett** e **Prowlarr**, da guardare solo se un giorno i normali file `.py` non ti basteranno più.

---

## Mini-glossario lampo (30 secondi)

- **Plugin (file `.py`):** un piccolo file di testo che dice alla scheda *Ricerca* di qBittorrent come interrogare un sito di torrent. Puoi aprirlo e leggerlo col **Blocco Note** di Windows senza fare alcun danno.
- **Prompt dei comandi (`cmd`):** la classica finestra nera di Windows dove scrivi un comando e premi **Invio**.

### Trucco Windows: come aprire la finestra nera (`cmd`) già nella cartella giusta

Ogni volta che la guida ti dice *"apri `cmd` in questa cartella"*, fai così:

1. Apri questa cartella normalmente in **Esplora file** (l'icona della cartella gialla di Windows).
2. Clicca con il mouse sulla **barra dell'indirizzo** in alto (dove c'è scritto il percorso della cartella, es. `C:\Antigravity\qBit`).
3. Scrivi **`cmd`** e premi **Invio**.

Si aprirà la finestra nera già pronta dentro questa cartella, senza dover navigare a mano tra i dischi!

---

## Cosa c'è dentro questa cartella?

| File | A cosa serve (spiegato facile) | Devi modificarlo per il tuo PC? |
|---|---|---|
| `README.md` | Questa guida passo-passo | No |
| `scarica_plugin.py` | **Script principale del progetto** (già pronto qui dentro): legge la Wiki ufficiale di qBittorrent e scarica sul tuo PC i plugin `.py` validi | **Opzionale:** solo se vuoi cambiare cartella di salvataggio o secondi di attesa *(vedi sotto)* |
| `ispeziona_plugin.py` | **Controllo di sicurezza statico**: elenca dimensione, prime righe, tag HTML e import di rete/sistema dei `.py` scaricati **senza eseguirli** | **Opzionale:** solo se hai cambiato la cartella in `scarica_plugin.py` |
| `requirements.txt` | Elenco dei 2 componenti gratuiti (`requests` e `beautifulsoup4`) usati da `scarica_plugin.py` | No |
| `.gitignore` | Serve solo a chi usa Git/GitHub: impedisce di caricare online i plugin scaricati, il report e dati personali | Solo se cambi nome alla cartella di download e usi Git |
| `LICENSE` | Licenza MIT per il testo e il codice originali di questa cartella | No |

---

## PARTE 1 — Preparare Windows e qBittorrent (obbligatoria, zero programmazione)

### Passo 1 — Installare Python 3 su Windows (e zittire il Microsoft Store!)

qBittorrent ha bisogno di **Python 3** installato sul PC per far funzionare il motore di ricerca. Non devi saper programmare: una volta installato, fa tutto da solo.

1. Vai sul sito ufficiale: https://www.python.org/downloads/
2. Scarica l'installer di **Python 3** per Windows.
3. Avvialo e, **PRIMA** di cliccare su *Install Now*, metti assolutamente la spunta in basso su:
   - **`Add python.exe to PATH`** *(fondamentale! Senza questa spunta Windows e qBittorrent non trovano Python).*
4. Completa l'installazione e clicca *Close*.

#### Disattivare gli alias del Microsoft Store (importantissimo su Windows 10/11)

Di fabbrica Windows ha due "scorciatoie finte" che aprono il Microsoft Store quando scrivi `python`. Disattiviamole una volta per tutte:

1. Premi il tasto **Start** sulla tastiera.
2. Scrivi **`Gestisci gli alias di esecuzione delle app`** e premi **Invio** *(oppure vai in Impostazioni → App → Impostazioni avanzate delle app → Alias di esecuzione app)*.
3. Trova queste due righe e spostale su **Disattivato**:
   - **`python.exe`** (*Programma di installazione app*)
   - **`python3.exe`** (*Programma di installazione app*)

#### Verifica di 5 secondi

Apri `cmd`, scrivi `python --version` e premi **Invio**. Se ti risponde con un numero di versione (es. `Python 3.12.x` o superiore) invece di aprire lo Store, sei a cavallo!

### Passo 2 — Installare qBittorrent e accendere la scheda Ricerca

1. Scarica **qBittorrent** dal sito ufficiale: https://www.qbittorrent.org/download e installalo.
2. Apri qBittorrent.
3. Nella barra dei menu in alto clicca su: **`Visualizza`** → **`Motore di ricerca`**.
4. Accanto a *Trasferimenti* apparirà la scheda **`Ricerca`**.

> **[TIP]** Se qBittorrent dice che non trova Python anche dopo averlo installato, chiudilo completamente (anche dall'iconcina vicino all'orologio di Windows in basso a destra) e riaprilo.

---

## PARTE 2 — Scaricare e installare i plugin `.py` (il cuore della guida!)

Di base la scheda *Ricerca* di qBittorrent è quasi vuota: **i file `.py` sono ciò che collega qBittorrent ai vari siti fornitori di torrent**.

Per procurarteli hai due strade:
- **Opzione A (Consigliata — automatica):** usi `scarica_plugin.py` (già pronto in questa cartella) per scaricare in un colpo solo tutti i plugin della Wiki sul tuo PC, li controlli con `ispeziona_plugin.py` e poi li importi tutti insieme in qBittorrent per avere il massimo numero di fonti.
- **Opzione B (Manuale — senza comandi):** apri la pagina Wiki nel browser e scarichi a mano uno per uno i file `.py` che vuoi.

---

### Prima di iniziare (Opzione A): dove cambiare i valori per il tuo PC / ambiente

Con i valori già impostati, lo script funziona **subito su qualsiasi PC Windows** e salva tutto nella sottocartella `qBittorrent_Plugins_Scraped` qui dentro.

Se però vuoi **scegliere tu una cartella diversa sul tuo PC** (ad esempio sul tuo Desktop o su un disco `D:\`), oppure hai una connessione lenta, ecco dove fare le modifiche.

#### Come aprire e modificare i file (col semplice Blocco Note)

1. Fai **tasto destro** su **`scarica_plugin.py`** → **Apri con** → **Blocco note**.
2. Guarda **solo** in cima al file, tra le due righe di `===`:
   ```python
   # =============================================================================
   # IMPOSTAZIONI PER IL TUO PC / AMBIENTE (MODIFICA QUI SE SERVE)
   # ...
   WIKI_URL = "https://github.com/qbittorrent/search-plugins/wiki/Unofficial-search-plugins"
   CARTELLA = r"qBittorrent_Plugins_Scraped"
   FILE_REPORT = r"report_download.txt"
   TIMEOUT_SECONDI = 15
   USER_AGENT = "qBittorrent-Plugin-Downloader/1.0 (+https://github.com/qbittorrent/search-plugins)"
   # =============================================================================
   # FINE IMPOSTAZIONI — NON SERVE MODIFICARE NULLA SOTTO QUESTA RIGA
   # =============================================================================
   ```
3. **Trucco per copiare un percorso su Windows senza sbagliare:** apri in *Esplora file* la cartella dove vuoi salvare i plugin, clicca sulla **barra dell'indirizzo** in alto, premi **`Ctrl + C`** per copiare il percorso (es. `C:\Users\Marco\Desktop\Plugin_qBit`) e incollalo dentro le virgolette di `CARTELLA`, **lasciando la lettera `r` davanti alla prima virgoletta**:
   ```python
   CARTELLA = r"C:\Users\Marco\Desktop\Plugin_qBit"
   ```
4. Premi **`Ctrl + S`** per salvare e chiudi il Blocco Note.
5. Se hai cambiato `CARTELLA` in `scarica_plugin.py`, apri col Blocco Note anche **`ispeziona_plugin.py`** e incolla lo **stesso identico valore** nella riga `CARTELLA` in cima a quel file!

#### Tabella riassuntiva di tutte le righe personalizzabili

| File da aprire col Blocco Note | Riga in alto da modificare | Cosa fa | Valore predefinito | Esempio personalizzato per il tuo PC |
|---|---|---|---|---|
| **`scarica_plugin.py`** *(righe 29–48)* | `CARTELLA` | Cartella dove finiscono i plugin `.py` scaricati | `r"qBittorrent_Plugins_Scraped"` | `r"C:\Users\TuoNome\Desktop\Plugin_qBit"` *(tieni la `r`!)* |
| **`scarica_plugin.py`** *(righe 29–48)* | `FILE_REPORT` | Dove salvare il file di riepilogo testuale | `r"report_download.txt"` | `r"C:\Users\TuoNome\Desktop\report_download.txt"` |
| **`scarica_plugin.py`** *(righe 29–48)* | `TIMEOUT_SECONDI` | Quanti secondi aspettare un sito lento prima di passare oltre | `15` | `30` *(consigliato su connessioni lente)* |
| **`scarica_plugin.py`** *(righe 29–48)* | `WIKI_URL` / `USER_AGENT` | Pagina Wiki ufficiale ed etichetta invio richieste | già configurati | *Non serve cambiarli* |
| **`ispeziona_plugin.py`** *(righe 27–33)* | `CARTELLA` | Cartella dei `.py` da ispezionare | `r"qBittorrent_Plugins_Scraped"` | Metti lo **stesso percorso** scelto in `scarica_plugin.py` |
| **`ispeziona_plugin.py`** *(righe 27–33)* | `RIGHE_ANTEPRIMA` | Quante prime righe mostrare per ogni file `.py` | `5` | `10` |
| **`ispeziona_plugin.py`** *(righe 27–33)* | `LUNGHEZZA_MAX_RIGA` | Lunghezza massima di ogni riga a schermo | `120` | `160` |
| **`.gitignore`** *(solo se usi Git)* | prime righe | Cartelle/file esclusi da GitHub | `qBittorrent_Plugins_Scraped/` | Aggiungi il nome della tua nuova cartella se è qui dentro |

---

### Opzione A — Scaricare i plugin con `scarica_plugin.py`

Lo script `scarica_plugin.py` è **già incluso in questa cartella** (non devi cercarlo o scaricarlo prima da internet). Rispetto a un download grezzo, fa 4 cose preziose per te:
1. Completa eventuali link relativi presenti nella Wiki (`urljoin`).
2. Se un autore ha messo un link GitHub con `/blob/` (che scaricherebbe una pagina web invece del plugin!), lo trasforma da solo nel link diretto `raw.githubusercontent.com`.
3. Scarta automaticamente le pagine HTML di errore mascherate da file `.py`.
4. Scrive un resoconto chiaro in `report_download.txt`.

> **[AVVISO DI SICUREZZA — LEGGI PRIMA DI ESEGUIRE]** Prima di lanciare `scarica_plugin.py`, aprilo col Blocco Note e dagli una lettura: è un piccolo **script locale di scraping/download del progetto e non un programma installabile con firma digitale**. Controllare con i propri occhi cosa fa un file `.py` prima di avviarlo è sempre una sana abitudine!

#### I 3 passaggi nella finestra `cmd`

1. **Apri `cmd` in questa cartella** (scrivendo `cmd` nella barra dell'indirizzo di Esplora file + Invio).
2. **Solo la prima volta**, installa i due componenti che servono a leggere le pagine web:
   ```cmd
   pip install -r requirements.txt
   ```
3. **Avvia lo scaricamento dei plugin:**
   ```cmd
   python scarica_plugin.py
   ```
   Vedrai scorrere i file salvati con `✅`, quelli scartati perché erano pagine HTML con `⚠️` e i vecchi link non più raggiungibili con `❌` (nella Wiki pubblica ci sono anche plugin abbandonati da anni: qualche `❌` è normalissimo!).

*(Nota per chi conosce già Python: se preferisci non installare pacchetti nel Python globale, puoi creare prima un ambiente virtuale con `python -m venv .venv` e attivarlo con `.venv\Scripts\activate.bat`.)*

#### Controllare i file scaricati con `ispeziona_plugin.py` (senza eseguirli!)

Prima di scegliere quali plugin importare in qBittorrent, lancia sempre nella stessa finestra `cmd`:

```cmd
python ispeziona_plugin.py
```

Lo script legge i `.py` nella cartella `CARTELLA` come **semplice testo (senza mai eseguirli)** e ti elenca dimensione, prime righe ed eventuali tag HTML o import di rete/sistema da controllare a mano col Blocco Note. *(Puoi anche passargli una cartella al volo: `python ispeziona_plugin.py "C:\percorso\cartella"`.)*

---

### Opzione B — Alternativa manuale (se non vuoi lanciare script)

Se ti interessano solo 2 o 3 siti specifici e preferisci fare tutto dal browser:

1. Apri la Wiki ufficiale: https://github.com/qbittorrent/search-plugins/wiki/Unofficial-search-plugins
2. Trova il plugin che ti interessa e clicca sul link del file `.py`.
3. **Attenzione su GitHub:** se si apre una pagina web con il codice colorato dentro una tabella, **non** fare subito *"Salva pagina con nome"* (salveresti HTML rotto!). Clicca prima sul pulsante **`Raw`** (o sull'icona *Download raw file* in alto a destra sul codice) per salvare il vero file `.py`.

---

### Ultimo passo della Parte 2 — Importare i plugin in qBittorrent (anche tutti insieme!)

Se vuoi il **numero più alto possibile di risultati e fonti** quando cerchi un file (soprattutto per file rari o poco diffusi), in qBittorrent puoi **importare tutti i `.py` scaricati in un colpo solo**:

1. Apri **qBittorrent** e clicca sulla scheda **`Ricerca`**.
2. In basso a destra clicca sul pulsante **`Plugin di ricerca...`**.
3. Clicca su **`Installa un nuovo plugin`**.
4. Clicca su **`File locale`**.
5. Apri la cartella dove hai salvato i `.py` (es. `qBittorrent_Plugins_Scraped`), clicca su un file qualsiasi e premi **`Ctrl + A`** sulla tastiera per **selezionarli tutti**, poi clicca **`Apri`**.

#### Cosa aspettarsi quando li importi tutti (due dritte utili)

- **Avviso *"Plugin non supportato"*:** nella Wiki ci sono anche script molto vecchi o per siti ormai chiusi. Se durante l'importazione qBittorrent ti mostra un avviso su qualche file, clicca tranquillamente **`OK`**: qBittorrent salta da solo quelli rotti e installa tutti gli altri!
- **Spunta On/Off comoda:** nella finestra *Plugin di ricerca...* ogni plugin ha una spunta **`Abilitato`** (tasto destro sul plugin → *Abilitato*). Alcuni plugin della Wiki richiedono un account privato o puntano a siti lenti: se in futuro noti che un sito rallenta la fine della ricerca senza trovare mai nulla, puoi spegnerlo con un clic senza disinstallarlo. **Fatto: la ricerca è pronta al massimo della potenza!**

---

## PARTE 3 (OPZIONALE / AVANZATA) — Jackett e Prowlarr

> **[OPZIONALE]** Se con i plugin `.py` della Parte 2 trovi già tutto quello che cerchi, **non ti serve installare altro** e puoi saltare questa parte! Leggila solo se alcuni siti usano blocchi anti-bot che i normali plugin `.py` non riescono a superare.

### Cosa sono (in parole semplici)?

**Jackett** e **Prowlarr** sono due programmi gratuiti che installi sul tuo PC e che girano in sottofondo. Si aprono e si configurano **comodamente dal tuo browser** (Edge, Chrome, Firefox) e fanno da "traduttori aggiornati" tra decine di siti torrent e qBittorrent.

### Cos'è Torznab?

**Torznab** è il formato standard ("la lingua comune") con cui qBittorrent parla con Jackett o Prowlarr: invece di installare un file `.py` diverso per ogni sito, colleghi qBittorrent al tuo Jackett/Prowlarr locale tramite un **indirizzo locale** e una **chiave segreta (API key)**.

### Dove si aprono e dove si configurano sul tuo PC?

Qui **non c'è nessun file `.py` da modificare col Blocco Note**: tutto si configura nella loro pagina web locale quando il programma è avviato sul tuo PC:

| Programma | Indirizzo locale da aprire nel browser | Porta locale tipica |
|---|---|---|
| **Jackett** | `http://127.0.0.1:9117` | **9117** |
| **Prowlarr** | `http://127.0.0.1:9696` | **9696** |

*(Nota: `127.0.0.1` significa semplicemente "questo stesso computer". La **API key** che trovi nella loro schermata va tenuta privata come una password!)*

### Pro e Contro a confronto

| Soluzione | Pro | Contro |
|---|---|---|
| **Plugin `.py` diretti (Parte 2)** | Semplicissimi, nessun programma extra da lasciare acceso | Quando un sito cambia grafica possono rompersi finché l'autore non li aggiorna |
| **Jackett** (`:9117`) | Leggero, maturo, supporta tantissimi siti e si abbina facilmente a qBittorrent | Un programma in più attivo in background; grafica molto spartana |
| **Prowlarr** (`:9696`) | Interfaccia moderna, statistiche sui siti funzionanti, ottimo se usi anche altre app automatiche (es. famiglia *\*arr*) | Configurazione iniziale leggermente più ricca di opzioni per chi è alle prime armi |

### Quando usarli?

- Usa i **plugin `.py` della Parte 2** se vuoi interrogare subito tutti i siti pubblici disponibili con la massima semplicità, senza tenere altri programmi accesi.
- Prova **Jackett** se i plugin `.py` dei siti che usi si rompono spesso e vuoi un unico ponte stabile verso qBittorrent.
- Prova **Prowlarr** se vuoi un pannello moderno per gestire e testare molti siti insieme.

---

## Avviso legale e sicurezza

- **BitTorrent è lecito:** il protocollo BitTorrent è legale ed è usato ogni giorno per distribuire **ISO di Linux**, programmi **open source**, dataset scientifici, opere di **pubblico dominio** e contenuti con licenza **Creative Commons**.
- **Rispetto del copyright:** non usare qBittorrent, questa guida o i plugin per scaricare o condividere opere protette da diritto d'autore senza autorizzazione. L'utente è l'unico responsabile dell'uso che fa del proprio PC e della propria connessione.
- **Sicurezza e niente segreti nella cartella:**
  - Non salvare e non committare **MAI** in questa cartella password, passkey di tracker privati, cookie del browser, file `.env` o API key di Jackett/Prowlarr.
  - Se usi Git/GitHub, controlla sempre con `git status` prima di ogni commit (`.gitignore` esclude già `qBittorrent_Plugins_Scraped/`, `report_download.txt`, `__pycache__/`, `*.py[cod]`, `.venv/`, `venv/` e `.env`).
  - Controlla sempre i `.py` scaricati (con `ispeziona_plugin.py` e col Blocco Note) prima di importarli in qBittorrent.

---

## Licenza

Il testo originale di questa guida e gli script originali di questo repository (`scarica_plugin.py`, `ispeziona_plugin.py`) sono rilasciati sotto **Licenza MIT** — vedi [LICENSE](LICENSE).

I plugin di terze parti scaricati dalla Wiki **non** fanno parte di questo repository e restano soggetti alle licenze dei rispettivi autori.

---

*Buona ricerca e buon download legale!*
