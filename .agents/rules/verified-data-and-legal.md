---
trigger: model_decision
description: "Apply when building or modifying device specs, repair guides, external API adapters, citations, or AI support prompts."
---

# Verified Data & Legal Compliance Rules

1. **Mandatory Source Metadata:** Every device spec or repair step returned by backend services MUST include `{ source_name, source_url, verified, last_checked }`.
2. **No Scraping or Reposting Manuals:** Never write scrapers for GSMArena, TechPowerUp, or OEM portals. For copyrighted manuals (Apple, ASUS, Lenovo, LG, Samsung), store metadata and deep-link to the official OEM URL only.
3. **iFixit Attribution:** Any guide pulled from the iFixit API (`IFIXIT_API_KEY`) must preserve the original guide URL, author/iFixit attribution, and all original safety warnings.
4. **Fail-Closed Fallback:** If no verified adapter returns data for a model or error code, return `verified: false` with a direct OEM portal lookup link. Never let the LLM invent electrical or hardware values.
