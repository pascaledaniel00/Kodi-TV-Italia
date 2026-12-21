# Kodi TV Italia

Progetto per creare un bouquet IPTV italiano per Kodi, basato esclusivamente su flussi gratuiti e autorizzati dagli editori.

**Obiettivo:** massima copertura nazionale e regionale, con priorità alla Lombardia e a Top Calcio 24.

## Stato del progetto

Questa è la prima base tecnica. Non contiene ancora una playlist popolata: un canale entra nel bouquet M3U solo dopo aver verificato sia la titolarità/autorizzazione della fonte sia la compatibilità tecnica con Kodi PVR IPTV Simple Client.

| Area | Stato |
|---|---|
| Struttura repository e criteri di ammissione | Avviata |
| Top Calcio 24 | Fonte ufficiale individuata; integrazione M3U non ancora verificata |
| Canali nazionali | Da verificare singolarmente |
| Emittenti regionali/locali | Censimento e verifica in corso |
| M3U + XMLTV | Da generare dopo l'audit |
| Installazione Fire TV / Kodi | Da testare |

## Architettura prevista

- **Kodi PVR IPTV Simple Client**: motore Live TV ufficiale Kodi per playlist M3U e guida XMLTV.
- **Catalogo del progetto**: registro delle emittenti, fonti, stato di verifica, gruppi e metadati.
- **Generatore**: produce M3U e, quando disponibili fonti EPG affidabili, XMLTV.
- **GitHub Actions**: controlli automatici e aggiornamento periodico senza rimuovere canali per errori temporanei.
- **Accessi esterni ufficiali**: app o pagine web dell'editore quando il servizio non offre uno stream M3U autorizzato.

## Regola fondamentale: legalità prima della quantità

La presenza di un URL in una playlist pubblica, in un repository IPTV o in un motore di ricerca **non dimostra** che la ritrasmissione sia autorizzata. Non importiamo automaticamente playlist di terzi e non includiamo link a canali pay, stream estratti da servizi con DRM o mirror non riconducibili all'editore.

Ogni voce deve avere:
1. editore/emittente identificato;
2. pagina ufficiale che pubblica la diretta o documenta la distribuzione;
3. URL di streaming pubblicato dall'editore o autorizzazione verificabile;
4. compatibilità tecnica testata in Kodi;
5. EPG solo se la corrispondenza del canale è attendibile.

## Top Calcio 24

Mediapason indica come modalità ufficiali di visione il proprio sito, YouTube e l'app Top Calcio 24. La diretta YouTube ufficiale è quindi il fallback iniziale. Non convertiremo il player YouTube in un URL HLS/M3U estratto: prima occorre una modalità d'integrazione supportata e autorizzata dall'editore.

- [Pagina ufficiale Mediapason](https://www.mediapason.it/topcalcio24/)
- [Canale YouTube ufficiale QSVS / Telelombardia](https://www.youtube.com/@QsvsTopCalcio24)
- [App Top Calcio 24 su App Store](https://apps.apple.com/it/app/top-calcio-24/id1607350456)

## Installazione prevista

1. Installare Kodi.
2. Installare dal repository ufficiale Kodi **PVR IPTV Simple Client**.
3. Configurare l'URL M3U e, quando disponibile, l'URL XMLTV pubblicati da questo repository.
4. Abilitare Live TV nelle impostazioni di Kodi.

La configurazione finale e gli URL saranno documentati quando il bouquet avrà superato i controlli automatici e i test su dispositivo.

## Struttura

- `catalog/channels.json`: catalogo controllato delle emittenti.
- `docs/SOURCE_POLICY.md`: criteri di ammissione e livelli di verifica.
- `docs/ROADMAP.md`: fasi di sviluppo e test.
- `scripts/build.py`: validazione e generazione della playlist.
- `output/italia.m3u`: playlist generata (inizialmente senza canali non verificati).

## Licenza

Il codice originale del progetto è rilasciato con licenza MIT. I marchi, i loghi, i programmi e i flussi restano di proprietà dei rispettivi titolari. Il progetto non ospita né ritrasmette contenuti video.