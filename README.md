# Kodi TV Italia

Bouquet IPTV gratuito per Kodi, con priorità alla copertura nazionale, alle emittenti locali della Lombardia e a Top Calcio 24.

## Architettura

Il progetto usa **Nanobuo/iptv-italia** come catalogo upstream per scoprire canali, metadati, regioni, numerazione LCN e disponibilità EPG. Non ne copia gli script e non importa automaticamente i flussi.

- Playlist upstream: https://raw.githubusercontent.com/Nanobuo/iptv-italia/main/lista_italia.m3u
- Mappa regionale upstream: https://raw.githubusercontent.com/Nanobuo/iptv-italia/main/regioni.csv
- EPG upstream: https://github.com/Nanobuo/iptv-italia/releases/download/dati/guida.xml.gz
- Repository upstream: https://github.com/Nanobuo/iptv-italia

La pipeline genera un rapporto di revisione e inserisce nelle playlist solo gli ID presenti in `catalog/approved_channels.json`, con URL stream esatto, prova HTTPS dell'editore, motivazione documentata e test Kodi registrato. La presenza in una playlist pubblica di terzi non prova, da sola, il diritto di redistribuire il flusso.

## Playlist generate

- `output/italia.m3u` — bouquet nazionale + locali approvati.
- `output/nazionali.m3u` — canali con LCN nazionale approvati.
- `output/lombardia.m3u` — bouquet Lombardia approvato.
- `output/milano-lombardia.m3u` — selezione locale Milano/Lombardia approvata.
- `output/review-upstream.json` — canali individuati upstream ma non ancora ammessi.

Le playlist possono restare vuote finché non vengono documentate le autorizzazioni richieste: è intenzionale e impedisce di spacciare candidati per canali verificati.

## Kodi

Usare **PVR IPTV Simple Client** e configurare la playlist M3U desiderata. Per la guida, impostare l'URL XMLTV upstream. La copertura EPG dei canali locali può essere limitata; non vengono inventati programmi o associazioni EPG.

## Top Calcio 24

Top Calcio 24 resta una priorità. Finché non viene individuato un endpoint M3U ufficiale/autorizzato, resta negli accessi esterni: sito e canale YouTube ufficiali Mediapason. Non convertiamo il player YouTube in un flusso M3U.

## Aggiornamenti

GitHub Actions aggiorna ogni giorno il rapporto upstream e le playlist generate. Il runner GitHub non è in Italia: il suo esito HTTP non dimostra che un flusso geolocalizzato funzioni dalla rete italiana né che sia autorizzato.

## Criteri e accessi

Vedi [SOURCE_POLICY](docs/SOURCE_POLICY.md). Il catalogo degli accessi web/app è separato dalle playlist PVR. Le fonti candidate regionali sono documentate in [SCOUTING_REGIONALE](docs/SCOUTING_REGIONALE.md).
