# Roadmap

## Fase 1 — Fondamenta
- [x] Repository e struttura iniziale.
- [x] Criteri di ammissione delle fonti.
- [x] Individuazione della presenza ufficiale online di Top Calcio 24.
- [x] Primo registro di accessi web/app nazionali e lombardi (13 voci).
- [x] Generazione separata M3U e accessi esterni.
- [ ] Verifica editoriale/tecnica dei singoli endpoint M3U.
- [ ] Prima playlist M3U non vuota con soli stream A.

## Fase 2 — Copertura
- [x] Estendere il registro nazionale a Sky TG24, SuperTennis TV e Canale Italia.
- [ ] Completare il censimento dei canali nazionali in chiaro.
- [ ] Ampliare Lombardia: Milano, Varese, Como, Bergamo, Brescia, Cremona, Mantova, Pavia, Sondrio e Lodi.
- [ ] Estendere il censimento alle altre 19 regioni.
- [ ] Verificare fonti ufficiali e autorizzazioni per ogni canale.
- [ ] Assegnare LCN solo quando verificato per il territorio.

## Fase 3 — Esperienza TV
- [ ] Gruppi: Rai, generalisti, news, sport, bambini, musica, istituzionali, regionali e locali.
- [ ] Loghi con uso consentito e URL stabili.
- [ ] EPG XMLTV con mapping verificato.
- [ ] Preferiti, ultimo canale e comportamento di avvio in Kodi.

## Fase 4 — Automazione
- [x] Validazione JSON e generazione playlist/registro accessi.
- [ ] Controllo HTTP e riproducibilità degli stream A.
- [ ] Aggiornamento pianificato e report delle variazioni.
- [ ] Conservazione temporanea dei flussi con errori intermittenti.
- [ ] Pubblicazione GitHub Pages o release degli artefatti.

## Fase 5 — Dispositivi
- [ ] Test su Fire TV Stick 2ª generazione (ambiente di compatibilità).
- [ ] Test su nuova Fire TV Stick Fire OS (piattaforma obiettivo).
- [ ] Verifica memoria, tempi di avvio, cambio canale e stabilità.
- [ ] Istruzioni di installazione e recupero.

## Criteri di rilascio

Non dichiarare il progetto pronto finché:
- ogni canale M3U è classificato A;
- playlist e XMLTV sono validi;
- non ci sono URL duplicati o canali non autorizzati;
- i canali prioritari sono testati su Kodi;
- il test su Fire TV è stato completato.
