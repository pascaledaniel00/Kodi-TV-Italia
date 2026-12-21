# Politica delle fonti

## Stati e ammissione

- **Approvato per M3U:** fonte dell'editore identificata, endpoint pubblicato o esplicitamente autorizzato dall'editore, condizioni d'uso compatibili con l'inserimento in playlist e test di riproduzione Kodi registrato.
- **Accesso esterno ufficiale:** sito, app o canale ufficiale utilizzabile dall'utente, ma nessun endpoint M3U autorizzato e testato.
- **Da verificare:** candidato trovato in repository pubblici o directory; non è automaticamente ufficiale né autorizzato.
- **Escluso:** pay TV, radio, VOD, mirror, URL non attribuibile all'editore, stream estratto da app/player protetti, autenticazione o DRM aggirati.

## Uso dell'upstream Nanobuo

Nanobuo/iptv-italia è usato come indice per nomi, metadati, regioni, LCN e possibili stream. Il suo README dichiara playlist nazionali e regionali, aggiornamento automatico e una guida XMLTV. Dichiara inoltre che alcuni flussi geobloccati vengono mantenuti senza verifica perché GitHub Actions non gira in Italia.

Quindi:
1. La presenza di un canale nell'upstream non equivale a verifica indipendente.
2. Il controllo eseguito da GitHub Actions non dimostra la raggiungibilità dall'Italia.
3. Il controllo tecnico non dimostra il diritto di redistribuire il link.
4. Le playlist di questo progetto includono solo ID esplicitamente approvati in `catalog/approved_channels.json`.
5. Ogni approvazione deve fissare l'URL esatto, indicare una prova HTTPS dell'editore, la motivazione e data/dispositivo del test Kodi. Se l'URL upstream cambia, il canale torna automaticamente in revisione.

## Top Calcio 24

Priorità editoriale, ma non viene trasformato in M3U a partire da YouTube o da un player web. In assenza di endpoint ufficiale/autorizzato, si usa l'accesso esterno ufficiale.

## EPG

La guida upstream è collegata come sorgente XMLTV. La copertura dei canali locali può essere limitata; non si inventano programmi o associazioni EPG.
