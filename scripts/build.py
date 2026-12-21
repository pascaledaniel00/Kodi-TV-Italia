#!/usr/bin/env python3
"""Build curated Kodi playlists from the Nanobuo public catalogue.

Upstream entries are discovery candidates only. A channel is emitted only when
its ID, exact stream URL, authorization evidence and Kodi test are approved.
"""
from __future__ import annotations
import csv, json, re
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
APPROVALS = ROOT / "catalog" / "approved_channels.json"
UPSTREAM_M3U = "https://raw.githubusercontent.com/Nanobuo/iptv-italia/main/lista_italia.m3u"
UPSTREAM_REGIONS = "https://raw.githubusercontent.com/Nanobuo/iptv-italia/main/regioni.csv"
EPG_URL = "https://github.com/Nanobuo/iptv-italia/releases/download/dati/guida.xml.gz"
EXCLUDED_TERMS = ("radio", "vod", "fast", "on demand")
EXCLUDED_GROUPS = ("radio", "musica e radiovisione", "vod", "fast")

def fetch(url: str) -> str:
    req = Request(url, headers={"User-Agent": "Kodi-TV-Italia/1.0"})
    with urlopen(req, timeout=30) as response:
        return response.read().decode("utf-8-sig")

def attrs(line: str) -> dict[str, str]:
    return dict(re.findall(r'([\w-]+)="([^"]*)"', line))

def parse_m3u(text: str) -> list[dict]:
    result, current = [], None
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("#EXTINF:"):
            a = attrs(line)
            current = {
                "name": line.split(",", 1)[1].strip() if "," in line else a.get("tvg-name", ""),
                "tvg_id": a.get("tvg-id", ""),
                "tvg_name": a.get("tvg-name", ""),
                "logo": a.get("tvg-logo", ""),
                "group": a.get("group-title", "Italia"),
                "lcn": a.get("tvg-chno", ""),
                "stream_url": "",
            }
        elif line and not line.startswith("#") and current is not None:
            current["stream_url"] = line
            result.append(current)
            current = None
    return result

def region_map() -> dict[str, str]:
    rows = csv.DictReader(fetch(UPSTREAM_REGIONS).splitlines(), delimiter=";")
    return {(r.get("canale") or "").strip().casefold(): (r.get("regione") or "").strip()
            for r in rows if r.get("canale") and r.get("regione")}

def is_excluded(item: dict) -> bool:
    name, group = item["name"].casefold(), item["group"].casefold()
    return any(t in name for t in EXCLUDED_TERMS) or any(t in group for t in EXCLUDED_GROUPS)

def load_approvals() -> dict[str, dict]:
    data = json.loads(APPROVALS.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("approved"), list):
        raise SystemExit("approved_channels.json: schema non valido")
    result = {}
    for a in data["approved"]:
        cid = a.get("tvg_id", "")
        evidence = urlparse(a.get("authorization_evidence_url", ""))
        stream = urlparse(a.get("stream_url", ""))
        if not cid or cid in result:
            raise SystemExit(f"ID approvato mancante o duplicato: {cid!r}")
        if evidence.scheme != "https" or not evidence.netloc:
            raise SystemExit(f"{cid}: prova HTTPS dell'editore obbligatoria")
        if stream.scheme != "https" or not stream.netloc:
            raise SystemExit(f"{cid}: URL stream HTTPS esatto obbligatorio")
        if not a.get("approval_basis", "").strip():
            raise SystemExit(f"{cid}: approval_basis obbligatorio")
        if not a.get("kodi_test_date", "").strip() or not a.get("kodi_test_device", "").strip():
            raise SystemExit(f"{cid}: data e dispositivo del test Kodi obbligatori")
        result[cid] = a
    return result

def render(items: list[dict]) -> str:
    lines = [f'#EXTM3U x-tvg-url="{EPG_URL}"']
    for x in sorted(items, key=lambda v: (int(v["lcn"]) if v["lcn"].isdigit() else 9999, v["name"].casefold())):
        a = [f'tvg-id="{x["tvg_id"]}"', f'tvg-name="{x["tvg_name"] or x["name"]}"',
             f'group-title="{x["group"]}"']
        if x["logo"]: a.append(f'tvg-logo="{x["logo"]}"')
        if x["lcn"].isdigit(): a.append(f'tvg-chno="{x["lcn"]}"')
        lines.extend([f'#EXTINF:-1 {" ".join(a)},{x["name"]}', x["stream_url"]])
    return "\n".join(lines) + "\n"

def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    source = parse_m3u(fetch(UPSTREAM_M3U))
    regions, approvals = region_map(), load_approvals()
    candidates, approved, seen = [], [], set()
    for x in source:
        if not x["stream_url"] or is_excluded(x): continue
        cid = x["tvg_id"] or x["name"]
        if cid in seen: continue
        seen.add(cid)
        region = regions.get(x["name"].casefold(), "")
        a = approvals.get(x["tvg_id"])
        review = {"name": x["name"], "tvg_id": x["tvg_id"], "group": x["group"],
                  "lcn": x["lcn"], "region": region,
                  "stream_host": urlparse(x["stream_url"]).hostname or "",
                  "review_status": "da_verificare"}
        if a and a["stream_url"] == x["stream_url"]:
            review["review_status"] = "approvato"
            approved.append({**x, "region": region})
        else:
            if a: review["review_status"] = "URL upstream cambiato: nuova verifica richiesta"
            candidates.append(review)
    national = [x for x in approved if x["lcn"].isdigit()]
    lombardia = [x for x in approved if x["region"].casefold() == "lombardia"]
    milano = [x for x in lombardia if any(t in x["name"].casefold()
              for t in ("milano", "telelombardia", "telenova", "rete 55"))]
    for filename, rows in (("italia.m3u", approved), ("nazionali.m3u", national),
                            ("lombardia.m3u", lombardia), ("milano-lombardia.m3u", milano)):
        (OUT / filename).write_text(render(rows), encoding="utf-8")
    (OUT / "review-upstream.json").write_text(json.dumps({
        "source": UPSTREAM_M3U, "epg": EPG_URL,
        "note": "Candidati upstream: presenza e raggiungibilità non dimostrano autorizzazione.",
        "count": len(candidates), "channels": candidates
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Voci upstream: {len(source)}; candidate da verificare: {len(candidates)}; approvate: {len(approved)}")
    print(f"Playlist generate — Italia: {len(approved)}, nazionali: {len(national)}, Lombardia: {len(lombardia)}, Milano/Lombardia: {len(milano)}")

if __name__ == "__main__":
    main()
