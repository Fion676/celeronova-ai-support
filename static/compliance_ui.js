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
   * Accepts { source_name / sourceName, source_url / sourceUrl, verified, last_checked / lastChecked, attribution_required / attributionRequired, safety_warnings / safetyWarnings }
   */
  function renderSourceAttributionBadge(meta) {
    if (!meta || typeof meta !== "object") return "";
    const name = meta.source_name || meta.sourceName || "Official OEM Support Portal";
    const url = safeUrl(meta.source_url || meta.sourceUrl);
    const verified = Boolean(meta.verified);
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
        ${linkHtml}
        ${checkedShort ? `<span class="sab-date">Checked ${esc(checkedShort)}</span>` : ""}
        ${attr ? `<span class="sab-attr">${esc(attr)}</span>` : ""}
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

  window.CeleronovaCompliance = {
    renderSourceAttributionBadge,
    renderSafetyEscalationBanner,
    initTermsGate,
  };
})();
