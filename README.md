# Kodi TV Italia

Progetto per costruire un bouquet TV italiano per Kodi usando esclusivamente flussi gratuiti e fonti autorizzate dagli editori.

**Obiettivo:** massima copertura nazionale e regionale, con priorità alla Lombardia e a Top Calcio 24.

## Stato del progetto — prima ricognizione

Il catalogo contiene **16 voci ufficiali di accesso web/app** (nazionali e lombarde), ma al momento **zero flussi M3U sono stati ammessi**: la compatibilità tecnica e l'autorizzazione alla pubblicazione in playlist non sono ancora state dimostrate per questi servizi.

Questo non significa che le dirette non funzionino sui rispettivi siti o app. Significa che non le presenteremo come canali PVR Kodi finché non avremo un endpoint ufficiale/autorizzato e testato.

| Area | Stato |
|---|---|
| Repository, struttura e criteri | Avviati |
| Catalogo ufficiale web/app | 16 voci censite |
| Top Calcio 24 | Diretta ufficiale H24 e app Android ufficiale individuate; uso Fire TV da verificare |
| Emittenti lombarde | 9 voci locali/regionali lombarde censite |
| Playlist M3U PVR | 0 canali verificati, correttamente vuota |
| EPG XMLTV | Da costruire su mapping verificati |
| Test Fire TV / Kodi | Da eseguire |

## Architettura

- **Kodi PVR IPTV Simple Client**: motore Live TV per playlist M3U e guida XMLTV.
- **Catalogo**: emittenti, editori, fonti, stato di verifica, gruppi e metadati.
- **Generatore**: produce M3U solo per canali di livello A e un registro separato per i link ufficiali web/app.
- **GitHub Actions**: controlla la coerenza dei file generati.
- **Accessi esterni ufficiali**: siti, app e dirette social degli editori quando non esiste un endpoint M3U autorizzato.

## Stati delle fonti

- **A — Ufficiale e testato:** endpoint pubblicato/autorizzato dall'editore e riproduzione Kodi verificata. Ammesso in M3U.
- **B — Ufficiale web/app:** diretta o piattaforma ufficiale individuata, ma endpoint M3U autorizzato e compatibilità PVR non verificati. Non va nella playlist.
- **C — Candidato:** emittente da approfondire; non va nella playlist.

La presenza di un URL in una playlist pubblica o in un repository IPTV non dimostra l'autorizzazione alla ritrasmissione. Non importiamo automaticamente playlist di terzi e non includiamo canali pay, stream estratti da servizi DRM o mirror non riconducibili all'editore.

## Top Calcio 24

Mediapason indica il proprio sito, YouTube e l'app come modalità ufficiali di visione. La diretta YouTube ufficiale è il fallback iniziale. Non estrarremo il flusso del player YouTube per trasformarlo in un URL M3U.

- [Pagina ufficiale Mediapason](https://www.mediapason.it/topcalcio24/)
- [Canale YouTube ufficiale QSVS](https://www.youtube.com/@QsvsTopCalcio24)
- [App ufficiale Telelombardia TV / Top Calcio 24 su Google Play](https://play.google.com/store/apps/details?id=it.babyloncloud.top_calcio_24)

L'app Android è documentata dallo sviluppatore per smartphone/tablet; non abbiamo ancora verificato la compatibilità con Fire TV. Non è una scorciatoia per creare una playlist M3U.

## Accessi ufficiali già censiti

- [Registro leggibile degli accessi ufficiali](docs/ACCESSI_UFFICIALI.md)
- [Scouting delle emittenti regionali da verificare](docs/SCOUTING_REGIONALE.md)
- [Catalogo JSON](catalog/channels.json)
- [Registro generato JSON](output/accessi-ufficiali.json)

Questi link sono siti/app e **non** vanno inseriti in PVR IPTV Simple Client come se fossero flussi.

## Installazione futura

1. Installare Kodi.
2. Installare dal repository ufficiale Kodi **PVR IPTV Simple Client**.
3. Configurare l'URL M3U e, quando disponibile, l'URL XMLTV pubblicati dal progetto.
4. Abilitare Live TV nelle impostazioni di Kodi.

La configurazione sarà pubblicata solo dopo audit, generazione e test reali.

## Struttura

- `catalog/channels.json`: catalogo controllato.
- `docs/SOURCE_POLICY.md`: criteri di ammissione.
- `docs/ACCESSI_UFFICIALI.md`: siti e app ufficiali.
- `docs/ROADMAP.md`: fasi e test.
- `scripts/build.py`: validazione e generazione.
- `output/italia.m3u`: playlist PVR (solo fonti A).
- `output/accessi-ufficiali.json`: link web/app esterni.

## Licenza

Il codice originale è rilasciato con licenza MIT. Marchi, loghi, programmi e flussi restano di proprietà dei rispettivi titolari. Il progetto non ospita né ritrasmette contenuti video.
