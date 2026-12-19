# [GUIDA] qBittorrent Search Plugins su Windows — Dalla A alla Z (stile forum anni 2000!)

Ciao! Se stai cercando di far funzionare la **scheda Ricerca** di **qBittorrent** su Windows senza impazzire tra link rotti, pagine HTML spacciate per script e il Microsoft Store che si apre da solo ogni volta che scrivi `python`, sei nel posto giusto.

Prenditi una bibita fresca, segui i passaggi **uno per uno** e in pochi minuti avrai tutto pronto.

---

## Cosa c'è dentro questa cartella?

| File | A cosa serve |
|---|---|
| `README.md` | Questa guida passo-passo |
| `scarica_plugin.py` | **Helper locale opzionale** generato dal progetto (già presente in questa cartella, non va scaricato a parte) che scarica i plugin `.py` elencati nella Wiki ufficiale dei plugin non ufficiali di qBittorrent |
| `ispeziona_plugin.py` | **Helper locale opzionale** di lettura statica: elenca dimensione, prime righe, tag HTML e import di rete/sistema dei `.py` in `qBittorrent_Plugins_Scraped/` senza eseguirli |
| `requirements.txt` | Elenco delle librerie Python necessarie (`requests` e `beautifulsoup4`) |
| `.gitignore` | Evita di caricare su GitHub file temporanei, plugin scaricati, report e credenziali |
| `LICENSE` | Licenza MIT per il testo e il codice originali di questo repository |

> **[NOTA]** I file scaricati da `scarica_plugin.py` finiscono nella cartella `qBittorrent_Plugins_Scraped/` e nel file `report_download.txt`. Entrambi sono esclusi da Git tramite `.gitignore`, così il repository resta pulito.

---

## PARTE 1 — Configurazione base di qBittorrent (essenziale)

Questa è la parte **obbligatoria** per far funzionare la scheda **Ricerca** di qBittorrent su Windows. Non richiede alcuno script di download automatico.

### Passo 1 — Installare Python 3 su Windows (e zittire il Microsoft Store!)

qBittorrent ha bisogno di **Python 3** per far girare il motore di ricerca e i suoi plugin `.py`.

1. Vai sul sito ufficiale: https://www.python.org/downloads/
2. Scarica l'installer per **Windows** (Python 3.x).
3. Avvia l'installer e, **PRIMA** di cliccare su *Install Now*, metti assolutamente la spunta su:
   - **`Add python.exe to PATH`** *(fondamentale! Senza questa spunta Windows non sa dove si trova Python).*
4. Completa l'installazione e riapri eventuali terminali già aperti.

#### Trucco salva-nervi: disattivare gli alias del Microsoft Store

Su Windows 10 e Windows 11 ci sono degli "alias finti" che aprono il Microsoft Store quando digiti `python` o `python3`. Disattiviamoli subito:

1. Apri **Start** e digita: **`Gestisci gli alias di esecuzione delle app`** (in alternativa: *Impostazioni → App → Impostazioni avanzate delle app → Alias di esecuzione app*).
2. Scorri l'elenco e porta su **Disattivato** entrambe le voci:
   - **`python.exe`** (*Programma di installazione app*)
   - **`python3.exe`** (*Programma di installazione app*)

#### Verifica veloce

Apri **Prompt dei comandi** o **PowerShell** e scrivi:

```powershell
python --version
```

Se ti risponde qualcosa come `Python 3.12.x` (o superiore) invece di aprire lo Store: **ottimo, Passo 1 superato!**

### Passo 2 — Installare qBittorrent e attivare la scheda Ricerca

1. Scarica **qBittorrent** solo dal sito ufficiale: https://www.qbittorrent.org/download
2. Installalo lasciando le opzioni predefinite (evita eventuali offerte opzionali se presenti in vecchi installer).
3. Apri qBittorrent.
4. Nella barra dei menu in alto, clicca su:
   - **`Visualizza`** → **`Motore di ricerca`**

Come per magia, vicino a *Trasferimenti* apparirà la nuova scheda **`Ricerca`**.

> **[TIP]** Se qBittorrent ti dice che non trova Python anche dopo averlo installato, chiudilo completamente (anche dall'icona vicino all'orologio) e riaprilo.

