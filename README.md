# [GUIDA] qBittorrent Search Plugins su Windows — Per chi parte da zero (stile anni 2000!)

Non sai nulla di programmazione o scripting e usi solo Windows normalmente? **Perfetto, questa guida è scritta apposta per te!**

Qui trovi i passaggi spiegati come su un vecchio forum italiano anni 2000: niente parole difficili, solo clic chiari, uno per uno, e indicazioni esatte su **dove cliccare** e **quali righe puoi modificare** per adattare tutto al tuo PC.

---

## Mini-glossario lampo (30 secondi)

- **Plugin:** un piccolo file aggiuntivo che insegna alla scheda *Ricerca* di qBittorrent dove cercare.
- **File `.py`:** un semplice file di testo scritto in linguaggio Python. Non morde: puoi aprirlo e leggerlo con il **Blocco Note** di Windows.
- **Prompt dei comandi (`cmd`):** la classica finestra nera di Windows dove si scrive una riga di testo e si preme **Invio**.
- **Helper opzionale:** un programmino già pronto dentro questa cartella che ti fa risparmiare tempo, ma senza il quale qBittorrent funziona comunque benissimo.

### Trucco Windows: come aprire `cmd` già nella cartella giusta

Ogni volta che la guida ti dice *"apri `cmd` in questa cartella"*, fai così (zero fatica!):

1. Apri questa cartella con **Esplora file** (la cartella gialla di Windows).
2. Clicca sulla **barra dell'indirizzo** in alto (dove vedi il percorso, ad esempio `C:\Antigravity\qBit`).
3. Cancella la scritta, scrivi **`cmd`** e premi **Invio**.

Si aprirà la finestra nera già posizionata nel punto esatto!

---

## Cosa c'è dentro questa cartella?

| File | Cos'è (in parole semplici) | Devi modificarlo? |
|---|---|---|
| `README.md` | Questa guida passo-passo | No |
| `scarica_plugin.py` | **Helper locale opzionale** generato dal progetto (già qui, non va scaricato prima): scarica i plugin `.py` elencati nella Wiki ufficiale di qBittorrent | Solo se vuoi cambiare cartella di salvataggio o tempi di attesa *(vedi sezione Settings)* |
| `ispeziona_plugin.py` | **Helper locale opzionale**: controlla i `.py` scaricati come semplice testo (dimensione, prime righe, tag HTML e import sospetti) **senza eseguirli** | Solo se hai cambiato la cartella in `scarica_plugin.py` |
| `requirements.txt` | Elenco di 2 componenti gratuiti che servono a `scarica_plugin.py` | No |
| `.gitignore` | Serve solo se usi Git/GitHub: evita di pubblicare file temporanei, plugin scaricati e dati privati | Solo se cambi nome alla cartella di salvataggio e usi Git |
| `LICENSE` | Licenza d'uso MIT per i testi e gli script originali di questa cartella | No |

> **[NOTA]** Quando usi `scarica_plugin.py`, crea da solo la cartella `qBittorrent_Plugins_Scraped/` e il file `report_download.txt`. Sono già ignorati da `.gitignore`.

---

## PARTE 1 — Configurazione base di qBittorrent (essenziale, zero programmazione)

Questa è l'unica parte **davvero obbligatoria** per far apparire e funzionare la scheda **Ricerca** di qBittorrent su Windows. Non ti serve nessuno script per completarla.

### Passo 1 — Installare Python 3 su Windows (e zittire il Microsoft Store!)

qBittorrent usa **Python 3** dietro le quinte per far funzionare i plugin di ricerca. Non devi imparare a programmare: basta installarlo.

1. Vai sul sito ufficiale: https://www.python.org/downloads/
2. Clicca sul pulsante per scaricare **Python 3** per Windows.
3. Avvia il file scaricato e, **PRIMA** di cliccare su *Install Now*, metti la spunta su:
   - **`Add python.exe to PATH`** *(importantissimo: permette a Windows e a qBittorrent di trovare Python).*
4. Attendi la fine dell'installazione e clicca *Close*.

#### Trucco salva-nervi: disattivare gli alias del Microsoft Store

Su Windows 10 e Windows 11, se scrivi `python` nella finestra nera, spesso si apre per sbaglio il Microsoft Store. Spegniamo quel comportamento:

