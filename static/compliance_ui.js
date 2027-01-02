/* =====================================================================
   Celeronova v8.3 — Legal Compliance UI Components
   1. Reusable SourceAttributionBadge (source name, verified status, link, timestamp)
   2. One-time Terms / Liability Acknowledgment Gate (persisted in localStorage)
   3. ESCALATE_CERTIFIED_TECH safety warning banner helper
   ===================================================================== */
(function () {
  "use strict";

  const TERMS_KEY = "celeronova-terms-accepted-v1";

  const esc = (s) =>
    String(s ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");

  function safeUrl(u) {
    const raw = String(u || "").trim();
    if (/^https?:\/\//i.test(raw)) return raw;
    return "";
  }

  /**
   * Reusable SourceAttributionBadge component.
   * Accepts { source_name, source_url, license, verified, last_checked, attribution_required, safety_warnings }
   */
  function renderSourceAttributionBadge(meta) {
    if (!meta || typeof meta !== "object") return "";
    const name = meta.source_name || meta.sourceName || "Official OEM Support Portal";
    const url = safeUrl(meta.source_url || meta.sourceUrl);
    const verified = Boolean(meta.verified);
    const license = meta.license || "";
    const checkedRaw = meta.last_checked || meta.lastChecked || "";
    const checkedShort = checkedRaw ? String(checkedRaw).slice(0, 10) : "";
    const attr = meta.attribution_required || meta.attributionRequired || "";
    const statusCls = verified ? "is-verified" : "is-unverified";
    const statusLbl = verified ? "Verified Source" : "Unverified · OEM Lookup";

    const linkHtml = url
      ? `<a class="sab-link" href="${esc(url)}" target="_blank" rel="noopener noreferrer">${esc(name)} &#8599;</a>`
      : `<span class="sab-name">${esc(name)}</span>`;

    return `
      <div class="sab-badge ${statusCls}" role="note" aria-label="Source attribution">
        <span class="sab-pill">${statusLbl}</span>
        ${license ? `<span class="sab-lic">${esc(license)}</span>` : ""}
        ${linkHtml}
        ${checkedShort ? `<span class="sab-date">Checked ${esc(checkedShort)}</span>` : ""}
        ${attr ? `<span class="sab-attr">${esc(attr)}</span>` : ""}
      </div>`;
  }

  /**
   * Multi-source resolved device card: real thumbnail/overview/guides,
   * license-tagged attribution badges, and external iFixit / OEM manual buttons.
   */
  function sentenceTruncate(text, maxLen) {
    const s = String(text || "").replace(/\s+/g, " ").trim();
    if (s.length <= maxLen) return s;
    const head = s.slice(0, maxLen);
    const re = /[.!?](?=\s|$)/g;
    let m, lastEnd = -1;
    while ((m = re.exec(head)) !== null) lastEnd = m.index + 1;
    if (lastEnd >= 40) return head.slice(0, lastEnd).trim();
    const sp = head.lastIndexOf(" ");
    return (sp > 40 ? head.slice(0, sp).replace(/[,;:-]+$/, "") : head) + "…";
  }

  function renderDeviceIntelCard(intel, swIntelArg) {
    if (!intel || typeof intel !== "object") return "";
    const sw = (swIntelArg && typeof swIntelArg === "object")
      ? swIntelArg
      : (intel.software_intel && typeof intel.software_intel === "object" ? intel.software_intel : null);
    const thumb = safeUrl(intel.image_url || intel.imageUrl || intel.thumbnail_url);
    const title = intel.exact_model || intel.device_query || "Verified Device Lookup";
    const cat = intel.device_category && intel.device_category !== "device" ? String(intel.device_category).toUpperCase() : "";
    const appTag = !sw && intel.app_or_game ? String(intel.app_or_game) : "";
    const brandTag = [intel.brand, cat].filter(Boolean).join(" · ");
    const specs = intel.specs && typeof intel.specs === "object" ? intel.specs : {};
    const rawOs = String(specs.os || intel.os_or_platform || "").trim();
    const cleanOs = /^verify\s+os\b/i.test(rawOs) ? "" : rawOs;
    const isSwOrGame = Boolean(intel.is_pure_software || intel.is_software_symptom || sw);

    const specPills = [
      sw && sw.engine ? sw.engine : "",
      cleanOs,
      !sw ? specs.chipset : "",
      sw ? (sw.genre || (sw.release_date ? String(sw.release_date).slice(0, 4) : "")) : specs.release_year,
    ].filter(Boolean).map((v) => `<span class="intel-pill">${esc(v)}</span>`).join("");

    const hwFactsRaw = Array.isArray(intel.verified_facts) ? intel.verified_facts : [];
    const hwFacts = hwFactsRaw.length
      ? hwFactsRaw.map((f) => sentenceTruncate(f, 280)).filter(Boolean)
      : (intel.summary ? [sentenceTruncate(intel.summary, 280)] : []);
    const swFactsRaw = sw && Array.isArray(sw.verified_facts) ? sw.verified_facts : [];
    const swFacts = swFactsRaw.length
      ? swFactsRaw.map((f) => sentenceTruncate(f, 280)).filter(Boolean)
      : (sw && sw.summary ? [sentenceTruncate(sw.summary, 280)] : []);

    const guides = Array.isArray(intel.guides) ? intel.guides : [];
    const hwExtLinks = Array.isArray(intel.external_links || intel.externalLinks) ? (intel.external_links || intel.externalLinks) : [];
    const swExtLinks = sw && Array.isArray(sw.external_links) ? sw.external_links : [];
    const mergedLinks = [];
    const seenUrls = new Set();
    const pushLink = (lk) => {
      const u = safeUrl(lk && lk.url);
      if (!u || seenUrls.has(u)) return;
      if (isSwOrGame && /teardown|ifixit/i.test(String(lk.label || ""))) return;
      seenUrls.add(u);
      mergedLinks.push({ label: String(lk.label || "Open Link"), url: u });
    };
    hwExtLinks.forEach(pushLink);
    swExtLinks.forEach(pushLink);

    const hwSources = Array.isArray(intel.sources) ? intel.sources : [];
    const swSources = sw && Array.isArray(sw.sources) ? sw.sources : [];
    const allSources = sw ? [...swSources, ...hwSources.filter((s) => String(s.source_name || "").toLowerCase().includes("oem"))] : hwSources;

    const hasGuide = Boolean(intel.has_verified_internal_guide);
    const notice = isSwOrGame
      ? ""
      : (intel.internal_notice || (!hasGuide
          ? "No verified internal schematic on file — open the official OEM manual or external teardown search below."
          : ""));

    let swRowHtml = "";
    if (sw && sw.name) {
      const swName = String(sw.name);
      const swIcon = safeUrl(sw.icon_url);
      const swLetter = esc((swName.trim()[0] || "A").toUpperCase());
      const swSub = [sw.genre, sw.engine, sw.release_date].filter(Boolean).join(" · ");
      const iconHtml = swIcon
        ? `<img class="intel-sw-icon" src="${esc(swIcon)}" alt="${esc(swName)}" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display='none';if(this.nextElementSibling)this.nextElementSibling.style.display='flex';" /><span class="intel-sw-letter" style="display:none;" aria-hidden="true">${swLetter}</span>`
        : `<span class="intel-sw-letter" aria-hidden="true">${swLetter}</span>`;
      swRowHtml = `
        <div class="intel-sw-row">
          <div class="intel-sw-icon-wrap">${iconHtml}</div>
          <div class="intel-sw-meta">
            <div class="intel-sw-title">${esc(swName)}</div>
            ${swSub ? `<div class="intel-sw-sub">${esc(swSub)}</div>` : ""}
          </div>
          <span class="intel-cat-badge">APP / GAME</span>
        </div>`;
    }

    const factsHtml = swFacts.length
      ? `<div class="intel-facts intel-sw-facts"><div class="intel-facts-lbl">Verified Game / App Facts</div><ul>${swFacts.map((f) => `<li>${esc(f)}</li>`).join("")}</ul></div>`
      : (hwFacts.length
          ? `<div class="intel-facts"><div class="intel-facts-lbl">Verified Device Facts</div><ul>${hwFacts.map((f) => `<li>${esc(f)}</li>`).join("")}</ul></div>`
          : "");

    const guidesHtml = !isSwOrGame && guides.length
      ? `<ul class="intel-guides">${guides.map((g) =>
          `<li><a href="${esc(safeUrl(g.source_url))}" target="_blank" rel="noopener noreferrer">${esc(g.title)} &#8599;</a> <span class="sab-lic">${esc(g.source_name)}${g.license ? " · " + esc(g.license) : ""}</span></li>`
        ).join("")}</ul>`
      : "";

    const linksHtml = mergedLinks.length
      ? `<div class="intel-links">${mergedLinks.map((lk) =>
          `<a class="intel-btn" href="${esc(lk.url)}" target="_blank" rel="noopener noreferrer">${esc(lk.label)} &#8599;</a>`
        ).join("")}</div>`
      : "";

    const badgesHtml = allSources.map((s) => renderSourceAttributionBadge(s)).join("");

    if (!thumb && !swRowHtml && !factsHtml && !guidesHtml && !linksHtml && !notice) return "";
    return `
      <div class="intel-card${sw ? " intel-card-unified" : ""}">
        <div class="intel-head">
          ${thumb && !sw ? `<img class="intel-thumb" src="${esc(thumb)}" alt="${esc(title)}" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display='none';" />` : ""}
          <div class="intel-meta">
            <div class="intel-title-row">
              <div class="intel-title">${esc(title)}</div>
              ${brandTag ? `<span class="intel-cat-badge">${esc(brandTag)}</span>` : ""}
              ${appTag ? `<span class="intel-cat-badge">${esc(appTag)}</span>` : ""}
            </div>
            ${specPills ? `<div class="intel-pills">${specPills}</div>` : ""}
          </div>
        </div>
        ${swRowHtml}
        ${factsHtml}
        ${guidesHtml}
        ${notice ? `<div class="intel-notice">&#9432; ${esc(notice)}</div>` : ""}
        ${linksHtml}
        ${badgesHtml ? `<div class="intel-sources">${badgesHtml}</div>` : ""}
      </div>`;
  }

  /**
   * High-risk ESCALATE_CERTIFIED_TECH banner (external safe checks only).
   */
  function renderSafetyEscalationBanner(safety) {
    if (!safety || safety.severity !== "ESCALATE_CERTIFIED_TECH") return "";
    const cat = safety.hazard_category || "HIGH_RISK_HARDWARE";
    const msg = safety.warning_message || "High-risk hardware hazard detected. Stop and escalate to a certified technician.";
    const checks = Array.isArray(safety.external_safe_checks) ? safety.external_safe_checks : [];
    return `
      <div class="safety-escalate-banner" role="alert">
        <div class="safety-escalate-head">
          <span>&#9888; ESCALATE_CERTIFIED_TECH</span>
          <span class="safety-cat">${esc(cat)}</span>
        </div>
        <p class="safety-msg">${esc(msg)}</p>
        ${checks.length
          ? `<div class="safety-checks-lbl">External safe checks only:</div>
             <ul class="safety-checks-list">${checks.map((c) => `<li>${esc(c)}</li>`).join("")}</ul>`
          : ""
        }
      </div>`;
  }

  /**
   * One-time Terms / Liability acknowledgment gate modal.
   */
  function initTermsGate() {
    let accepted = false;
    try {
      accepted = localStorage.getItem(TERMS_KEY) === "accepted";
    } catch {
      accepted = false;
    }
    if (accepted) return;

    const mount = document.getElementById("terms-gate-root") || document.body;
    const backdrop = document.createElement("div");
    backdrop.id = "terms-gate-modal";
    backdrop.className = "terms-backdrop";
    backdrop.setAttribute("role", "dialog");
    backdrop.setAttribute("aria-modal", "true");
    backdrop.setAttribute("aria-labelledby", "terms-gate-title");
    backdrop.innerHTML = `
      <div class="terms-card">
        <div class="terms-head">
          <h2 id="terms-gate-title">&#9888; Safety &amp; Liability Notice</h2>
        </div>
        <div class="terms-body">
          <p><strong>Celeronova</strong> provides educational troubleshooting guidance and deep-links to official OEM and verified repair sources — <strong>not</strong> an official manufacturer service manual or CAD specification.</p>
          <ul>
            <li>Never attempt internal repairs on sealed refrigerant/AC systems, 110–240 V mains/inverter boards, microwave HV capacitors, or swollen/punctured lithium-ion batteries.</li>
            <li>Always verify exact model/SKU, regional voltage, and part codes on the device label or official OEM portal before ordering parts.</li>
            <li>Unverified specifications fail closed to an official OEM lookup link.</li>
          </ul>
          <label class="terms-check">
            <input type="checkbox" id="terms-agree-chk" />
            <span>I understand and accept these terms and will follow all safety warnings.</span>
          </label>
        </div>
        <div class="terms-actions">
          <button type="button" id="terms-accept-btn" class="btn-primary" disabled>Acknowledge &amp; Continue</button>
        </div>
      </div>`;

    mount.appendChild(backdrop);
    const chk = backdrop.querySelector("#terms-agree-chk");
    const btn = backdrop.querySelector("#terms-accept-btn");
    chk.addEventListener("change", () => {
      btn.disabled = !chk.checked;
    });
    btn.addEventListener("click", () => {
      try {
        localStorage.setItem(TERMS_KEY, "accepted");
      } catch {}
      backdrop.remove();
    });
  }

  function normalizeStepText(step) {
    if (step == null) return "";
    if (typeof step === "string") return step.trim();
    if (typeof step === "object") {
      const title = String(step.title || "").trim();
      const body = String(step.text || step.detail || step.description || step.instruction || "").trim();
      if (title && body) return `${title}: ${body}`;
      if (title) return title;
      if (body) return body;
      if (typeof step.step === "string") return step.step.trim();
      try {
        return JSON.stringify(step);
      } catch {
        return "";
      }
    }
    return String(step).trim();
  }

  window.CeleronovaCompliance = {
    normalizeStepText,
    renderSourceAttributionBadge,
    renderDeviceIntelCard,
    renderSafetyEscalationBanner,
    initTermsGate,
  };
})();