> **[OK — CONFIGURAZIONE BASE COMPLETA]** A questo punto la ricerca base di qBittorrent è già operativa e puoi anche fermarti qui: puoi scaricare a mano uno o più singoli file `.py` dalla Wiki ufficiale e saltare direttamente alla sezione **[Importazione selettiva di pochi `.py` in qBittorrent](#importazione-selettiva-di-pochi-py-in-qbittorrent)** senza usare alcuno script.

---

## PARTE 2 (OPZIONALE) — Usare l'helper locale `scarica_plugin.py`

> **[OPZIONALE]** Questa sezione **non è necessaria** per usare qBittorrent. Serve solo se preferisci scaricare in blocco i link `.py` elencati nella Wiki in una cartella locale per poi scegliere con calma i pochi che ti interessano.

Il file **`scarica_plugin.py`** è un **helper locale generato direttamente da questo progetto** ed è già pronto in questa cartella: **non serve averlo già scaricato a mano prima** da altri siti.

> **[AVVISO DI SICUREZZA — LEGGI PRIMA DI ESEGUIRE]** Prima di lanciare `scarica_plugin.py`, **aprilo e leggilo** con il Blocco Note o con un editor (come VS Code). Si tratta di uno **script di scraping/download generato automaticamente e non di un file firmato digitalmente**: è buona norma verificare di persona quali URL legge, come gestisce i file e in quali cartelle scrive prima di eseguirlo sul proprio PC.

In sintesi, lo script legge la Wiki ufficiale dei plugin non ufficiali di qBittorrent, risolve eventuali link relativi, trasforma i link GitHub `/blob/` in link diretti `raw.githubusercontent.com`, usa uno `User-Agent` dedicato e **scarta automaticamente le pagine HTML** che si fingono file `.py`.

Apri **PowerShell** o **Prompt dei comandi** dentro la cartella di questo repository.

### Metodo consigliato (con ambiente virtuale `.venv`)

Così non sporchi il Python di sistema:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scarica_plugin.py
```

*(Se PowerShell blocca l'attivazione di `.venv`, puoi usare direttamente il Prompt dei comandi `cmd` con `.venv\Scripts\activate.bat`, oppure il metodo rapido qui sotto.)*

### Metodo rapido (diretto)

```powershell
pip install -r requirements.txt
python scarica_plugin.py
```

### Cosa ottieni alla fine?

- **`qBittorrent_Plugins_Scraped/`** → contiene i file `.py` scaricati e superati i controlli di base.
- **`report_download.txt`** → un riassunto leggibile con:
  - quanti link `.py` sono stati trovati,
  - quali file sono stati salvati correttamente,
  - quali risposte sono state scartate perché erano HTML mascherato da `.py`,
  - eventuali errori di rete o HTTP (es. link vecchi o rimossi).

> **[ATTENZIONE]** Nella Wiki pubblica ci sono anche plugin abbandonati da anni. È normalissimo che qualche link dia errore `404` o venga scartato!

---

## Importazione selettiva di pochi `.py` in qBittorrent

Questa procedura vale sia per i file `.py` che hai **scaricato manualmente** dalla Wiki (se hai seguito solo la Parte 1), sia per quelli salvati in `qBittorrent_Plugins_Scraped/` (se hai eseguito la Parte 2 opzionale).

**Regola d'oro anni 2000:** *meglio 3 ferri buoni che 50 arrugginiti!*

Non importare MAI decine di plugin (o tutta la cartella `qBittorrent_Plugins_Scraped/`) dentro qBittorrent. Scegli solo **3–5 plugin** che ti servono davvero. Perché?

- **Velocità:** meno plugin attivi = ricerche più rapide e meno timeout.
- **Pulizia:** eviti decine di duplicati, falsi positivi e risultati fuori tema.
- **Affidabilità:** molti plugin vecchi smettono di funzionare quando il sito sorgente cambia grafica o API.

### Come importare i file `.py` scelti

1. In qBittorrent, apri la scheda **`Ricerca`**.
2. In basso a destra clicca su **`Plugin di ricerca...`**.
3. Nella finestra che si apre, clicca su **`Installa un nuovo plugin`**.
4. Seleziona **`File locale`**.
5. Scegli **solo** i file `.py` che vuoi davvero installare (dalla tua cartella di download manuale oppure da `qBittorrent_Plugins_Scraped/`).
6. Ripeti per gli altri 2–4 plugin che ti interessano.

> **[TIP]** Prima di installare un plugin `.py` di terze parti, puoi lanciare `python ispeziona_plugin.py` (oppure `python ispeziona_plugin.py percorso\cartella`).
> Lo script legge in modo **esclusivamente statico** i `.py` in `qBittorrent_Plugins_Scraped/`, senza importarli né eseguirli.
> Mostra dimensione, prime righe ed eventuali tag HTML o import di rete/sistema da controllare a mano con un editor.

---

## Jackett e Prowlarr — Quando i plugin `.py` non bastano

A volte i classici plugin `.py` di qBittorrent non riescono a stare al passo con i siti che cambiano spesso struttura, protezioni anti-bot o login. È qui che entrano in gioco **Jackett** e **Prowlarr**.

### Cosa sono?

Sono programmi che girano **in locale sul tuo PC** (o sul tuo server casalingo) e fanno da **"traduttori" / aggregatori** tra i vari indexer (pubblici o privati) e le tue app, inclusa la scheda Ricerca di qBittorrent (tramite un apposito plugin bridge).

### Cos'è Torznab?

**Torznab** è uno standard API (basato su XML, ispirato a Newznab) che permette di interrogare siti diversi nello stesso identico modo. In pratica, invece di scrivere un parser diverso in qBittorrent per ogni sito, Jackett e Prowlarr espongono un **URL locale + una API key**: qBittorrent (o altri tool compatibili) manda la ricerca in formato standard e riceve risultati ordinati.

### Porte locali tipiche

Di solito, quando sono in esecuzione sul tuo PC, si aprono nel browser a questi indirizzi:

| Strumento | Indirizzo locale tipico | Porta |
|---|---|---|
| **Jackett** | `http://127.0.0.1:9117` | **9117** |
| **Prowlarr** | `http://127.0.0.1:9696` | **9696** |

*(Ricorda: non pubblicare mai online la tua API key di Jackett o Prowlarr e non inserirla nei file del repository!)*

### Pro e Contro a confronto

| Soluzione | Pro | Contro |
|---|---|---|
| **Plugin `.py` diretti** | Semplicissimi, zero servizi extra da tenere accesi, leggeri | Si rompono spesso quando i siti cambiano; niente gestione centralizzata |
| **Jackett** (`:9117`) | Maturo, compatibile con tantissimi indexer, facile da collegare a qBittorrent tramite Torznab | Un po' più macchinoso da configurare se usi molte app; interfaccia "essenziale" |
| **Prowlarr** (`:9696`) | Moderno, sincronizza automaticamente gli indexer con altre app compatibili (es. stack *\*arr*), ottime statistiche | Richiede un servizio in background leggermente più strutturato |

### Quando usarli?

- Resta sui **plugin `.py` diretti** se fai ricerche sporadiche su pochi sorgenti pubblici che funzionano già bene.
- Passa a **Jackett** se vuoi un ponte solido e diretto verso qBittorrent per indexer che i plugin `.py` non coprono o non mantengono aggiornati.
- Scegli **Prowlarr** se vuoi gestire **tutti** gli indexer in un unico pannello moderno e sincronizzarli facilmente tra più applicazioni.

---

## Avviso legale e sicurezza

- **Uso lecito di BitTorrent:** BitTorrent è un protocollo neutro e legittimo, usato ogni giorno per scaricare **distribuzioni Linux (ISO)**, software **open source**, dataset pubblici, archivi **Creative Commons** e opere di **pubblico dominio**.
- **Rispetto del copyright:** non utilizzare questo repository né i plugin di ricerca per scaricare o condividere materiale protetto da copyright senza autorizzazione. Sei l'unico responsabile dell'uso che fai degli strumenti sul tuo computer.
- **Sicurezza e privacy del repository:**
  - **Non salvare e non committare MAI** nel repository password, passkey di tracker privati, cookie di sessione, file `.env` o API key di Jackett/Prowlarr.
  - Prima di fare un `git commit` o un `git push`, controlla sempre cosa stai inviando con `git status`.
  - Verifica sempre il `.gitignore` (esclude già `qBittorrent_Plugins_Scraped/`, `report_download.txt`, `__pycache__/`, `*.py[cod]`, `.venv/`, `venv/` e `.env`).
  - I plugin `.py` presenti nella Wiki sono mantenuti da terze parti: ispeziona il codice prima di eseguirli o installarli.

---

## Licenza

Il testo originale di questa guida e il codice originale di questo repository (`scarica_plugin.py`, ecc.) sono rilasciati sotto **Licenza MIT** — vedi il file [LICENSE](LICENSE).

I plugin di terze parti eventualmente scaricati dalla Wiki **non** fanno parte di questo repository e restano soggetti alle licenze scelte dai rispettivi autori.

---

*Buona navigazione e buon download legale!*