1. Premi il tasto **Start** sulla tastiera.
2. Scrivi: **`Gestisci gli alias di esecuzione delle app`** e premi **Invio** *(oppure: Impostazioni → App → Impostazioni avanzate delle app → Alias di esecuzione app)*.
3. Scorri la lista e sposta su **Disattivato** entrambe queste voci:
   - **`python.exe`** (*Programma di installazione app*)
   - **`python3.exe`** (*Programma di installazione app*)

#### Verifica veloce (10 secondi)

Apri la finestra nera (`cmd`), scrivi questo comando e premi **Invio**:

```cmd
python --version
```

Se compare una scritta come `Python 3.12.x` (o superiore) invece del Microsoft Store: **bravissimo, Passo 1 completato!**

### Passo 2 — Installare qBittorrent e accendere la scheda Ricerca

1. Scarica **qBittorrent** dal sito ufficiale: https://www.qbittorrent.org/download
2. Installalo lasciando tutte le opzioni normali (clicca sempre *Avanti* / *Installa*).
3. Apri qBittorrent.
4. Nel menu in alto clicca su:
   - **`Visualizza`** → **`Motore di ricerca`**

Vicino alla scheda *Trasferimenti* comparirà la nuova scheda **`Ricerca`**.

> **[TIP]** Se qBittorrent ti dice che Python non è installato anche se lo hai appena messo, chiudi del tutto qBittorrent (anche dalla freccetta vicino all'orologio in basso a destra) e riaprilo.

> **[OK — CONFIGURAZIONE BASE FINITA!]** A questo punto puoi già fermarti qui! Se vuoi solo 2 o 3 plugin, puoi scaricare i singoli file `.py` a mano dalla Wiki ufficiale di qBittorrent e passare direttamente a **[Controllo e importazione di pochi `.py` in qBittorrent](#controllo-statico-e-importazione-selettiva-di-pochi-py-in-qbittorrent)**.

---

## PARTE 2 (OPZIONALE) — Usare gli helper locali del progetto

> **[OPZIONALE]** Questa parte **non è obbligatoria**. Usala solo se vuoi scaricare comodamente tutti i link `.py` della Wiki dentro una cartella sul tuo PC, per poi sceglierne con calma 3–5 da installare.

Il file **`scarica_plugin.py`** è un **helper locale generato direttamente da questo progetto** ed è già presente in questa cartella: **non serve averlo già scaricato a mano prima** da altri siti.

> **[AVVISO DI SICUREZZA — LEGGI PRIMA DI ESEGUIRE]** Prima di avviare `scarica_plugin.py`, **aprilo e guardalo** (*tasto destro → Apri con → Blocco note*). È uno **script di scraping/download generato automaticamente e non è un file firmato digitalmente** (come invece gli installer ufficiali con il lucchetto/certificato). Dare un'occhiata alle righe in cima ti aiuta a controllare da quale sito scarica e dove salva i file.

### Come avviarlo (3 comandi facili in `cmd`)

1. **Apri `cmd` in questa cartella** (col trucco della barra dell'indirizzo visto sopra).
2. **Solo la prima volta**, installa i 2 componenti di supporto (`requests` e `beautifulsoup4`):
   ```cmd
   pip install -r requirements.txt
   ```
   Attendi che finisca di scorrere il testo (ci vogliono pochi secondi).
3. **Avvia il download:**
   ```cmd
   python scarica_plugin.py
   ```

*(Nota per utenti più esperti: se preferite isolare le librerie in un ambiente virtuale, potete usare `python -m venv .venv` e `.venv\Scripts\activate.bat` prima dei due comandi sopra. Per chi è alle prime armi, i 3 passaggi qui sopra vanno benissimo.)*

### Cosa trovi alla fine?

- Cartella **`qBittorrent_Plugins_Scraped/`** → contiene tutti i file `.py` validi scaricati.
- File **`report_download.txt`** → aprilo col Blocco Note per leggere il riassunto: quanti link sono stati trovati, quali sono stati scaricati, quali scartati perché erano pagine web HTML finte `.py` e quali hanno dato errore (normalissimo per i link vecchi!).

---

## Dove fare le modifiche per adattare i file al tuo PC (Settings)

Se le impostazioni predefinite ti vanno bene, **non devi modificare nulla**.

Se invece vuoi cambiare la cartella di salvataggio, dare più tempo di attesa per una connessione lenta o vedere più righe di anteprima, ecco **esattamente quali file aprire e dove scrivere**.

### Come modificare un file senza fare danni

1. Fai **tasto destro** sul file (es. `scarica_plugin.py`) → **Apri con** → **Blocco note** *(o VS Code se ce l'hai)*.
2. Modifica **solo** le righe in alto comprese tra i due cartelli:
   ```text
   # === IMPOSTAZIONI PER IL TUO AMBIENTE (MODIFICA QUI SE SERVE) ===
   ...
   # === FINE IMPOSTAZIONI — NON SERVE MODIFICARE NULLA SOTTO QUESTA RIGA ===
   ```
3. Non cancellare le **virgolette `"`**, le **parentesi `(` `)`** o la lettera **`r`** davanti ai percorsi Windows.
4. Salva con **`Ctrl + S`** e chiudi il Blocco Note.

### Mappa completa dei setting modificabili

| File | Nome della riga da cambiare | Cosa controlla | Esempio per il tuo PC |
|---|---|---|---|
| **`scarica_plugin.py`** *(in alto)* | `OUTPUT_DIR` | Cartella dove salvare i plugin `.py` scaricati | `OUTPUT_DIR = Path(r"C:\Users\TuoNome\Desktop\Plugin_qBit")` *(lascia la `r`!)* |
| **`scarica_plugin.py`** *(in alto)* | `REPORT_FILE` | Nome o percorso del file di riepilogo finale | `REPORT_FILE = Path(r"C:\Users\TuoNome\Desktop\report_download.txt")` |
| **`scarica_plugin.py`** *(in alto)* | `REQUEST_TIMEOUT` | Secondi di attesa per ogni sito (alzalo se la linea è lenta) | `REQUEST_TIMEOUT = 30` |
| **`scarica_plugin.py`** *(in alto)* | `WIKI_URL` e `USER_AGENT` | Indirizzo della Wiki ed etichetta di presentazione | **Di solito non si toccano** |
| **`ispeziona_plugin.py`** *(in alto)* | `DEFAULT_DIR` | Cartella dei `.py` da controllare *(metti lo stesso percorso di `OUTPUT_DIR`!)* | `DEFAULT_DIR = Path(r"C:\Users\TuoNome\Desktop\Plugin_qBit")` |
| **`ispeziona_plugin.py`** *(in alto)* | `PREVIEW_LINES` | Quante prime righe mostrare per ogni file | `PREVIEW_LINES = 10` |
| **`ispeziona_plugin.py`** *(in alto)* | `MAX_LINE_LEN` | Lunghezza massima di ogni riga stampata | `MAX_LINE_LEN = 120` |
| **`.gitignore`** *(solo se usi Git/GitHub)* | righe in cima | Cartelle/file che Git deve ignorare per non caricarli online | Se hai cambiato nome a `qBittorrent_Plugins_Scraped/` o `report_download.txt`, aggiungili qui sotto |

> **[NOTA SU qBittorrent, Jackett e Prowlarr]** Per questi programmi **non devi modificare nessun file di testo a mano**: tutte le impostazioni si fanno cliccando dentro la finestra di qBittorrent o nella pagina che si apre nel browser.

---

## Controllo statico e importazione selettiva di pochi `.py` in qBittorrent

### 1. Controllare i file prima di installarli (senza eseguirli!)

Se hai scaricato i file in `qBittorrent_Plugins_Scraped/` (o in un'altra cartella impostata in `DEFAULT_DIR`), apri `cmd` in questa cartella e scrivi:

```cmd
python ispeziona_plugin.py
```

*(Se vuoi controllare una cartella diversa al volo senza modificare il file: `python ispeziona_plugin.py C:\percorso\cartella`.)*

Lo script legge i `.py` come semplice testo — **non li avvia mai** — e ti mostra per ciascuno la dimensione, le prime righe ed eventuali **tag HTML** o **import di rete/sistema** da controllare con calma nel Blocco Note.

### 2. Importare SOLO 3–5 plugin in qBittorrent

**Regola d'oro anni 2000:** *meglio 3 attrezzi buoni che 50 arrugginiti!*

Non importare MAI tutta la cartella dentro qBittorrent: con troppi plugin la ricerca diventa lentissima, piena di doppioni e piena di errori. Scegli solo i **3–5** che ti servono davvero:

1. Apri **qBittorrent** e vai nella scheda **`Ricerca`**.
2. In basso a destra clicca su **`Plugin di ricerca...`**.
3. Clicca su **`Installa un nuovo plugin`**.
4. Scegli **`File locale`**.
5. Seleziona **uno** dei pochi file `.py` che hai scelto (scaricato a mano oppure dalla cartella `qBittorrent_Plugins_Scraped/`).
6. Ripeti per gli altri 2–4 plugin desiderati.

---

## Jackett e Prowlarr — Quando i plugin `.py` non bastano

A volte i siti cambiano pagina e i piccoli plugin `.py` smettono di funzionare. Quando succede, molte persone usano **Jackett** oppure **Prowlarr**.

### Cosa sono (spiegati semplici)?

Sono due **programmini gratuiti** che girano in locale sul tuo PC e si controllano **direttamente dal browser** (Chrome, Edge, Firefox). Fanno da "centralino" tra tanti siti di ricerca e qBittorrent.

### Cos'è Torznab?

**Torznab** è semplicemente una "lingua comune" (un formato standard di scambio dati) con cui qBittorrent chiede i risultati a Jackett o Prowlarr usando un **indirizzo locale** e una **chiave segreta (API key)**.

### Indirizzi locali nel browser

Quando sono accesi sul tuo computer, di solito li apri così:

| Programma | Indirizzo da scrivere nel browser | Porta |
|---|---|---|
| **Jackett** | `http://127.0.0.1:9117` | **9117** |
| **Prowlarr** | `http://127.0.0.1:9696` | **9696** |

*(Importante: la tua API key è come una password. Non pubblicarla online e non incollarla mai dentro i file di questa cartella!)*

### Pro e Contro a confronto

| Soluzione | Pro | Contro |
|---|---|---|
| **Plugin `.py` diretti** | Facilissimi, nessun altro programma da tenere acceso | Ogni tanto smettono di funzionare quando un sito cambia |
| **Jackett** (`:9117`) | Molto maturo, supporta tantissimi siti e si collega bene a qBittorrent | Interfaccia un po' essenziale; un programma in più da tenere aperto |
| **Prowlarr** (`:9696`) | Pannello moderno e ordinato, ottimo se usi più app insieme | Richiede un pochino di pratica in più nella prima configurazione |

### Quando usarli?

- Resta sui **plugin `.py` diretti** se fai ricerche ogni tanto su pochi siti pubblici che funzionano già.
- Passa a **Jackett** se vuoi un ponte solido con siti che i plugin `.py` non riescono più a leggere.
- Scegli **Prowlarr** se vuoi gestire molti siti in un unico pannello moderno.

---

## Avviso legale e sicurezza

- **Uso lecito di BitTorrent:** BitTorrent è una tecnologia legale, usata ogni giorno per scaricare **distribuzioni Linux (ISO)**, software **open source**, archivi **Creative Commons**, dataset pubblici e opere di **pubblico dominio**.
- **Niente copyright non autorizzato:** non usare questa guida o gli strumenti qui descritti per scaricare o condividere materiale protetto da copyright senza permesso. Sei tu il responsabile di come usi i programmi sul tuo PC.
- **Proteggi le tue password e i tuoi dati:**
  - Non mettere **mai** dentro questa cartella password, passkey, cookie di sessione, file `.env` o API key di Jackett/Prowlarr.
  - Se un giorno carichi questa cartella su GitHub, controlla prima con `git status` cosa stai inviando e tieni sempre aggiornato `.gitignore`.
  - Apri sempre col Blocco Note (o controlla con `ispeziona_plugin.py`) i plugin `.py` di terze parti prima di installarli.

---

## Licenza

Il testo originale di questa guida e gli script originali di questa cartella (`scarica_plugin.py`, `ispeziona_plugin.py`) sono distribuiti con **Licenza MIT** — vedi [LICENSE](LICENSE).

I plugin `.py` di terze parti scaricati dalla Wiki **non** fanno parte di questo progetto e seguono le licenze dei rispettivi autori.

---

*Buon utilizzo e buon download legale!*
