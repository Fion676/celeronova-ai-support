---
trigger: model_decision
description: "Apply when building or modifying device specs, repair guides, external API adapters, citations, or AI support prompts."
---

# Verified Data & Legal Compliance Rules

1. **Mandatory Source Metadata:** Every device spec or repair step returned by backend services MUST include `{ source_name, source_url, license, verified, last_checked }`.
2. **Commercial-Safe $0 Stack Only:** Use `Repair.wiki` (`CC BY 3.0`), `Wikimedia` (Wikidata `CC0` + Wikipedia `CC BY-SA 4.0`, with reachable `User-Agent`), optional `EU EPREL` (`EPREL_API_KEY`, no EU endorsement), and official OEM deep-links (`OEMLinkRegistryAdapter`). Do NOT add paid or non-commercial API adapters.
3. **No Scraping or Reposting Manuals:** Never write scrapers for GSMArena, TechPowerUp, or OEM portals. For copyrighted manuals (Apple, ASUS, Lenovo, LG, Samsung), store metadata and deep-link to the official OEM URL only.
4. **Fail-Closed Fallback:** If no verified adapter returns data for a model or error code, return `verified: false` with a direct OEM portal lookup link. Never let the LLM invent electrical or hardware values.
