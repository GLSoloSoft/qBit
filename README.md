<p align="center">
  <img src="assets/header.svg" alt="qBittorrent Search Plugins - Guida rapida Windows" width="100%">
</p>

<p align="center">
  <img src="assets/badge-windows.svg" alt="Sistema: Windows 10/11">
  &nbsp;
  <img src="assets/badge-python.svg" alt="Motore: Python 3">
  &nbsp;
  <img src="assets/badge-mit.svg" alt="Licenza: MIT">
</p>

---

## 1. Obiettivo e risultato finale

Questa guida attiva la scheda **Ricerca** di qBittorrent su Windows.
Alla fine scarichi e importi tutti i plugin dalla Wiki ufficiale in un solo passaggio.

---

## 2. Prerequisiti

- Un PC con Windows 10 o Windows 11 e connessione Internet attiva.
- Questa cartella locale con gli script `scarica_plugin.py` e `ispeziona_plugin.py` e il file `requirements.txt`.
- L'installer di Python 3 dal sito ufficiale: https://www.python.org/downloads/
- L'installer di qBittorrent dal sito ufficiale: https://www.qbittorrent.org/download

> [!WARNING]
> Leggi `scarica_plugin.py` con **Blocco note** prima di eseguirlo.
> Lo script scarica file da Internet e non ha una firma digitale.

---

## 3. Procedura passo-passo

### 3.1 Installa Python 3

1. Avvia l'installer di Python 3.
2. Spunta la casella **Add python.exe to PATH** nella prima schermata.
3. Clicca su **Install Now**.
4. Clicca su **Close** al termine dell'installazione.
5. Apri **Gestisci gli alias di esecuzione delle app** dal menu <kbd>Start</kbd>.
6. Imposta la voce **python.exe** su **Disattivato**.
7. Imposta la voce **python3.exe** su **Disattivato**.

### 3.2 Attiva la scheda Ricerca in qBittorrent

1. Installa qBittorrent con le opzioni predefinite.
2. Apri qBittorrent.
3. Clicca sul menu **Visualizza** nella barra superiore.
4. Seleziona la voce **Motore di ricerca** per mostrare la scheda **Ricerca**.

### 3.3 Personalizza la cartella per il tuo PC (opzionale)

> [!NOTE]
> Salta la sezione 3.3 per usare la cartella predefinita `qBittorrent_Plugins_Scraped`.

| File | Riga in cima al file | Funzione | Esempio per il tuo PC |
|---|---|---|---|
| `scarica_plugin.py` | `CARTELLA` | Cartella di salvataggio dei plugin `.py` | `CARTELLA = r"C:\Users\TuoNome\Desktop\Plugin_qBit"` |
| `scarica_plugin.py` | `FILE_REPORT` | Percorso del file di riepilogo | `FILE_REPORT = r"report_download.txt"` |
| `scarica_plugin.py` | `TIMEOUT_SECONDI` | Secondi di attesa massima per ogni sito | `TIMEOUT_SECONDI = 30` |
| `ispeziona_plugin.py` | `CARTELLA` | Cartella dei plugin `.py` da controllare | Usa lo stesso valore scelto in `scarica_plugin.py` |
| `ispeziona_plugin.py` | `RIGHE_ANTEPRIMA` | Numero di righe mostrate per ogni file | `RIGHE_ANTEPRIMA = 5` |

1. Fai clic destro su `scarica_plugin.py` in **Esplora file**.
2. Seleziona **Apri con** e scegli **Blocco note**.
3. Modifica il percorso tra virgolette nella riga `CARTELLA` in cima al file.
4. Mantieni la lettera `r` davanti alla prima virgoletta.
5. Premi <kbd>Ctrl</kbd> + <kbd>S</kbd> per salvare il file.
6. Apri `ispeziona_plugin.py` con **Blocco note**.
7. Incolla lo stesso percorso nella riga `CARTELLA` in cima al file.
8. Premi <kbd>Ctrl</kbd> + <kbd>S</kbd> per salvare il file.

### 3.4 Scarica e controlla i plugin

1. Apri questa cartella in **Esplora file**.
2. Clicca sulla barra dell'indirizzo in alto.
3. Digita `cmd` nella barra dell'indirizzo.
4. Premi <kbd>Invio</kbd> per aprire il **Prompt dei comandi** in questa cartella.
5. Esegui questo comando nel **Prompt dei comandi** per installare le librerie richieste:
   ```cmd
   pip install -r requirements.txt
   ```
