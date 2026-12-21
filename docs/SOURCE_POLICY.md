# Politica di verifica delle fonti

## Stati

- **A — Ufficiale e testato:** pagina dell'editore e URL di streaming pubblicato/autorizzato dall'editore; riproduzione Kodi verificata. Ammesso in M3U.
- **B — Ufficiale, ma non M3U:** diretta disponibile su sito/app/YouTube ufficiale, ma nessun endpoint M3U autorizzato e testato. Presente solo nella sezione accessi ufficiali esterni.
- **C — Candidato:** emittente identificata, ma fonte o autorizzazione tecnica non ancora verificate. Non compare nella playlist.
- **X — Escluso:** fonte non ufficiale, mirror, stream estratto da servizio terzo, canale pay/DRM o autorizzazione non dimostrabile.

## Controlli obbligatori

1. Verificare che il dominio o il canale sia controllato dall'editore o esplicitamente indicato dall'editore.
2. Distinguere la disponibilità gratuita dalla licenza di ritrasmissione: una diretta gratuita sul web non implica automaticamente il permesso di redistribuirne l'URL in una playlist.
3. Non aggirare DRM, autenticazione, geoblocchi o protezioni tecniche.
4. Non usare link presi da aggregatori IPTV come prova di autorizzazione.
5. Testare il flusso su Kodi e registrare data, formato e risultato.
6. Rimuovere dalla playlist solo dopo controlli ripetuti; conservare lo storico per evitare oscillazioni dovute a guasti temporanei.

## Esempio: Top Calcio 24

Mediapason documenta la visione tramite sito ufficiale, YouTube e app. In assenza di un endpoint M3U pubblicato o autorizzato, lo stato è **B**: accesso esterno ufficiale, non canale M3U.

## Fonti di catalogazione

Repository pubblici come Nanobuo/iptv-italia, Free-TV/IPTV e iptv-org possono essere consultati per scoprire nomi di emittenti e possibili pagine ufficiali. Non costituiscono, da soli, prova di autorizzazione dei singoli URL.