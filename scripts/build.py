#!/usr/bin/env python3
"""Validate the curated channel catalog and generate Kodi and official-access outputs."""
from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog" / "channels.json"
OUTPUT = ROOT / "output" / "italia.m3u"
ACCESS = ROOT / "output" / "accessi-ufficiali.json"


def main() -> None:
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("channels"), list):
        raise SystemExit("Catalog schema is invalid")

    seen_ids: set[str] = set()
    seen_urls: set[str] = set()
    playable: list[dict] = []
    external: list[dict] = []

    for channel in data["channels"]:
        channel_id = channel.get("id")
        if not channel_id or channel_id in seen_ids:
            raise SystemExit(f"Missing or duplicate channel id: {channel_id!r}")
        seen_ids.add(channel_id)

        status = channel.get("status")
        stream_url = channel.get("stream_url")
        if status == "A":
            if not stream_url:
                raise SystemExit(f"{channel_id}: A-grade channel has no stream_url")
            parsed = urlparse(stream_url)
            if parsed.scheme != "https" or not parsed.netloc:
                raise SystemExit(f"{channel_id}: stream_url must be a valid HTTPS URL")
            if stream_url in seen_urls:
                raise SystemExit(f"{channel_id}: duplicate stream URL")
            seen_urls.add(stream_url)
            playable.append(channel)
        elif status == "B":
            if stream_url:
                raise SystemExit(f"{channel_id}: B-grade entries cannot have stream_url")
            if not channel.get("official_urls") or not channel.get("proof_url"):
                raise SystemExit(f"{channel_id}: B-grade entry needs official and proof URLs")
            external.append(channel)
        elif status == "C":
            if stream_url:
                raise SystemExit(f"{channel_id}: C-grade entries cannot have stream_url")
        else:
            raise SystemExit(f"{channel_id}: unsupported status {status!r}")

    lines = ["#EXTM3U"]
    for channel in sorted(playable, key=lambda item: (item.get("lcn") is None, item.get("lcn") or 9999, item["name"])):
        attrs = [
            f'tvg-id="{channel.get("epg_id") or ""}"',
            f'tvg-name="{channel["name"]}"',
            f'group-title="{channel.get("group", "Italia")}"',
        ]
        if channel.get("lcn") is not None:
            attrs.append(f'tvg-chno="{channel["lcn"]}"')
        lines.append(f'#EXTINF:-1 {" ".join(attrs)},{channel["name"]}')
        lines.append(channel["stream_url"])

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    ACCESS.write_text(json.dumps({
        "schema_version": 1,
        "description": "Accessi a servizi ufficiali web/app. Non sono URL IPTV per PVR IPTV Simple Client.",
        "channels": sorted(external, key=lambda item: (item.get("region") or "", item.get("group") or "", item["name"]))
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Validated {len(data['channels'])} catalog entries; {len(playable)} M3U channels; {len(external)} official external access points.")


if __name__ == "__main__":
    main()