6. Esegui questo comando per scaricare tutti i plugin dalla Wiki:
   ```cmd
   python scarica_plugin.py
   ```
7. Esegui questo comando per controllare i plugin come testo senza avviarli:
   ```cmd
   python ispeziona_plugin.py
   ```
8. Apri con **Blocco note** eventuali file `.py` segnalati con tag HTML o import sospetti.

### 3.5 Importa tutti i plugin in qBittorrent

1. Apri la scheda **Ricerca** in qBittorrent.
2. Clicca sul pulsante **Plugin di ricerca...** in basso a destra.
3. Clicca su **Installa un nuovo plugin**.
4. Clicca su **File locale**.
5. Apri la cartella `qBittorrent_Plugins_Scraped` (o la tua cartella personalizzata).
6. Premi <kbd>Ctrl</kbd> + <kbd>A</kbd> per selezionare tutti i file `.py`.
7. Clicca su **Apri** per importare tutti i plugin.
8. Clicca su **OK** sugli eventuali avvisi relativi a vecchi plugin non supportati.

---

## 4. Controllo finale

1. Apri `report_download.txt` con **Blocco note** per verificare il numero di plugin scaricati.
2. Apri la scheda **Ricerca** in qBittorrent.
3. Digita `ubuntu` nel campo di ricerca.
4. Premi <kbd>Invio</kbd> per avviare la ricerca.
5. Verifica che la tabella mostri risultati provenienti da più plugin.

> [!TIP]
> Fai clic destro su un plugin in **Plugin di ricerca...** e rimuovi la spunta **Abilitato** se non risponde.

---

## 5. Errori comuni

### Errore 1 — Il comando `python` apre il Microsoft Store o restituisce un errore

- **Causa:** Gli alias di Windows sono ancora attivi oppure Python manca nella variabile `PATH`.
- **Come evitarlo:** Disattiva `python.exe` e `python3.exe` in **Gestisci gli alias di esecuzione delle app**. Reinstalla Python 3 spuntando la casella **Add python.exe to PATH**.

### Errore 2 — Errore sul percorso `CARTELLA` o nessun file trovato nel controllo

- **Causa:** Manca la lettera `r` davanti alle virgolette oppure i due script puntano a cartelle diverse.
- **Come evitarlo:** Scrivi il percorso nel formato `r"C:\Users\TuoNome\Desktop\Plugin_qBit"`. Imposta lo stesso valore di `CARTELLA` sia in `scarica_plugin.py` sia in `ispeziona_plugin.py`.

---

<details>
<summary><strong>Riferimenti aggiuntivi: Jackett e Prowlarr (opzionali), Sicurezza e Licenza MIT</strong></summary>

<br>

### Alternativa opzionale: Jackett e Prowlarr

Jackett e Prowlarr sono servizi locali opzionali.
Usano lo standard **Torznab** (URL locale + API key) per collegare molti siti a qBittorrent.
Usali solo se i plugin `.py` smettono di funzionare a causa di blocchi anti-bot.

| Strumento | Indirizzo locale nel browser | Porta predefinita | Quando sceglierlo |
|---|---|---|---|
| **Plugin `.py`** | Nessuno (integrati in qBittorrent) | — | Ricerca immediata senza programmi aggiuntivi in esecuzione |
| **Jackett** | `http://127.0.0.1:9117` | `9117` | Collegamento diretto e leggero verso qBittorrent |
| **Prowlarr** | `http://127.0.0.1:9696` | `9696` | Gestione centralizzata moderna per più applicazioni |

### Avviso legale e sicurezza

- BitTorrent è un protocollo lecito per scaricare ISO Linux, software open source e opere con licenza libera.
- Non scaricare o condividere materiale protetto da copyright senza autorizzazione.
- Non salvare password, cookie, file `.env` o API key dentro questa cartella.
- Se modifichi `CARTELLA` e usi Git, aggiungi il nome della nuova cartella nel file `.gitignore`.

### Licenza

Il testo e gli script originali di questo repository sono rilasciati sotto licenza MIT ([LICENSE](LICENSE)).
I plugin scaricati dalla Wiki appartengono ai rispettivi autori.

</details>
