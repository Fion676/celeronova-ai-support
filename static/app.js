(() => {
  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => Array.from(document.querySelectorAll(sel));

  const engineMeta = $("#engine-meta");
  const customDeviceInput = $("#custom-device");
  const chatCard = $(".chat-card");
  const chatFeed = $("#chat-feed");
  const chatForm = $("#chat-form");
  const chatInput = $("#chat-input");
  const btnSend = $("#btn-send");
  const btnClear = $("#btn-clear-chat");
  const imageInput = $("#image-input");
  const attachPreview = $("#attach-preview");
  const attachThumb = $("#attach-thumb");
  const attachName = $("#attach-name");
  const attachSize = $("#attach-size");
  const btnRemoveAttach = $("#btn-remove-attach");
  const traceContent = $("#trace-content");
  const traceLatency = $("#trace-latency");

  let sessionId = `web-${Math.random().toString(36).slice(2, 10)}`;
  let pendingFile = null;
  let pendingDataUrl = "";
  let chatMessages = [];

  // Dark / Light theme toggle (persisted in localStorage, defaults to system preference)
  const btnTheme = $("#btn-theme");
  const themeIcon = $("#theme-icon");
  const themeLabel = $("#theme-label");

  function applyTheme(theme) {
    const mode = theme === "dark" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", mode);
    if (themeIcon) themeIcon.innerHTML = mode === "dark" ? "&#9728;&#65039;" : "&#127769;";
    if (themeLabel) themeLabel.textContent = mode === "dark" ? "Light" : "Dark";
    if (btnTheme) {
      btnTheme.setAttribute("aria-pressed", String(mode === "dark"));
      btnTheme.title = mode === "dark" ? "Switch to light theme" : "Switch to dark theme";
    }
  }

  applyTheme(document.documentElement.getAttribute("data-theme") || "light");
  if (btnTheme) {
    btnTheme.addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      applyTheme(next);
      try {
        localStorage.setItem("celeronova-theme", next);
      } catch {}
    });
  }

  // Multi-language selector (persisted in localStorage)
  const langSelect = $("#lang-select");
  const LANG_PLACEHOLDERS = {
    hi: "अपनी समस्या हिन्दी में लिखें या एरर कोड डालें...",
    mwr: "आपरी समस्या मारवाड़ी में लिखो या एरर कोड डालो...",
    ta: "உங்கள் பிரச்சனையைத் தமிழில் எழுதுங்கள்...",
    te: "మీ సమస్యను తెలుగులో రాయండి...",
    gu: "તમારી સમસ્યા ગુજરાતીમાં લખો...",
    pa: "ਆਪਣੀ ਸਮੱਸਿਆ ਪੰਜਾਬੀ ਵਿੱਚ ਲਿਖੋ...",
    bn: "আপনার সমস্যা বাংলায় লিখুন...",
    mr: "तुमची समस्या मराठीत लिहा...",
    kn: "ನಿಮ್ಮ ಸಮಸ್ಯೆಯನ್ನು ಕನ್ನಡದಲ್ಲಿ ಬರೆಯಿರಿ...",
    ml: "നിങ്ങളുടെ പ്രശ്നം മലയാളത്തിൽ എഴുതുക...",
    ur: "اپنا مسئلہ اردو میں لکھیں...",
    ja: "不具合やエラーコードを日本語で入力してください...",
    "zh-CN": "请用中文描述设备问题或输入错误代码...",
    "zh-TW": "請用中文描述裝置問題或輸入錯誤代碼...",
    fr: "Décrivez le problème ou saisissez un code d'erreur...",
    de: "Beschreiben Sie das Problem oder den Fehlercode...",
    ru: "Опишите проблему или введите код ошибки...",
    es: "Describe el problema o escribe el código de error...",
    ko: "문제나 오류 코드를 한국어로 입력하세요...",
    ar: "اشرح المشكلة أو اكتب رمز الخطأ بالعربية...",
  };
  function updateLangPlaceholder() {
    if (!langSelect || !chatInput) return;
    chatInput.placeholder =
      LANG_PLACEHOLDERS[langSelect.value] ||
      "Describe the problem in any language, type an error code, or pick a photo...";
  }
  if (langSelect) {
    try {
      const savedLang = localStorage.getItem("celeronova-lang");
      if (savedLang && Array.from(langSelect.options).some((o) => o.value === savedLang)) {
        langSelect.value = savedLang;
      }
    } catch {}
    updateLangPlaceholder();
    langSelect.addEventListener("change", () => {
      try {
        localStorage.setItem("celeronova-lang", langSelect.value);
      } catch {}
      updateLangPlaceholder();
    });
  }
  function currentLanguage() {
    return langSelect ? langSelect.value || "auto" : "auto";
  }

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function stepToText(step) {
    if (window.CeleronovaCompliance && typeof window.CeleronovaCompliance.normalizeStepText === "function") {
      return window.CeleronovaCompliance.normalizeStepText(step);
    }
    if (step == null) return "";
    if (typeof step === "string") return step.trim();
    if (typeof step === "object") {
      const title = String(step.title || "").trim();
      const body = String(step.text || step.detail || step.description || step.instruction || "").trim();
      if (title && body) return `${title}: ${body}`;
      if (title) return title;
      if (body) return body;
      if (typeof step.step === "string") return step.step.trim();
      return "";
    }
    return String(step).trim();
  }

  function inlineMd(str) {
    return esc(stepToText(str))
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/\*(.+?)\*/g, "<em>$1</em>")
      .replace(/`([^`]+)`/g, '<code class="mono">$1</code>');
  }

  function fmtText(str) {
    return String(str ?? "")
      .split(/\n\n+/)
      .map((block) => {
        if (block.startsWith("> ")) {
          return `<blockquote class="msg-quote">${inlineMd(block.slice(2))}</blockquote>`;
        }
        return `<p class="msg-intro">${inlineMd(block).replace(/\n/g, "<br>")}</p>`;
      })
      .join("");
  }

  $$(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.dataset.tab;
      $$(".tab-btn").forEach((b) => {
        const active = b === btn;
        b.classList.toggle("active", active);
        b.setAttribute("aria-selected", String(active));
      });
      $$(".panel").forEach((p) => p.classList.toggle("active", p.id === `panel-${target}`));
      if (target === "kb") {
        loadBrands();
        loadTutorials();
      }
      if (target === "eval") {
        loadEval();
        loadFeedback();
      }
    });
  });

  async function loadHealth() {
    try {
      const res = await fetch("/api/health");
      const data = await res.json();
      const mode = data.live_llm_ready ? "Gemini 2.0 Vision + RAG" : (data.ocr_available ? "Offline RAG + Tesseract OCR" : "Offline Hybrid RAG");
      const langText = data.languages_count ? ` · ${data.languages_count} languages` : "";
      const ver = data.version ? `v${String(data.version).replace(/\.0$/, "")}` : "v7.6";
      engineMeta.textContent = `SIC 2.0-17 ${ver} · ${mode} · ${data.brands_count} profiles · ${data.tutorials_count} tutorials (${data.error_codes_count} codes)${langText}`;
    } catch {
      engineMeta.textContent = "SIC 2.0-17 v7.6 · Server offline";
    }
  }

  // Persisted Written / Visual / Both solution mode (applies across Chat & all 62 Tutorials)
  let solutionViewMode = "both";
  try {
    const savedMode = localStorage.getItem("celeronova-view-mode");
    if (savedMode === "both" || savedMode === "visual" || savedMode === "written") {
      solutionViewMode = savedMode;
    }
  } catch {}

  function setSolutionViewMode(mode) {
    if (mode !== "both" && mode !== "visual" && mode !== "written") return;
    solutionViewMode = mode;
    try {
      localStorage.setItem("celeronova-view-mode", mode);
    } catch {}
    $$(".sol-wrap").forEach((w) => w.setAttribute("data-mode", mode));
    $$(".view-mode-bar .vm-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.mode === mode);
    });
  }

  // Sync global Tutorials tab switch
  $$("#kb-mode-bar .vm-btn").forEach((b) => {
    b.classList.toggle("active", b.dataset.mode === solutionViewMode);
    b.addEventListener("click", () => setSolutionViewMode(b.dataset.mode));
  });

  // v8.0: Persisted Normal User (Layman) vs Technician (Full Rundown & Internal Teardown) mode
  let userAudience = "user";
  let gallerySelectedModel = "samsung_s24_ultra";
  let galleryViewMode = "both";
  try {
    const savedAud = localStorage.getItem("celeronova-audience");
    if (savedAud === "user" || savedAud === "technician") userAudience = savedAud;
  } catch {}

  function renderBlueprintGallery() {
    const root = $("#bp-gallery-root");
    if (!root || !window.CeleronovaBlueprints) return;
    root.innerHTML = window.CeleronovaBlueprints.renderGalleryHtml({
      audience: userAudience,
      view: galleryViewMode,
      selectedId: gallerySelectedModel,
    });
    root.querySelectorAll(".bp-lineup-item").forEach((btn) => {
      btn.addEventListener("click", () => {
        gallerySelectedModel = btn.dataset.modelId;
        renderBlueprintGallery();
      });
    });
    root.querySelectorAll("[data-gallery-view] .bp-vt").forEach((btn) => {
      btn.addEventListener("click", () => {
        galleryViewMode = btn.dataset.view;
        renderBlueprintGallery();
      });
    });
  }

  function setUserAudience(aud) {
    if (aud !== "user" && aud !== "technician") return;
    userAudience = aud;
    try {
      localStorage.setItem("celeronova-audience", aud);
    } catch {}
    $$("#audience-switch .aud-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.audience === aud);
    });
    renderBlueprintGallery();
    // Re-render any open model blueprint cards inside chat to flip labels immediately!
    if (window.CeleronovaBlueprints) {
      $$(".bp-model-card").forEach((card) => {
        const view = aud === "technician" ? "internal" : card.dataset.bpView || "both";
        card.dataset.bpView = view;
        card.querySelectorAll(".bp-vt").forEach((b) => b.classList.toggle("active", b.dataset.view === view));
        const canvas = card.querySelector(".bp-canvas");
        if (!canvas) return;
        if (card.dataset.bpKind === "phone") {
          const m = window.CeleronovaBlueprints.PHONE_MODELS.find((x) => x.id === card.dataset.modelId) || window.CeleronovaBlueprints.PHONE_MODELS[window.CeleronovaBlueprints.PHONE_MODELS.length - 1];
          canvas.innerHTML = window.CeleronovaBlueprints.renderPhoneBlueprintSvg(m, { view, audience: aud });
        } else if (card.dataset.bpKind === "tablet") {
          const d = window.CeleronovaBlueprints.DEVICE_MODELS.find((x) => x.id === card.dataset.modelId) || window.CeleronovaBlueprints.DEVICE_MODELS[0];
          canvas.innerHTML = window.CeleronovaBlueprints.renderTabletDualSvg(d, { view, audience: aud });
        } else {
          const d = window.CeleronovaBlueprints.DEVICE_MODELS.find((x) => x.id === card.dataset.modelId) || window.CeleronovaBlueprints.DEVICE_MODELS[0];
          canvas.innerHTML = window.CeleronovaBlueprints.renderLaptopDualSvg(d, { view, audience: aud });
        }
      });
    }
    if (typeof showAppToast === "function") {
      showAppToast(aud === "technician" ? "🔧 Technician Mode: full rundown & internal teardown labels" : "👤 Normal User Mode: simple layman explanations");
    }
  }

  $$("#audience-switch .aud-btn").forEach((b) => {
    b.classList.toggle("active", b.dataset.audience === userAudience);
    b.addEventListener("click", () => setUserAudience(b.dataset.audience));
  });
  renderBlueprintGallery();

  // Full-screen blueprint zoom lightbox
  const diagramModal = $("#diagram-modal");
  function openDiagramZoom(title, canvasHtml, legendHtml) {
    if (!diagramModal) return;
    const t = $("#diagram-modal-title");
    const c = $("#diagram-modal-canvas");
    const l = $("#diagram-modal-legend");
    if (t) t.textContent = title || "Technical Schematic";
    if (c) c.innerHTML = canvasHtml || "";
    if (l) l.innerHTML = legendHtml || "";
    diagramModal.classList.remove("hidden");
  }
  function closeDiagramZoom() {
    diagramModal?.classList.add("hidden");
  }
  $("#btn-diagram-close")?.addEventListener("click", closeDiagramZoom);
  diagramModal?.addEventListener("click", (e) => {
    if (e.target === diagramModal) closeDiagramZoom();
  });

  // Reusable toast notification (works across Light & Dark themes)
  let _appToastTimer = null;
  function showAppToast(message) {
    const el = $("#app-toast");
    if (!el) return;
    el.textContent = message;
    el.classList.remove("hidden");
    clearTimeout(_appToastTimer);
    _appToastTimer = setTimeout(() => el.classList.add("hidden"), 2800);
  }

  async function copyToClipboard(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(text);
      return;
    }
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    document.body.removeChild(ta);
  }

  async function shareText(title, text) {
    try {
      if (navigator.share) {
        await navigator.share({ title, text });
        return "shared";
      }
      await copyToClipboard(text);
      showAppToast("Copied! Paste it into WhatsApp, Email, or Notes.");
      return "copied";
    } catch (err) {
      if (err && err.name === "AbortError") return "cancelled";
      try {
        await copyToClipboard(text);
        showAppToast("Copied to clipboard!");
        return "copied";
      } catch {
        showAppToast("Could not share right now.");
        return "failed";
      }
    }
  }

  function stripMdForSpeech(str) {
    return String(stepToText(str) || "")
      .replace(/`([^`]+)`/g, "$1")
      .replace(/\*\*([^*]+)\*\*/g, "$1")
      .replace(/\*([^*]+)\*/g, "$1")
      .replace(/^>\s*/gm, "")
      .replace(/\s+/g, " ")
      .trim();
  }

  function formatPlainFix(data) {
    const lines = ["Celeronova Troubleshooting Fix"];
    if (data.device_name) lines.push(`Device: ${data.device_name}`);
    if (data.detected_error_code) lines.push(`Code: ${data.detected_error_code}`);
    lines.push("", stripMdForSpeech(data.answer_intro));
    if (data.steps && data.steps.length) {
      lines.push("", "Steps:");
      data.steps.forEach((s, i) => lines.push(`${i + 1}. ${stripMdForSpeech(s)}`));
    }
    if (data.tutorial && data.tutorial.verify_fix) {
      lines.push("", `Verify: ${stripMdForSpeech(data.tutorial.verify_fix)}`);
    }
    if (data.tutorial && data.tutorial.when_to_stop) {
      lines.push(`Stop if: ${stripMdForSpeech(data.tutorial.when_to_stop)}`);
    }
    lines.push("", "— Celeronova (https://celeronova-app.cloud.run)");
    return lines.join("\n");
  }

  const SPEECH_LOCALES = {
    auto: "en-IN",
    en: "en-IN",
    hi: "hi-IN",
    mwr: "hi-IN",
    ta: "ta-IN",
    te: "te-IN",
    gu: "gu-IN",
    pa: "pa-IN",
    bn: "bn-IN",
    mr: "mr-IN",
    kn: "kn-IN",
    ml: "ml-IN",
    or: "or-IN",
    ur: "ur-PK",
    as: "as-IN",
    ne: "ne-NP",
    bho: "hi-IN",
    mai: "hi-IN",
    ja: "ja-JP",
    "zh-CN": "zh-CN",
    "zh-TW": "zh-TW",
    fr: "fr-FR",
    de: "de-DE",
    ru: "ru-RU",
    es: "es-ES",
    ko: "ko-KR",
    ar: "ar-SA",
    pt: "pt-BR",
    it: "it-IT",
    tr: "tr-TR",
    vi: "vi-VN",
    id: "id-ID",
  };

  let _activeSpeakBtn = null;
  function stopSpeaking() {
    try {
      if (window.speechSynthesis) window.speechSynthesis.cancel();
    } catch {}
    if (_activeSpeakBtn) {
      _activeSpeakBtn.textContent = "🔊 Listen";
      _activeSpeakBtn.classList.remove("speaking");
      _activeSpeakBtn = null;
    }
  }

  function toggleSpeak(btn, text, langCode) {
    if (!("speechSynthesis" in window)) {
      showAppToast("Read-aloud isn't supported in this browser.");
      return;
    }
    if (_activeSpeakBtn === btn) {
      stopSpeaking();
      return;
    }
    stopSpeaking();
    const utter = new SpeechSynthesisUtterance(stripMdForSpeech(text));
    utter.lang = SPEECH_LOCALES[langCode] || "en-IN";
    utter.rate = 0.98;
    _activeSpeakBtn = btn;
    btn.textContent = "⏹ Stop";
    btn.classList.add("speaking");
    utter.onend = () => {
      if (_activeSpeakBtn === btn) stopSpeaking();
    };
    utter.onerror = () => {
      if (_activeSpeakBtn === btn) stopSpeaking();
    };
    window.speechSynthesis.speak(utter);
  }

  // Voice Input (Web Speech API — respects active language picker)
  const btnMic = $("#btn-mic");
  const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
  let _recognition = null;
  let _listening = false;

  if (btnMic) {
    if (!SpeechRec) {
      btnMic.addEventListener("click", () => {
        showAppToast("Voice input isn't supported here — try Chrome on Android or desktop.");
      });
    } else {
      btnMic.addEventListener("click", () => {
        if (_listening && _recognition) {
          _recognition.stop();
          return;
        }
        try {
          stopSpeaking();
          _recognition = new SpeechRec();
          _recognition.lang = SPEECH_LOCALES[currentLanguage()] || "en-IN";
          _recognition.interimResults = true;
          _recognition.maxAlternatives = 1;
          let finalTranscript = "";
          _recognition.onstart = () => {
            _listening = true;
            btnMic.classList.add("recording");
            btnMic.setAttribute("aria-pressed", "true");
            showAppToast("Listening… speak your issue now.");
          };
          _recognition.onresult = (ev) => {
            let interim = "";
            for (let i = ev.resultIndex; i < ev.results.length; i++) {
              const t = ev.results[i][0].transcript;
              if (ev.results[i].isFinal) finalTranscript += t + " ";
              else interim += t;
            }
            chatInput.value = (finalTranscript + interim).trim();
          };
          _recognition.onerror = (ev) => {
            if (ev.error === "not-allowed") {
              showAppToast("Microphone permission denied — allow mic access to use voice input.");
            } else if (ev.error !== "aborted") {
              showAppToast("Couldn't catch that — please try speaking again.");
            }
          };
          _recognition.onend = () => {
            _listening = false;
            btnMic.classList.remove("recording");
            btnMic.setAttribute("aria-pressed", "false");
            if (chatInput.value.trim()) chatInput.focus();
          };
          _recognition.start();
        } catch {
          _listening = false;
          btnMic.classList.remove("recording");
          showAppToast("Voice input could not start.");
        }
      });
    }
  }

  // One-tap quick demo preset chips (ideal for live judge presentation!)
  $$(".demo-preset").forEach((chip) => {
    chip.addEventListener("click", () => {
      const dev = chip.dataset.device || "";
      const q = chip.dataset.query || "";
      // Start a clean session so brands from a prior demo (e.g. LG Washer) never carry into the next demo
      sessionId = `web-${Math.random().toString(36).slice(2, 10)}`;
      chatMessages = [];
      if (dev) customDeviceInput.value = dev;
      if (q) askCeleronova(q, dev);
    });
  });

  // PWA Service Worker + Install button (Add to Home Screen on Samsung S25!)
  let _deferredInstallPrompt = null;
  const btnInstallPwa = $("#btn-install-pwa");
  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("/sw.js").catch(() => {});
  }
  window.addEventListener("beforeinstallprompt", (e) => {
    e.preventDefault();
    _deferredInstallPrompt = e;
    if (btnInstallPwa) btnInstallPwa.classList.remove("hidden");
  });
  if (btnInstallPwa) {
    btnInstallPwa.addEventListener("click", async () => {
      if (!_deferredInstallPrompt) return;
      _deferredInstallPrompt.prompt();
      try {
        const res = await _deferredInstallPrompt.userChoice;
        if (res && res.outcome === "accepted") showAppToast("Celeronova installed on your home screen!");
      } catch {}
      _deferredInstallPrompt = null;
      btnInstallPwa.classList.add("hidden");
    });
  }
  window.addEventListener("appinstalled", () => {
    if (btnInstallPwa) btnInstallPwa.classList.add("hidden");
  });

  function badgeText(data) {
    if (data.status === "escalate") return "Safety stop / escalate";
    if (data.status === "caution") return "Caution — external checks only";
    if (data.status === "clarify") return "Need more detail";
    if (data.status === "not_found") return "Out of scope / honest limit";
    if (data.mode === "live_gemini_vision_rag") return "Gemini Vision + RAG";
    if (data.engine_mode === "live_gemini_rag") return "Live Gemini + RAG";
    if (data.mode && data.mode.startsWith("followup_")) return "Follow-up reply";
    if (data.match_source === "plain_english_symptom" && data.detected_error_code) return `Plain-English → ${data.detected_error_code}`;
    if (data.detected_error_code) return `Fix tutorial · ${data.detected_error_code}`;
    if (data.match_source === "plain_english_guide") return "Plain-English tutorial";
    return "Universal grounded guide";
  }

  function scrollFeed() {
    chatFeed.scrollTop = chatFeed.scrollHeight;
  }

  function isProbablyImage(file) {
    if (!file) return false;
    if (file.type && file.type.startsWith("image/")) return true;
    return /\.(jpe?g|png|webp|gif|bmp|heic|heif|avif)$/i.test(file.name || "");
  }

  function setAttachment(file) {
    if (!isProbablyImage(file)) return;
    pendingFile = file;
    const reader = new FileReader();
    reader.onload = () => {
      const dataUrl = String(reader.result || "");
      pendingDataUrl = dataUrl;
      attachThumb.src = dataUrl;
      attachName.textContent = file.name || "error_photo.jpg";
      attachSize.textContent = `${Math.max(1, Math.round(file.size / 1024))} KB · Ready to read error`;
      attachPreview.classList.remove("hidden");

      // Optimize huge phone camera photos (>1.8MB or >1600px) so live OCR/Vision uploads are instant!
      if (file.size > 1.8 * 1024 * 1024 || /heic|heif|avif/i.test(file.type || file.name || "")) {
        const img = new Image();
        img.onload = () => {
          const maxDim = 1600;
          let { width, height } = img;
          if (width > maxDim || height > maxDim) {
            const s = maxDim / Math.max(width, height);
            width = Math.round(width * s);
            height = Math.round(height * s);
          }
          const c = document.createElement("canvas");
          c.width = width;
          c.height = height;
          c.getContext("2d").drawImage(img, 0, 0, width, height);
          c.toBlob((blob) => {
            if (!blob) return;
            const cleanName = (file.name || "error_photo").replace(/\.[^.]+$/, "") + ".jpg";
            pendingFile = new File([blob], cleanName, { type: "image/jpeg" });
            pendingDataUrl = c.toDataURL("image/jpeg", 0.88);
            attachThumb.src = pendingDataUrl;
            attachSize.textContent = `${Math.max(1, Math.round(blob.size / 1024))} KB (optimized) · Ready to read error`;
          }, "image/jpeg", 0.88);
        };
        img.src = dataUrl;
      }
    };
    reader.readAsDataURL(file);
  }

  function clearAttachment() {
    pendingFile = null;
    pendingDataUrl = "";
    if (imageInput) imageInput.value = "";
    if (cameraInput) cameraInput.value = "";
    if (modalGalleryInput) modalGalleryInput.value = "";
    attachPreview.classList.add("hidden");
  }

  // Direct native overlaid file inputs — NO programmatic .click(), so physical phone gallery/camera ALWAYS opens!
  const cameraInput = $("#camera-input");
  const modalGalleryInput = $("#modal-gallery-input");
  const cameraModal = $("#camera-modal");
  const btnCameraClose = $("#btn-camera-close");
  const cameraVideo = $("#camera-video");
  const cameraSnapshot = $("#camera-snapshot");
  const cameraCanvas = $("#camera-canvas");
  const cameraFallback = $("#camera-fallback");
  const cameraErrorMsg = $("#camera-error-msg");
  const btnCameraSwitch = $("#btn-camera-switch");
  const btnCameraSnap = $("#btn-camera-snap");
  const btnCameraRetake = $("#btn-camera-retake");
  const btnCameraUse = $("#btn-camera-use");

  let cameraStream = null;
  let facingMode = "environment";
  let snappedBlob = null;

  imageInput.addEventListener("change", (e) => {
    const f = e.target.files && e.target.files[0];
    if (f) setAttachment(f);
    e.target.value = "";
  });
  cameraInput.addEventListener("change", (e) => {
    const f = e.target.files && e.target.files[0];
    if (f) setAttachment(f);
    e.target.value = "";
  });
  if (modalGalleryInput) {
    modalGalleryInput.addEventListener("change", (e) => {
      const f = e.target.files && e.target.files[0];
      if (f) {
        setAttachment(f);
        closeCameraModal();
      }
      e.target.value = "";
    });
  }
  btnRemoveAttach.addEventListener("click", clearAttachment);

  function stopCameraStream() {
    if (cameraStream) {
      cameraStream.getTracks().forEach((t) => t.stop());
      cameraStream = null;
    }
    cameraVideo.srcObject = null;
  }

  function showCameraLiveUI() {
    cameraVideo.classList.remove("hidden");
    cameraSnapshot.classList.add("hidden");
    cameraFallback.classList.add("hidden");
    btnCameraSnap.classList.remove("hidden");
    btnCameraSwitch.classList.remove("hidden");
    btnCameraRetake.classList.add("hidden");
    btnCameraUse.classList.add("hidden");
  }

  async function startCamera() {
    stopCameraStream();
    snappedBlob = null;
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      cameraVideo.classList.add("hidden");
      cameraSnapshot.classList.add("hidden");
      cameraFallback.classList.remove("hidden");
      cameraErrorMsg.textContent = "Live webcam preview isn't supported here — tap below to open your phone camera or gallery.";
      btnCameraSnap.classList.add("hidden");
      btnCameraSwitch.classList.add("hidden");
      btnCameraRetake.classList.add("hidden");
      btnCameraUse.classList.add("hidden");
      return;
    }
    try {
      cameraStream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: { ideal: facingMode } },
        audio: false,
      });
      cameraVideo.srcObject = cameraStream;
      showCameraLiveUI();
    } catch {
      cameraVideo.classList.add("hidden");
      cameraSnapshot.classList.add("hidden");
      cameraFallback.classList.remove("hidden");
      cameraErrorMsg.textContent = "Camera access was denied or no webcam was found. Tap below to pick a photo from your gallery.";
      btnCameraSnap.classList.add("hidden");
      btnCameraSwitch.classList.add("hidden");
      btnCameraRetake.classList.add("hidden");
      btnCameraUse.classList.add("hidden");
    }
  }

  function closeCameraModal() {
    stopCameraStream();
    cameraModal.classList.add("hidden");
    snappedBlob = null;
  }

  // On mobile/touch devices, let the native overlaid <input capture="environment"> open the real physical camera directly!
  // On desktop mouse devices, open our live webcam capture modal (with direct file-picker fallback).
  const isTouchPhone = window.matchMedia && window.matchMedia("(pointer: coarse)").matches;
  if (!isTouchPhone) {
    cameraInput.addEventListener("click", (e) => {
      e.preventDefault();
      cameraModal.classList.remove("hidden");
      startCamera();
    });
  }
  btnCameraClose.addEventListener("click", closeCameraModal);
  cameraModal.addEventListener("click", (e) => {
    if (e.target === cameraModal) closeCameraModal();
  });
  btnCameraSwitch.addEventListener("click", () => {
    facingMode = facingMode === "environment" ? "user" : "environment";
    startCamera();
  });
  btnCameraSnap.addEventListener("click", () => {
    const w = cameraVideo.videoWidth || 640;
    const h = cameraVideo.videoHeight || 480;
    cameraCanvas.width = w;
    cameraCanvas.height = h;
    const ctx = cameraCanvas.getContext("2d");
    ctx.drawImage(cameraVideo, 0, 0, w, h);
    cameraCanvas.toBlob((blob) => {
      if (!blob) return;
      snappedBlob = blob;
      cameraSnapshot.src = cameraCanvas.toDataURL("image/jpeg", 0.9);
      cameraVideo.classList.add("hidden");
      cameraSnapshot.classList.remove("hidden");
      btnCameraSnap.classList.add("hidden");
      btnCameraSwitch.classList.add("hidden");
      btnCameraRetake.classList.remove("hidden");
      btnCameraUse.classList.remove("hidden");
    }, "image/jpeg", 0.9);
  });
  btnCameraRetake.addEventListener("click", () => {
    snappedBlob = null;
    showCameraLiveUI();
  });
  btnCameraUse.addEventListener("click", () => {
    if (!snappedBlob) return;
    const file = new File([snappedBlob], "camera_error.jpg", { type: "image/jpeg" });
    setAttachment(file);
    closeCameraModal();
  });

  // Drag & drop image onto chat card
  ["dragenter", "dragover"].forEach((ev) => {
    chatCard.addEventListener(ev, (e) => {
      e.preventDefault();
      chatCard.classList.add("drag-over");
    });
  });
  ["dragleave", "drop"].forEach((ev) => {
    chatCard.addEventListener(ev, (e) => {
      e.preventDefault();
      chatCard.classList.remove("drag-over");
    });
  });
  chatCard.addEventListener("drop", (e) => {
    const f = e.dataTransfer?.files?.[0];
    if (f && f.type.startsWith("image/")) setAttachment(f);
  });

  // Paste screenshot straight into composer (Ctrl+V)
  chatInput.addEventListener("paste", (e) => {
    const items = e.clipboardData?.items || [];
    for (const it of items) {
      if (it.type.startsWith("image/")) {
        const f = it.getAsFile();
        if (f) setAttachment(f);
        break;
      }
    }
  });

  function appendUserMsg(text, deviceTag, imgDataUrl) {
    const el = document.createElement("div");
    el.className = "msg msg-user";
    const meta = deviceTag ? ` <span style="opacity:.82;font-size:12px;">(${esc(deviceTag)})</span>` : "";
    const imgHtml = imgDataUrl ? `<img class="msg-img-thumb" src="${imgDataUrl}" alt="Uploaded error image" />` : "";
    const captionHtml = text ? `${esc(text)}${meta}` : `<span style="opacity:.9;">[Attached error image]${meta}</span>`;
    el.innerHTML = `<div class="msg-avatar">U</div><div class="msg-body">${imgHtml}${captionHtml}</div>`;
    chatFeed.appendChild(el);
    scrollFeed();
  }

  function appendAssistantMsg(data, originalQuery) {
    const el = document.createElement("div");
    el.className = "msg msg-assistant";

    const tut = data.tutorial;
    const tMeta = data.tutorial_meta || tut;
    const tutMetaHtml = tMeta && (tMeta.tools_needed || tMeta.estimated_time || tMeta.data_risk)
      ? `<div class="tut-meta-grid tut-meta-below">
          <div class="tut-meta-item"><span>Tools needed</span>${esc(tMeta.tools_needed || "None")}</div>
          <div class="tut-meta-item"><span>Estimated time</span>${esc(tMeta.estimated_time || "5–15 minutes")}</div>
          <div class="tut-meta-item"><span>Data risk</span>${esc(tMeta.data_risk || "None (non-destructive)")}</div>
        </div>`
      : "";

    const msgId = String(
      data.message_id || `msg-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`
    ).replace(/[^a-zA-Z0-9_-]/g, "");
    const stepsList = (data.steps && data.steps.length ? data.steps : []).map((s) => stepToText(s)).filter(Boolean);
    const stepsHtml = stepsList.length >= 2
      ? `<div class="step-checklist-wrap" data-msg-id="${esc(msgId)}">
          <div class="step-progress-head">
            <span class="step-progress-text">0/${stepsList.length} steps done</span>
            <button type="button" class="btn-skip-tech" title="Still not working? Skip ahead">Didn't fix it?</button>
          </div>
          <div class="step-progress-bar"><div class="step-progress-fill"></div></div>
          <ul class="step-checklist">
            ${stepsList.map((s, idx) => {
              const stepKey = `${msgId}:${idx}`;
              const cbId = `step-cb-${msgId}-${idx}`;
              return `
              <li class="step-check-item">
                <label for="${esc(cbId)}">
                  <input type="checkbox" id="${esc(cbId)}" class="step-cb" autocomplete="off" data-msg-id="${esc(msgId)}" data-step-key="${esc(stepKey)}" />
                  <span class="step-check-num">${idx + 1}.</span>
                  <span class="step-check-text">${inlineMd(s)}</span>
                </label>
              </li>`;
            }).join("")}
          </ul>
        </div>`
      : (stepsList.length
          ? `<ol class="msg-steps">${stepsList.map((s) => `<li>${inlineMd(s)}</li>`).join("")}</ol>`
          : "");

    const verifyHtml = tut && tut.verify_fix
      ? `<div class="tut-verify"><strong>How to verify it's fixed:</strong> ${inlineMd(tut.verify_fix)}</div>`
      : (data.tip ? `<p class="msg-tip"><strong>Note:</strong> ${inlineMd(data.tip)}</p>` : "");

    const stopHtml = tut && tut.when_to_stop
      ? `<div class="tut-stop"><strong>When to stop &amp; call support:</strong> ${inlineMd(tut.when_to_stop)}</div>`
      : (data.escalation_note ? `<div class="tut-stop"><strong>Next step:</strong> ${inlineMd(data.escalation_note)}</div>` : "");

    const ho = data.technician_handoff;
    const hoCls = ho && ho.urgency === "high" ? "handoff-high" : (ho && ho.urgency === "soft" ? "handoff-soft" : "handoff-normal");
    const hoBadge = ho && ho.badge_label
      ? ho.badge_label
      : (ho && ho.urgency === "high" ? "Technician Recommended" : (ho && ho.urgency === "soft" ? "Software / Support Options" : "Escalation Guide"));
    const hoMeta = ho && ho.steps_tried
      ? (ho.urgency === "soft" ? `${esc(ho.steps_tried)} check(s) tried` : `${esc(ho.steps_tried)} failed/tried step(s)`)
      : (ho && ho.urgency === "soft" ? "Software troubleshooting options" : "Immediate hardware/safety check");
    const handoffHtml = ho && ho.recommended
      ? `<div class="handoff-card ${hoCls}">
          <div class="handoff-head">
            <span class="handoff-badge">${esc(hoBadge)}</span>
            <span class="handoff-meta">${hoMeta}</span>
          </div>
          <div class="handoff-title">${esc(ho.title || (ho.urgency === "soft" ? "Still lagging? Advanced software / support options" : "Take This Device to a Technician"))}</div>
          <p class="handoff-reason">${inlineMd(ho.reason || "")}</p>
          <pre class="handoff-summary">${esc(ho.copy_summary || "")}</pre>
          <div class="handoff-actions">
            <span>${esc(ho.what_to_tell_tech || "Share this summary with an authorized service center.")}</span>
            <div class="handoff-btn-row">
              <button type="button" class="btn-copy-summary" data-summary="${esc(ho.copy_summary || "")}">Copy Summary</button>
              <button type="button" class="btn-copy-summary btn-share-summary" data-summary="${esc(ho.copy_summary || "")}">Share</button>
            </div>
          </div>
        </div>`
      : "";

    const followupsHtml = data.suggested_followups && data.suggested_followups.length
      ? `<div class="followup-wrap">
          <div class="followup-label">Suggested counter-questions:</div>
          <div class="followup-chips">${data.suggested_followups.map((f) =>
            `<button type="button" class="followup-chip" data-fu="${esc(f)}">${esc(f)}</button>`
          ).join("")}</div>
        </div>`
      : "";

    const citesHtml = data.citations && data.citations.length
      ? `<div class="citations">${data.citations.map((c) => `
          <div class="cite-box">
            <div class="cite-head">
              <span>${esc(c.doc_id)} &middot; ${esc(c.section)} (p.${esc(c.page)})</span>
              <span>${Math.round(c.score * 100)}% match</span>
            </div>
            <p class="cite-excerpt">&ldquo;${esc(c.excerpt)}&rdquo;</p>
          </div>
        `).join("")}</div>`
      : "";

    const topDoc = data.detected_error_code || (data.citations && data.citations[0] ? data.citations[0].doc_id : "");
    const dirAttr = data.rtl ? ' dir="rtl"' : "";
    const langBadge =
      data.response_language && data.response_language !== "en"
        ? `<span class="lang-tag" title="Reply language: ${esc(data.response_language_label || data.response_language)}">${esc(data.response_language_name || data.response_language)}</span>`
        : "";
    const langWarn = data.translation_warning
      ? `<div class="lang-warn">${esc(data.translation_warning)}</div>`
      : "";

    const isSafetyEscalation =
      data.safety_severity === "ESCALATE_CERTIFIED_TECH" ||
      data.mode === "safety_guardrail" ||
      (data.safety_check && data.safety_check.severity === "ESCALATE_CERTIFIED_TECH");
    const isFollowupOrSw = Boolean(data.is_followup || data.is_software_symptom);
    const hasDiagram = Boolean(!isSafetyEscalation && !isFollowupOrSw && window.CeleronovaDiagrams && (stepsList.length || data.tutorial || data.detected_error_code));
    const diagramHtml = hasDiagram
      ? window.CeleronovaDiagrams.renderDiagramHtml(data, { compact: false })
      : "";
    const devHint = (data.display_device_name || data.device_name || data.model || (customDeviceInput && customDeviceInput.value) || data.user_query || (data.tutorial && data.tutorial.brands) || "");
    const modelBpHtml = !isSafetyEscalation && !isFollowupOrSw && window.CeleronovaBlueprints
      ? window.CeleronovaBlueprints.renderModelBlueprintCard(devHint, { audience: data.audience || userAudience })
      : "";
    const tn = data.technician_notes;
    const cp = tn && tn.compatible_parts ? tn.compatible_parts : null;
    const hasCompat = cp && ((cp.batteries && cp.batteries.length) || (cp.sockets_boards && cp.sockets_boards.length) || (cp.upgrades_alts && cp.upgrades_alts.length) || cp.fault_cause_chain);
    const compatHtml = hasCompat
      ? `<div class="tech-parts-box">
          <div class="tech-parts-lbl">&#128268; Compatible / Alternative Parts, Sockets &amp; Cause Chain</div>
          ${cp.fault_cause_chain ? `<div class="tech-chain"><strong>Cause Chain:</strong> ${esc(cp.fault_cause_chain)}</div>` : ""}
          ${cp.batteries && cp.batteries.length ? `<div class="tech-row"><span class="tech-k">Batteries / Alts</span><ul class="tech-list">${cp.batteries.map((b) => `<li>${esc(b)}</li>`).join("")}</ul></div>` : ""}
          ${cp.sockets_boards && cp.sockets_boards.length ? `<div class="tech-row"><span class="tech-k">Sockets / Boards</span><ul class="tech-list">${cp.sockets_boards.map((s) => `<li>${esc(s)}</li>`).join("")}</ul></div>` : ""}
          ${cp.upgrades_alts && cp.upgrades_alts.length ? `<div class="tech-row"><span class="tech-k">Upgrades / Notes</span><ul class="tech-list">${cp.upgrades_alts.map((u) => `<li>${esc(u)}</li>`).join("")}</ul></div>` : ""}
        </div>`
      : "";
    const techCardHtml = tn
      ? `<div class="tech-rundown-card">
          <div class="tech-rundown-head">
            <span>&#128295; TECHNICIAN ENGINEERING RUNDOWN</span>
            <span>${esc(tn.code || "")}</span>
          </div>
          <div class="tech-rundown-body">
            ${tn.model_info ? `<div class="tech-model-box"><strong>${esc(tn.model_info.model_label)}</strong> &middot; ${esc(tn.model_info.dimensions)}<br/><strong>Key Parts:</strong> ${esc(tn.model_info.key_parts)}${tn.model_info.bench_tip ? `<br/><strong>Bench Tip:</strong> ${esc(tn.model_info.bench_tip)}` : ""}</div>` : ""}
            <div class="tech-row"><span class="tech-k">Subsystem</span><span>${esc(tn.subsystem || "")}</span></div>
            ${tn.probable_faults && tn.probable_faults.length ? `<div class="tech-row"><span class="tech-k">Probable Faults</span><ul class="tech-list">${tn.probable_faults.map((f) => `<li>${inlineMd(f)}</li>`).join("")}</ul></div>` : ""}
            ${tn.measurements && tn.measurements.length ? `<div class="tech-row"><span class="tech-k">Test Points / Rails</span><ul class="tech-list">${tn.measurements.map((m) => `<li>${inlineMd(m)}</li>`).join("")}</ul></div>` : ""}
            ${compatHtml}
            ${tn.cli_tools && tn.cli_tools.length ? `<div class="tech-row"><span class="tech-k">Diagnostics / CLI</span><pre class="tech-cli">${esc(tn.cli_tools.join("\n"))}</pre></div>` : ""}
            ${tn.bench_tip && !tn.model_info ? `<div class="tech-row"><span class="tech-k">Bench Tip</span><span>${inlineMd(tn.bench_tip)}</span></div>` : ""}
            ${tn.esd_warning ? `<div class="tech-esd">&#9888;&#65039; <strong>ESD / Safety:</strong> ${esc(tn.esd_warning)}</div>` : ""}
            ${tn.accuracy_disclaimer ? `<div class="tech-disclaimer">&#9432; ${esc(tn.accuracy_disclaimer)}</div>` : ""}
          </div>
        </div>`
      : "";
    const viewModeBarHtml = hasDiagram && stepsList.length
      ? `<div class="view-mode-bar" role="group" aria-label="Solution display mode">
          <button type="button" class="vm-btn${solutionViewMode === "both" ? " active" : ""}" data-mode="both">Both</button>
          <button type="button" class="vm-btn${solutionViewMode === "visual" ? " active" : ""}" data-mode="visual">Visual</button>
          <button type="button" class="vm-btn${solutionViewMode === "written" ? " active" : ""}" data-mode="written">Written</button>
        </div>`
      : "";

    const safetyBannerHtml = window.CeleronovaCompliance
      ? window.CeleronovaCompliance.renderSafetyEscalationBanner(data.safety_check)
      : "";
    const deviceIntelHtml = window.CeleronovaCompliance && data.device_intel
      ? window.CeleronovaCompliance.renderDeviceIntelCard(data.device_intel, data.software_intel)
      : "";
    const sourceBadgeHtml = !deviceIntelHtml && window.CeleronovaCompliance
      ? window.CeleronovaCompliance.renderSourceAttributionBadge(data.source_metadata || (tn && tn.source_metadata))
      : "";

    el.innerHTML = `
      <div class="msg-avatar">C</div>
      <div class="msg-body status-${esc(data.status)}"${dirAttr}>
        <span class="status-tag tag-${esc(data.status)}">${esc(badgeText(data))}</span>${langBadge}
        ${langWarn}
        ${safetyBannerHtml}
        <div class="msg-prose">${fmtText(data.answer_intro)}</div>
        ${deviceIntelHtml}
        ${sourceBadgeHtml}
        ${techCardHtml}
        ${viewModeBarHtml}
        <div class="sol-wrap" data-mode="${esc(solutionViewMode)}">
          ${modelBpHtml}
          ${diagramHtml}
          ${stepsHtml}
        </div>
        ${tutMetaHtml}
        ${verifyHtml}
        ${stopHtml}
        ${handoffHtml}
        ${citesHtml}
        ${followupsHtml}
        <div class="feedback-row">
          <div class="fb-group">
            <span>Helpful?</span>
            <button type="button" class="fb-btn" data-rating="helpful">Yes</button>
            <button type="button" class="fb-btn" data-rating="unhelpful">No</button>
            <span class="fb-status"></span>
          </div>
          <div class="msg-actions-group">
            <button type="button" class="act-btn btn-listen" title="Read instructions aloud">&#128266; Listen</button>
            <button type="button" class="act-btn btn-copy-fix" title="Copy formatted fix">Copy fix</button>
            <button type="button" class="act-btn btn-share-fix" title="Share via WhatsApp, Email, or Notes">&#128228; Share</button>
          </div>
        </div>
      </div>
    `;

    // Wire Both / Visual / Written switch & interactive CAD schematic pins
    el.querySelectorAll(".view-mode-bar .vm-btn").forEach((b) => {
      b.addEventListener("click", () => setSolutionViewMode(b.dataset.mode));
    });
    if (window.CeleronovaDiagrams) {
      window.CeleronovaDiagrams.wireDiagramInteractions(el, openDiagramZoom);
    }
    if (window.CeleronovaBlueprints) {
      window.CeleronovaBlueprints.wireModelCardTabs(el, () => userAudience);
    }

    // Wire interactive step checklist progress bar (scoped by unique message_id, always starts unchecked)
    const cbs = Array.from(el.querySelectorAll(".step-cb"));
    if (cbs.length) {
      const progText = el.querySelector(".step-progress-text");
      const progFill = el.querySelector(".step-progress-fill");
      const updateProgress = () => {
        const done = cbs.filter((cb) => cb.checked).length;
        const pct = Math.round((done / cbs.length) * 100);
        if (progFill) {
          progFill.style.width = `${pct}%`;
          progFill.classList.toggle("all-done", done === cbs.length);
        }
        if (progText) {
          progText.textContent =
            done === cbs.length
              ? `All ${cbs.length} steps checked!`
              : `${done}/${cbs.length} steps done`;
        }
      };
      cbs.forEach((cb) => {
        cb.checked = false;
        cb.closest(".step-check-item")?.classList.remove("done");
        cb.addEventListener("change", () => {
          cb.closest(".step-check-item")?.classList.toggle("done", cb.checked);
          updateProgress();
        });
      });
      updateProgress();
      el.querySelector(".btn-skip-tech")?.addEventListener("click", () => {
        askCeleronova("Didn't work — next step", "");
      });
    }

    // Wire Listen (TTS), Copy fix, and Share buttons
    const plainFix = formatPlainFix(data);
    el.querySelector(".btn-listen")?.addEventListener("click", (e) => {
      const speechText = [data.answer_intro || "", ...stepsList.map((s, i) => `Step ${i + 1}: ${s}`)].join(". ");
      toggleSpeak(e.currentTarget, speechText, data.response_language || currentLanguage());
    });
    el.querySelector(".btn-copy-fix")?.addEventListener("click", async (e) => {
      const btn = e.currentTarget;
      try {
        await copyToClipboard(plainFix);
        const orig = btn.textContent;
        btn.textContent = "Copied!";
        showAppToast("Troubleshooting fix copied!");
        setTimeout(() => { btn.textContent = orig; }, 1600);
      } catch {
        showAppToast("Could not copy text.");
      }
    });
    el.querySelector(".btn-share-fix")?.addEventListener("click", () => {
      shareText(`Celeronova Fix — ${data.device_name || "Device Support"}`, plainFix);
    });

    el.querySelectorAll(".btn-copy-summary").forEach((btn) => {
      if (btn.classList.contains("btn-share-summary")) {
        btn.addEventListener("click", () => {
          shareText("Celeronova Repair Summary", btn.dataset.summary || "");
        });
        return;
      }
      btn.addEventListener("click", async () => {
        const text = btn.dataset.summary || "";
        try {
          await copyToClipboard(text);
          const orig = btn.textContent;
          btn.textContent = "Copied!";
          showAppToast("Technician summary copied!");
          setTimeout(() => { btn.textContent = orig; }, 1600);
        } catch {
          btn.textContent = "Select & copy above";
        }
      });
    });

    el.querySelectorAll(".followup-chip").forEach((chip) => {
      chip.addEventListener("click", () => askCeleronova(chip.dataset.fu, ""));
    });

    el.querySelectorAll(".fb-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const rating = btn.dataset.rating;
        el.querySelectorAll(".fb-btn").forEach((b) => b.classList.remove("selected"));
        btn.classList.add("selected");
        const statusSpan = el.querySelector(".fb-status");
        try {
          await fetch("/api/feedback", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ query: originalQuery || "[image upload]", model_id: data.model_id, doc_id: topDoc || null, status: data.status, rating }),
          });
          statusSpan.textContent = "Saved";
        } catch {
          statusSpan.textContent = "Could not save";
        }
      });
    });

    chatFeed.appendChild(el);
    scrollFeed();
  }

  function renderTrace(trace) {
    traceContent.className = "trace-steps";
    traceLatency.textContent = `${trace.latency_ms} ms`;

    const ocrBlock = trace.ocr_info
      ? `<div class="t-step">
          <div class="t-step-title">Image OCR (${esc(trace.ocr_info.format)} ${esc(trace.ocr_info.width)}×${esc(trace.ocr_info.height)})</div>
          <div class="t-step-val">${esc(trace.ocr_info.status === "ok" ? "Text extracted from image" : "No clear text found")}</div>
          ${trace.ocr_info.text ? `<div class="ocr-box">${esc(trace.ocr_info.text)}</div>` : ""}
        </div>`
      : "";

    const brandPills = (trace.detected_brands || []).length
      ? trace.detected_brands.map((b) => `<span class="tok">${esc(b)}</span>`).join("")
      : `<span class="cand-breakdown">none matched</span>`;
    const errPill = trace.detected_error_code ? `<span class="tok tok-syn">ERR: ${esc(trace.detected_error_code)}</span>` : "";

    const mem = trace.session || {};
    const retrievedHtml = (trace.retrieved || []).length
      ? trace.retrieved.map((r) => {
          const pct = Math.round(r.score * 100);
          const below = r.score < trace.threshold;
          return `
            <div class="cand">
              <div class="cand-top"><span>${esc(r.doc_id)} &middot; p.${esc(r.page)}</span><span>${pct}%</span></div>
              <div class="score-bar"><div class="score-fill ${below ? "low" : ""}" style="width:${Math.max(pct, 3)}%"></div></div>
              <div class="cand-breakdown">BM25 ${r.bm25.toFixed(2)} &middot; TF-IDF ${r.cosine.toFixed(2)} &middot; boost +${r.boost.toFixed(2)}</div>
            </div>`;
        }).join("")
      : `<div class="cand-breakdown">Matched via error tutorial / plain-English rule.</div>`;

    const langInfo = trace.language || null;
    const langBlock = langInfo && (langInfo.detected_language !== "en" || langInfo.response_language !== "en")
      ? `<div class="t-step">
          <div class="t-step-title">Language Pipeline</div>
          <div class="t-step-val">${esc(langInfo.detected_language_name || langInfo.detected_language)} &rarr; ${esc(langInfo.response_language_name || langInfo.response_language)}</div>
          ${langInfo.translated_query ? `<div class="cand-breakdown">RAG query: <em>"${esc(langInfo.translated_query)}"</em></div>` : ""}
        </div>`
      : "";

    traceContent.innerHTML = `
      ${langBlock}
      ${ocrBlock}
      <div class="t-step">
        <div class="t-step-title">Conversation Memory (Turn #${esc(mem.turns || 1)})</div>
        <div class="t-step-val">Intent: <span class="mono">${esc(trace.intent || "new_query")}</span></div>
        <div class="cand-breakdown">
          Device: <strong>${esc(mem.device_name || "none")}</strong> &middot;
          Match: <strong>${esc(trace.match_source || "—")}</strong>
          ${mem.pending_query ? `<br>Pending issue: <em>"${esc(mem.pending_query)}"</em>` : ""}
        </div>
      </div>
      <div class="t-step">
        <div class="t-step-title">1. Safety Triage</div>
        <div class="t-step-val">${esc(trace.safety_check)}</div>
      </div>
      <div class="t-step">
        <div class="t-step-title">2. Detected Brands, Chips &amp; Error Codes</div>
        <div class="t-tokens">${brandPills}${errPill}</div>
        <div class="cand-breakdown" style="margin-top:4px;">Scope: <strong>${esc(trace.grounding_scope)}</strong></div>
      </div>
      <div class="t-step">
        <div class="t-step-title">3. Hybrid RAG Retrieval</div>
        ${retrievedHtml}
      </div>
      <div class="t-step">
        <div class="t-step-title">4. Answer Engine</div>
        <div class="t-step-val">${esc(trace.generator)}</div>
      </div>
    `;
  }

  let _tessLoading = null;
  function loadTesseractJs() {
    if (window.Tesseract) return Promise.resolve(window.Tesseract);
    if (_tessLoading) return _tessLoading;
    _tessLoading = new Promise((resolve, reject) => {
      const s = document.createElement("script");
      s.src = "https://cdn.jsdelivr.net/npm/tesseract.js@5/dist/tesseract.min.js";
      s.onload = () => resolve(window.Tesseract);
      s.onerror = () => reject(new Error("Could not load browser OCR engine"));
      document.head.appendChild(s);
    });
    return _tessLoading;
  }

  async function runClientOcr(dataUrl, filename) {
    const T = await loadTesseractJs();
    const img = await new Promise((res, rej) => {
      const el = new Image();
      el.onload = () => res(el);
      el.onerror = rej;
      el.src = dataUrl;
    });
    const maxDim = 1400;
    let w = img.naturalWidth || img.width;
    let h = img.naturalHeight || img.height;
    if (Math.max(w, h) > maxDim) {
      const s = maxDim / Math.max(w, h);
      w = Math.round(w * s);
      h = Math.round(h * s);
    } else if (Math.max(w, h) < 700) {
      const s = Math.min(2.5, 700 / Math.max(w, h, 1));
      w = Math.round(w * s);
      h = Math.round(h * s);
    }

    const c = document.createElement("canvas");
    c.width = w;
    c.height = h;
    const ctx = c.getContext("2d");
    ctx.drawImage(img, 0, 0, w, h);

    // Build grayscale + high-contrast AND inverted pass (reads glowing LED codes like OE / 4E on dark washers!)
    const srcData = ctx.getImageData(0, 0, w, h);
    const inv = ctx.createImageData(w, h);
    for (let i = 0; i < srcData.data.length; i += 4) {
      const g = Math.round(0.299 * srcData.data[i] + 0.587 * srcData.data[i + 1] + 0.114 * srcData.data[i + 2]);
      const hi = g > 140 ? 255 : (g < 80 ? 0 : g);
      srcData.data[i] = srcData.data[i + 1] = srcData.data[i + 2] = hi;
      inv.data[i] = inv.data[i + 1] = inv.data[i + 2] = 255 - hi;
      inv.data[i + 3] = 255;
    }
    ctx.putImageData(srcData, 0, 0);
    const passNormal = c.toDataURL("image/png");
    ctx.putImageData(inv, 0, 0);
    const passInv = c.toDataURL("image/png");

    const r1 = await T.recognize(passNormal, "eng");
    const t1 = (r1?.data?.text || "").replace(/[^\w\s:\-\./?()%]+/g, " ").replace(/\s+/g, " ").trim();
    let best = t1;
    if (t1.replace(/[^a-zA-Z0-9]/g, "").length < 4) {
      const r2 = await T.recognize(passInv, "eng");
      const t2 = (r2?.data?.text || "").replace(/[^\w\s:\-\./?()%]+/g, " ").replace(/\s+/g, " ").trim();
      if (t2.replace(/[^a-zA-Z0-9]/g, "").length > best.replace(/[^a-zA-Z0-9]/g, "").length) best = t2;
    }
    best = best.replace(/\b0E\b/g, "OE").slice(0, 500);
    return {
      filename: filename || "photo.jpg",
      format: "PHOTO",
      width: img.naturalWidth || w,
      height: img.naturalHeight || h,
      status: best ? "ok" : "empty",
      text: best,
    };
  }

  // Client-side CORS translation engine (instant on Cloud Run even when server egress is sandboxed)
  const _trCache = new Map();
  const _NON_ASCII_RE = /[^\x00-\x7F]/;
  const _LATIN_LANG_HINT_RE = /\b(mera|meri|mere|nahi|nhi|kar|raha|rahi|koni|mharo|thaaro|kaise|kya|band|chalu|kaam|bonjour|mon|ma|mes|pas|ordinateur|batterie|probleme|problème|fonctionne|mein|meine|nicht|funktioniert|akku|bildschirm|hilft|bitte|mi|funciona|pantalla|batería|ayuda|carga|meu|minha|carrega|tela|non|funziona|schermo|telefon|ekran|bilgisayar|tidak|bisa|layar|baterai)\b/i;
  const _RTL_LANGS = new Set(["ar", "ur"]);
  const _SEP_CLIENT = "\n<<<CLRN_SEP>>>\n";
  const _SEP_CLIENT_RE = /\s*<<<\s*CLRN_SEP\s*>>>\s*/i;

  function _langOptionLabel(code) {
    if (!langSelect || !code) return code || "English";
    const opt = Array.from(langSelect.options).find((o) => o.value.toLowerCase() === String(code).toLowerCase());
    if (!opt) return code;
    const m = opt.textContent.match(/^(.+?)\s*\((.+?)\)$/);
    return m ? { native: m[1].trim(), label: m[2].trim() } : { native: opt.textContent.trim(), label: opt.textContent.trim() };
  }

  async function _gtransClient(text, tl, sl = "auto") {
    const clean = String(text || "").trim();
    if (!clean) return { text, det: sl, ok: true };
    const key = `${sl}|${tl}|${clean}`;
    if (_trCache.has(key)) return _trCache.get(key);
    const url = `https://translate.googleapis.com/translate_a/single?client=gtx&sl=${encodeURIComponent(sl)}&tl=${encodeURIComponent(tl)}&dt=t&q=${encodeURIComponent(clean)}`;
    const res = await fetch(url);
    if (!res.ok) throw new Error("translate failed");
    const data = await res.json();
    const out = (data[0] || []).map((seg) => (seg && seg[0] ? seg[0] : "")).join("").trim();
    let det = (data[2] || sl || "en").toString();
    if (det.toLowerCase() === "zh" || det.toLowerCase() === "zh-cn") det = "zh-CN";
    else if (det.toLowerCase() === "zh-tw") det = "zh-TW";
    const result = { text: out || text, det, ok: Boolean(out) };
    if (_trCache.size > 500) _trCache.clear();
    _trCache.set(key, result);
    return result;
  }

  function _protectCodes(str) {
    const spans = [];
    const text = String(str || "").replace(/`([^`]+)`/g, (m) => {
      spans.push(m);
      return `__CLRNCODE${spans.length - 1}__`;
    });
    return { text, spans };
  }

  function _restoreCodes(str, spans) {
    let out = String(str || "");
    spans.forEach((orig, i) => {
      out = out.replace(new RegExp(`__\\s*CLRNCODE\\s*${i}\\s*__`, "gi"), orig);
    });
    return out.replace(/\*\*\s*([^\*]+?)\s*\*\*/g, (_, inner) => `**${inner.trim()}**`);
  }

  async function _translateBatchClient(items, tl, sl = "en") {
    const out = [...items];
    const todo = [];
    for (let i = 0; i < items.length; i++) {
      const s = String(items[i] || "").trim();
      if (!s) continue;
      const key = `${sl}|${tl}|${s}`;
      if (_trCache.has(key)) {
        out[i] = _trCache.get(key).text;
      } else {
        const p = _protectCodes(s);
        todo.push({ i, orig: s, prot: p.text, spans: p.spans });
      }
    }
    if (!todo.length) return { items: out, ok: true };

    const chunks = [];
    let cur = [];
    let curLen = 0;
    for (const item of todo) {
      const add = item.prot.length + _SEP_CLIENT.length;
      if (cur.length && curLen + add > 1200) {
        chunks.push(cur);
        cur = [];
        curLen = 0;
      }
      cur.push(item);
      curLen += add;
    }
    if (cur.length) chunks.push(cur);

    let allOk = true;
    await Promise.all(
      chunks.map(async (chunk) => {
        try {
          const r = await _gtransClient(chunk.map((c) => c.prot).join(_SEP_CLIENT), tl, sl);
          const parts = r.text.split(_SEP_CLIENT_RE);
          if (parts.length === chunk.length) {
            chunk.forEach((c, idx) => {
              const finalText = _restoreCodes(parts[idx].trim(), c.spans);
              out[c.i] = finalText;
              _trCache.set(`${sl}|${tl}|${c.orig}`, { text: finalText, det: sl, ok: true });
            });
          } else {
            await Promise.all(
              chunk.map(async (c) => {
                try {
                  const r1 = await _gtransClient(c.prot, tl, sl);
                  const finalText = _restoreCodes(r1.text.trim(), c.spans);
                  out[c.i] = finalText;
                  _trCache.set(`${sl}|${tl}|${c.orig}`, { text: finalText, det: sl, ok: true });
                } catch {
                  allOk = false;
                }
              })
            );
          }
        } catch {
          allOk = false;
        }
      })
    );
    return { items: out, ok: allOk };
  }

  async function _translatePayloadClient(data, targetLang, detectedLang, translatedQuery) {
    const metaNames = _langOptionLabel(targetLang);
    const detNames = _langOptionLabel(detectedLang || targetLang);
    const langMeta = {
      detected_language: detectedLang || targetLang,
      detected_language_name: detNames.native,
      response_language: targetLang,
      response_language_name: metaNames.native,
      response_language_label: metaNames.label,
      rtl: _RTL_LANGS.has(targetLang),
      translated_query: translatedQuery || null,
    };
    Object.assign(data, langMeta);
    if (data.trace) data.trace.language = langMeta;
    if (!targetLang || targetLang === "en") return data;

    const slots = [];
    const strings = [];
    const push = (key, val) => {
      if (typeof val === "string" && val.trim()) {
        slots.push({ key, idx: strings.length });
        strings.push(val);
      }
    };
    push("answer_intro", data.answer_intro);
    push("tip", data.tip);
    push("escalation_note", data.escalation_note);
    (data.steps || []).forEach((s, i) => push(`step:${i}`, stepToText(s)));
    (data.suggested_followups || []).forEach((f, i) => push(`fu:${i}`, f));
    if (data.tutorial && typeof data.tutorial === "object") {
      ["title", "what_it_means", "tools_needed", "estimated_time", "data_risk", "verify_fix", "when_to_stop"].forEach((k) => push(`tut:${k}`, data.tutorial[k]));
    }
    if (data.technician_handoff && data.technician_handoff.recommended) {
      ["title", "reason", "what_to_tell_tech", "copy_summary"].forEach((k) => push(`ho:${k}`, data.technician_handoff[k]));
    }
    if (!strings.length) return data;
    const tr = await _translateBatchClient(strings, targetLang, "en");
    if (!tr.ok) return data;
    delete data.translation_warning;
    slots.forEach(({ key, idx }) => {
      const val = tr.items[idx];
      if (key === "answer_intro") data.answer_intro = val;
      else if (key === "tip") data.tip = val;
      else if (key === "escalation_note") data.escalation_note = val;
      else if (key.startsWith("step:")) data.steps[Number(key.split(":")[1])] = val;
      else if (key.startsWith("fu:")) data.suggested_followups[Number(key.split(":")[1])] = val;
      else if (key.startsWith("tut:")) data.tutorial[key.split(":")[1]] = val;
      else if (key.startsWith("ho:")) data.technician_handoff[key.split(":")[1]] = val;
    });
    return data;
  }

  async function askCeleronova(query, explicitCustom) {
    const customName = explicitCustom !== undefined ? explicitCustom : customDeviceInput.value.trim();
    const fileToSend = pendingFile;
    const urlToShow = pendingDataUrl;
    clearAttachment();

    appendUserMsg(query, customName, urlToShow);
    btnSend.disabled = true;
    chatInput.value = "";

    let statusNote = null;
    const setThinking = (label) => {
      if (!statusNote) {
        statusNote = document.createElement("div");
        statusNote.className = "msg msg-assistant msg-thinking";
        statusNote.innerHTML = `<div class="msg-avatar">C</div><div class="msg-body thinking-body"><div class="thinking-dots" aria-hidden="true"><span></span><span></span><span></span></div><span class="thinking-label"></span></div>`;
        chatFeed.appendChild(statusNote);
      }
      const lbl = statusNote.querySelector(".thinking-label");
      if (lbl) lbl.textContent = label;
      scrollFeed();
    };

    try {
      stopSpeaking();
      let res;
      const activeLang = currentLanguage();
      let queryForServer = query;
      let detectedLang = activeLang === "auto" ? "en" : activeLang;
      let targetLang = activeLang === "auto" ? "en" : activeLang;
      let translatedQuery = null;

      // Translate non-English user input right in the browser when needed (fast & works reliably on Cloud Run!)
      const shouldDetect =
        query &&
        activeLang !== "en" &&
        (activeLang !== "auto" || _NON_ASCII_RE.test(query) || _LATIN_LANG_HINT_RE.test(query));
      if (shouldDetect) {
        setThinking("Translating your question…");
        try {
          const sl = activeLang === "auto" ? "auto" : (_NON_ASCII_RE.test(query) ? activeLang : "auto");
          const inp = await _gtransClient(query, "en", sl);
          if (inp.ok && inp.text) {
            detectedLang = inp.det || detectedLang;
            if (activeLang === "auto") targetLang = detectedLang === "auto" ? "en" : detectedLang;
            if (detectedLang !== "en") {
              queryForServer = inp.text;
              translatedQuery = inp.text;
            }
          }
        } catch {
          // Fall back to sending original query straight to server
        }
      }

      setThinking(fileToSend ? "Scanning photo error…" : "Finding best tutorial…");
      if (fileToSend) {
        const fd = new FormData();
        fd.append("file", fileToSend);
        fd.append("query", queryForServer);
        fd.append("custom_device", customName || "");
        fd.append("session_id", sessionId);
        fd.append("language", "en");
        fd.append("audience", userAudience);
        res = await fetch("/api/chat/image", { method: "POST", body: fd });
      } else {
        res = await fetch("/api/chat", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ query: queryForServer, custom_device: customName || null, session_id: sessionId, language: "en", audience: userAudience }),
        });
      }
      let data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Request failed");
      if (data.session_id) sessionId = data.session_id;

      // Cloud Run fallback: if server has no tesseract binary (and no live Gemini Vision), run real OCR right on the user's phone/browser!
      if (fileToSend && urlToShow && data.ocr_info && (data.ocr_info.status === "unavailable" || data.ocr_info.status === "empty")) {
        setThinking("Reading text from your photo on-device…");
        try {
          const clientOcr = await runClientOcr(urlToShow, fileToSend.name);
          if (clientOcr.text) {
            setThinking("Matching error code & tutorial…");
            const combined = [queryForServer, clientOcr.text].filter(Boolean).join(" ").trim();
            const r2 = await fetch("/api/chat", {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({
                query: combined,
                custom_device: customName || null,
                session_id: sessionId,
                ocr_info: clientOcr,
                language: "en",
                audience: userAudience,
              }),
            });
            const d2 = await r2.json();
            if (r2.ok) data = d2;
          }
        } catch {
          // Gracefully fall back to the server's caption prompt if CDN/OCR fails
        }
      }

      // Translate final response into user's selected (or auto-detected) language right in the browser!
      if (targetLang && targetLang !== "en") {
        setThinking("Translating steps into your language…");
        try {
          data = await _translatePayloadClient(data, targetLang, detectedLang, translatedQuery);
        } catch {
          // Show clean English reply if browser cannot reach translation service
        }
      }

      if (statusNote) { statusNote.remove(); statusNote = null; }
      appendAssistantMsg(data, query);
      if (data.trace) renderTrace(data.trace);

      chatMessages.push({
        role: "user",
        text: query,
        deviceTag: customName || "",
        hasImage: Boolean(fileToSend),
      });
      chatMessages.push({
        role: "assistant",
        originalQuery: query,
        data,
      });
      if (window.CeleronovaHistory && typeof window.CeleronovaHistory.saveConversation === "function") {
        window.CeleronovaHistory.saveConversation({
          sessionId,
          deviceName: customName || "",
          messages: chatMessages,
        });
      }
    } catch (err) {
      if (statusNote) { statusNote.remove(); statusNote = null; }
      appendAssistantMsg({ status: "not_found", answer_intro: `Error: ${err.message || "Could not reach backend server."}`, steps: [], citations: [] }, query);
    } finally {
      if (statusNote) { statusNote.remove(); statusNote = null; }
      btnSend.disabled = false;
      chatInput.focus();
    }
  }

  chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    const q = chatInput.value.trim();
    if (!q && !pendingFile) return;
    askCeleronova(q);
  });

  function renderWelcomeBubble() {
    chatFeed.innerHTML = `
      <div class="msg msg-assistant">
        <div class="msg-avatar">C</div>
        <div class="msg-body">
          <p class="msg-intro">New chat started. Type or <strong>speak with the mic</strong> in any of 31 languages, tap a quick demo above, enter an error code, or attach/paste a screenshot!</p>
        </div>
      </div>`;
  }

  btnClear.addEventListener("click", async () => {
    try {
      await fetch("/api/session/reset", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ session_id: sessionId }),
      });
    } catch {}
    sessionId = `web-${Math.random().toString(36).slice(2, 10)}`;
    chatMessages = [];
    customDeviceInput.value = "";
    clearAttachment();
    renderWelcomeBubble();
    traceLatency.textContent = "—";
    traceContent.className = "trace-empty";
    traceContent.innerHTML = `<p>Send any text or image question to inspect OCR, memory &amp; RAG trace.</p>`;
  });

  window.CeleronovaChatUI = {
    restoreChat({ sessionId: savedId, deviceName, messages }) {
      sessionId = savedId || `web-${Math.random().toString(36).slice(2, 10)}`;
      customDeviceInput.value = deviceName || "";
      clearAttachment();
      chatMessages = Array.isArray(messages) ? [...messages] : [];
      chatFeed.innerHTML = "";
      if (!chatMessages.length) {
        renderWelcomeBubble();
        return;
      }
      chatMessages.forEach((m) => {
        if (m.role === "user") {
          appendUserMsg(m.text || (m.hasImage ? "[Photo attached in earlier session]" : ""), m.deviceTag || "", "");
        } else if (m.role === "assistant" && m.data) {
          appendAssistantMsg(m.data, m.originalQuery || "");
        }
      });
      traceLatency.textContent = "Restored";
      traceContent.className = "trace-empty";
      traceContent.innerHTML = `<p>Restored saved chat (<strong>${chatMessages.length}</strong> messages). Ask a follow-up question to continue troubleshooting!</p>`;
      scrollFeed();
    },
  };

  async function loadBrands() {
    try {
      const res = await fetch("/api/brands");
      const data = await res.json();
      $("#brand-count").textContent = `${data.brands.length} profiles · ${data.tutorials_count} tutorials (${data.aliases_count} error aliases)`;
      $("#brand-chips").innerHTML = data.brands.map((b) => `<span class="tok" title="${esc(b.os_note)}">${esc(b.name)}</span>`).join("");
      const dl = $("#device-suggestions");
      if (dl) {
        const extra = ["OnePlus", "Realme", "OPPO", "Vivo", "Google Pixel", "Sony TV", "Bosch Washer", "Whirlpool Washer", "IFB Washer", "iPad", "AirPods"];
        const opts = [...data.brands.map((b) => b.name), ...extra];
        dl.innerHTML = opts.map((n) => `<option value="${esc(n)}"></option>`).join("");
      }
    } catch {}
  }

  const tutFilter = $("#tut-cat-filter");
  const tutSearch = $("#tut-search");
  const tutGrid = $("#tut-grid");
  const tutCount = $("#tut-count");

  async function loadTutorials() {
    const params = new URLSearchParams();
    if (tutFilter.value) params.set("category", tutFilter.value);
    if (tutSearch.value.trim()) params.set("q", tutSearch.value.trim());
    const res = await fetch(`/api/tutorials?${params.toString()}`);
    const data = await res.json();
    tutCount.textContent = `${data.count} tutorials`;
    tutGrid.innerHTML = data.tutorials.map((t) => {
      const badgeClass = t.severity === "escalate" ? "tag-escalate" : t.severity === "caution" ? "tag-caution" : "tag-answered";
      const diagramHtml = window.CeleronovaDiagrams
        ? window.CeleronovaDiagrams.renderDiagramHtml(t, { compact: true })
        : "";
      return `
        <article class="kb-card">
          <div class="kb-card-head">
            <span class="kb-id">${esc(t.code)}</span>
            <span class="status-tag ${badgeClass}" style="margin:0;">${esc(t.severity)}</span>
          </div>
          <h3>${esc(t.title)}</h3>
          <div class="kb-meta">${esc(t.brands)} &middot; ${esc(t.estimated_time)}</div>
          <p class="kb-excerpt">${esc(t.what_it_means)}</p>
          <details class="tut-details">
            <summary>View diagram &amp; ${t.steps.length}-step fix tutorial</summary>
            <div style="font-size:12px;margin-top:6px;color:var(--muted);"><strong>Tools:</strong> ${esc(t.tools_needed)} &middot; <strong>Data risk:</strong> ${esc(t.data_risk)}</div>
            <div class="view-mode-bar" role="group" aria-label="Tutorial display mode">
              <button type="button" class="vm-btn${solutionViewMode === "both" ? " active" : ""}" data-mode="both">Both</button>
              <button type="button" class="vm-btn${solutionViewMode === "visual" ? " active" : ""}" data-mode="visual">Visual</button>
              <button type="button" class="vm-btn${solutionViewMode === "written" ? " active" : ""}" data-mode="written">Written</button>
            </div>
            <div class="sol-wrap" data-mode="${esc(solutionViewMode)}">
              ${diagramHtml}
              <ol class="msg-steps tut-written-steps" style="font-size:12.5px;">${t.steps.map((s) => `<li>${inlineMd(s)}</li>`).join("")}</ol>
            </div>
            <div class="tut-verify" style="font-size:12px;"><strong>Verify:</strong> ${inlineMd(t.verify_fix)}</div>
            <div class="tut-stop" style="font-size:12px;"><strong>Stop if:</strong> ${inlineMd(t.when_to_stop)}</div>
          </details>
        </article>`;
    }).join("");
    tutGrid.querySelectorAll(".view-mode-bar .vm-btn").forEach((b) => {
      b.addEventListener("click", () => setSolutionViewMode(b.dataset.mode));
    });
    if (window.CeleronovaDiagrams) {
      window.CeleronovaDiagrams.wireDiagramInteractions(tutGrid, openDiagramZoom);
    }
  }

  tutFilter.addEventListener("change", loadTutorials);
  tutSearch.addEventListener("input", loadTutorials);

  async function loadEval(rerun = false) {
    const res = await fetch(rerun ? "/api/eval/run" : "/api/eval", { method: rerun ? "POST" : "GET" });
    const data = await res.json();
    $("#eval-metrics").innerHTML = `
      <div class="metric-card"><div class="metric-label">Overall accuracy</div><div class="metric-val">${data.overall_accuracy_pct}%</div><div class="metric-sub">${data.total_passed}/${data.total_cases} passed</div></div>
      <div class="metric-card"><div class="metric-label">Plain-English + Codes</div><div class="metric-val">${data.retrieval_hit_rate_pct}%</div><div class="metric-sub">Layman &amp; niche bugs</div></div>
      <div class="metric-card"><div class="metric-label">Counter-Q &amp; Handoff</div><div class="metric-val">${data.multiturn_accuracy_pct}%</div><div class="metric-sub">Proactive chips + auto</div></div>
      <div class="metric-card"><div class="metric-label">Safety recall</div><div class="metric-val">${data.safety_recall_pct}%</div><div class="metric-sub">Hazard blocks</div></div>
      <div class="metric-card"><div class="metric-label">Avg latency</div><div class="metric-val">${data.avg_latency_ms} ms</div><div class="metric-sub">Offline hybrid RAG</div></div>
    `;
    $("#eval-tbody").innerHTML = data.cases.map((c) => `
      <tr>
        <td class="mono">${esc(c.id)}</td>
        <td>${esc(c.category)}</td>
        <td class="mono">${esc(c.got_brands)}</td>
        <td>${esc(c.query)}</td>
        <td class="mono">${esc(c.got_doc)}</td>
        <td class="mono">${esc(c.got_status)}</td>
        <td><span class="${c.passed ? "pill-pass" : "pill-fail"}">${c.passed ? "PASS" : "FAIL"}</span></td>
      </tr>`).join("");
  }

  async function loadFeedback() {
    const res = await fetch("/api/feedback");
    const data = await res.json();
    $("#feedback-summary").textContent = `${data.summary.helpful} helpful · ${data.summary.unhelpful} unhelpful`;
    const list = $("#feedback-list");
    if (!data.entries.length) { list.innerHTML = "No feedback logged yet."; return; }
    list.innerHTML = data.entries.slice(0, 10).map((f) => `
      <div class="fb-item">
        <span><strong>${esc(f.rating.toUpperCase())}</strong> &middot; ${esc(f.query)} <span class="muted">(${esc(f.doc_id || f.status)})</span></span>
        <span class="mono muted">${esc(f.created_at.slice(0, 19).replace("T", " "))}</span>
      </div>`).join("");
  }

  $("#btn-run-eval").addEventListener("click", () => loadEval(true));

  // How-to-Use Guide Modal & 6-Step Interactive Spotlight Tour (v7.4)
  const guideModal = $("#guide-modal");
  const tourOverlay = $("#tour-overlay");
  const tourPopover = $("#tour-popover");
  const tourStepMeta = $("#tour-step-meta");
  const tourTitle = $("#tour-title");
  const tourBody = $("#tour-body");
  const btnTourPrev = $("#btn-tour-prev");
  const btnTourNext = $("#btn-tour-next");
  const btnTourSkip = $("#btn-tour-skip");

  function openGuideModal() {
    if (!guideModal) return;
    stopTour();
    guideModal.classList.remove("hidden");
  }

  function closeGuideModal() {
    if (!guideModal) return;
    guideModal.classList.add("hidden");
  }

  $("#btn-open-guide")?.addEventListener("click", openGuideModal);
  $("#btn-guide-close")?.addEventListener("click", closeGuideModal);
  $("#btn-guide-got-it")?.addEventListener("click", closeGuideModal);
  guideModal?.addEventListener("click", (e) => {
    if (e.target === guideModal) closeGuideModal();
  });

  $("#btn-guide-try-demo")?.addEventListener("click", () => {
    closeGuideModal();
    document.querySelector('[data-tab="chat"]')?.click();
    const firstDemo = document.querySelector('.demo-preset[data-query="OE error"]');
    if (firstDemo) firstDemo.click();
  });

  // Delegated click handler so welcome buttons work both on initial load & after "New chat"
  chatFeed.addEventListener("click", (e) => {
    if (e.target.closest("#btn-welcome-guide")) openGuideModal();
    if (e.target.closest("#btn-welcome-tour")) startTour();
  });

  const TOUR_STEPS = [
    {
      selector: "#custom-device",
      title: "1. Enter Your Device (Optional)",
      body: "Type any phone, laptop, PC chip, or appliance (e.g. Samsung S23, ASUS TUF, LG Washer). Not sure? Skip it — Celeronova will ask if needed!",
    },
    {
      selector: "#lang-select",
      title: "2. Choose Your Language",
      body: "Use Auto-detect or pick from 31 languages (Hindi, Marwari, Tamil, Telugu, Gujarati, Punjabi, Japanese, Chinese, French, German, Russian, Arabic & more).",
    },
    {
      selector: "#demo-bar",
      title: "3. One-Tap Example Problems",
      body: "New here? Tap any preset chip to see a full step-by-step fix, counter-questions, or safety warning instantly.",
    },
    {
      selector: ".chat-composer",
      title: "4. Ask by Typing, Mic, Camera, or Photo",
      body: "Describe your issue in plain words, tap 🎤 to speak, 📷 Camera to snap an error screen, or 🖼️ Gallery to upload a photo!",
    },
    {
      selector: "#btn-theme",
      title: "5. Switch Light / Dark Theme",
      body: "Tap anytime to switch between crisp Light mode and comfortable Dark mode — your choice is saved automatically.",
    },
    {
      selector: "#auth-slot",
      title: "6. Save History (100% Optional)",
      body: "You never have to sign in to use Celeronova. Sign in with Google only if you want your chats saved privately in the History tab.",
    },
  ];

  let tourIdx = -1;
  let tourEl = null;

  function clearTourHighlight() {
    if (tourEl) {
      tourEl.classList.remove("tour-highlight");
      tourEl = null;
    }
  }

  function positionTourPopover(target) {
    if (!tourPopover || !target) return;
    const rect = target.getBoundingClientRect();
    const popW = Math.min(330, window.innerWidth - 24);
    tourPopover.style.width = `${popW}px`;
    const popH = tourPopover.offsetHeight || 170;
    const spaceBelow = window.innerHeight - rect.bottom - 12;
    const spaceAbove = rect.top - 12;
    let top = rect.bottom + 12;
    if (top + popH > window.innerHeight - 12 && spaceAbove > spaceBelow) {
      top = rect.top - popH - 12;
    }
    top = Math.max(12, Math.min(top, Math.max(12, window.innerHeight - popH - 12)));
    let left = rect.left + rect.width / 2 - popW / 2;
    left = Math.max(12, Math.min(left, window.innerWidth - popW - 12));
    tourPopover.style.top = `${Math.round(top)}px`;
    tourPopover.style.left = `${Math.round(left)}px`;
  }

  function showTourStep(idx) {
    clearTourHighlight();
    if (idx < 0 || idx >= TOUR_STEPS.length) {
      stopTour();
      return;
    }
    tourIdx = idx;
    const step = TOUR_STEPS[idx];
    const target = document.querySelector(step.selector);
    if (!target || target.offsetParent === null) {
      showTourStep(idx + 1);
      return;
    }
    target.scrollIntoView({ behavior: "auto", block: "center" });
    tourEl = target;
    target.classList.add("tour-highlight");
    if (tourStepMeta) tourStepMeta.textContent = `Step ${idx + 1} of ${TOUR_STEPS.length}`;
    if (tourTitle) tourTitle.textContent = step.title;
    if (tourBody) tourBody.textContent = step.body;
    if (btnTourPrev) btnTourPrev.disabled = idx === 0;
    if (btnTourNext) btnTourNext.textContent = idx === TOUR_STEPS.length - 1 ? "Finish" : "Next →";
    tourOverlay?.classList.remove("hidden");
    tourPopover?.classList.remove("hidden");
    positionTourPopover(target);
    requestAnimationFrame(() => positionTourPopover(target));
    setTimeout(() => { if (tourEl === target && tourIdx === idx) positionTourPopover(target); }, 80);
    setTimeout(() => { if (tourEl === target && tourIdx === idx) positionTourPopover(target); }, 260);
  }

  function startTour() {
    closeGuideModal();
    document.querySelector('[data-tab="chat"]')?.click();
    showTourStep(0);
  }

  function stopTour() {
    clearTourHighlight();
    tourIdx = -1;
    tourOverlay?.classList.add("hidden");
    tourPopover?.classList.add("hidden");
  }

  $("#btn-guide-start-tour")?.addEventListener("click", startTour);
  btnTourPrev?.addEventListener("click", () => showTourStep(tourIdx - 1));
  btnTourNext?.addEventListener("click", () => showTourStep(tourIdx + 1));
  btnTourSkip?.addEventListener("click", stopTour);
  tourOverlay?.addEventListener("click", stopTour);
  window.addEventListener("resize", () => {
    if (tourEl && tourIdx >= 0) positionTourPopover(tourEl);
  });
  window.addEventListener("scroll", () => {
    if (tourEl && tourIdx >= 0) positionTourPopover(tourEl);
  }, { passive: true });
  window.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      if (diagramModal && !diagramModal.classList.contains("hidden")) closeDiagramZoom();
      if (guideModal && !guideModal.classList.contains("hidden")) closeGuideModal();
      if (tourIdx >= 0) stopTour();
    }
  });

  window.CeleronovaCompliance?.initTermsGate();
  loadHealth();
  loadBrands();
})();
