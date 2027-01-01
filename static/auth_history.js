// Optional Google Sign-In & Per-User Cloud Chat History for Celeronova.
// Guests can use every troubleshooting feature without signing in.
// Signing in with Google only unlocks saving and reopening past chats across devices.

const FIREBASE_SDK = "https://www.gstatic.com/firebasejs/11.1.0";

const $ = (sel) => document.querySelector(sel);

const OperationType = {
  CREATE: "create",
  UPDATE: "update",
  DELETE: "delete",
  LIST: "list",
  GET: "get",
  WRITE: "write",
};

const MAX_MESSAGES = 200;
const MAX_MESSAGES_JSON_LEN = 170000;

let app = null;
let auth = null;
let db = null;
let sdk = null;
let currentUser = null;
let unsubChats = null;
let savedChats = [];
let knownDocIds = new Set();
let toastTimer = null;
let cloudReady = false;

function esc(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function sanitizeChatId(raw) {
  const cleaned = String(raw || "").replace(/[^a-zA-Z0-9_-]/g, "").slice(0, 80);
  if (cleaned.length >= 4) return cleaned;
  return `web-${Math.random().toString(36).slice(2, 10)}`;
}

function formatRelativeTime(ts) {
  if (!ts) return "Just now";
  const ms = typeof ts.toMillis === "function" ? ts.toMillis() : Number(ts) || 0;
  if (!ms) return "Just now";
  const diffSec = Math.max(0, Math.round((Date.now() - ms) / 1000));
  if (diffSec < 60) return "Just now";
  if (diffSec < 3600) return `${Math.floor(diffSec / 60)}m ago`;
  if (diffSec < 86400) return `${Math.floor(diffSec / 3600)}h ago`;
  return new Date(ms).toLocaleDateString(undefined, { month: "short", day: "numeric" });
}

function handleFirestoreError(error, operationType, path) {
  const u = auth ? auth.currentUser : null;
  const errInfo = {
    error: error instanceof Error ? error.message : String(error),
    operationType,
    path,
    authInfo: {
      userId: u ? u.uid : null,
      email: u ? u.email : null,
      emailVerified: u ? u.emailVerified : null,
      isAnonymous: u ? u.isAnonymous : null,
      tenantId: u ? u.tenantId : null,
      providerInfo:
        u && Array.isArray(u.providerData)
          ? u.providerData.map((p) => ({ providerId: p.providerId, email: p.email }))
          : [],
    },
  };
  console.error("Firestore Error: ", JSON.stringify(errInfo));
  throw new Error(JSON.stringify(errInfo));
}

function standaloneUrl() {
  const u = new URL(window.location.href);
  if (u.hostname === "127.0.0.1") u.hostname = "localhost";
  return u.toString();
}

function showToast(message, showOpenLink = false) {
  const toast = $("#auth-toast");
  const text = $("#auth-toast-text");
  const link = $("#auth-toast-link");
  if (!toast || !text) return;
  text.textContent = message;
  if (link) {
    link.href = standaloneUrl();
    link.classList.toggle("hidden", !showOpenLink);
  }
  toast.classList.remove("hidden");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.add("hidden"), showOpenLink ? 12000 : 4500);
}

function showAuthError(message, showOpenLink = false) {
  const box = $("#auth-error-box");
  const text = $("#auth-error-text");
  const link = $("#auth-open-browser");
  if (box && text) {
    text.textContent = message;
    box.classList.remove("hidden");
  }
  if (link) {
    link.href = standaloneUrl();
    link.classList.toggle("hidden", !showOpenLink);
  }
  showToast(message, showOpenLink);
}

function clearAuthError() {
  const box = $("#auth-error-box");
  const banner = $("#history-error-banner");
  if (box) box.classList.add("hidden");
  if (banner) {
    banner.textContent = "";
    banner.classList.add("hidden");
  }
}

function setSaveStatus(label, state = "ok") {
  const pill = $("#save-status-pill");
  if (!pill) return;
  if (!currentUser) {
    pill.classList.add("hidden");
    return;
  }
  pill.textContent = label;
  pill.dataset.state = state;
  pill.classList.remove("hidden");
  const syncEl = $("#history-sync-state");
  if (syncEl) syncEl.textContent = label;
}

function updateAuthUI(user) {
  const btnSignIn = $("#btn-auth-signin");
  const userPill = $("#auth-user-pill");
  const avatar = $("#auth-avatar");
  const avatarFb = $("#auth-avatar-fallback");
  const userName = $("#auth-user-name");
  const signedOutView = $("#history-signed-out");
  const signedInView = $("#history-signed-in");
  const countBadge = $("#history-count-badge");

  if (user) {
    btnSignIn?.classList.add("hidden");
    userPill?.classList.remove("hidden");
    const first = (user.displayName || user.email || "Account").split(/[\s@]/)[0].slice(0, 18);
    if (userName) userName.textContent = first;
    if (user.photoURL && avatar) {
      avatar.src = user.photoURL;
      avatar.classList.remove("hidden");
      avatarFb?.classList.add("hidden");
    } else {
      avatar?.classList.add("hidden");
      if (avatarFb) {
        avatarFb.textContent = first.charAt(0).toUpperCase() || "U";
        avatarFb.classList.remove("hidden");
      }
    }
    signedOutView?.classList.add("hidden");
    signedInView?.classList.remove("hidden");
    setSaveStatus("Auto-save on", "ok");
  } else {
    btnSignIn?.classList.remove("hidden");
    userPill?.classList.add("hidden");
    signedOutView?.classList.remove("hidden");
    signedInView?.classList.add("hidden");
    savedChats = [];
    knownDocIds.clear();
    if (countBadge) countBadge.classList.add("hidden");
    setSaveStatus("", "ok");
    renderHistoryList();
  }
}

function renderHistoryList() {
  const listEl = $("#history-list");
  const badge = $("#history-count-badge");
  const subtitle = $("#history-subtitle");
  if (!listEl) return;

  if (badge) {
    if (currentUser && savedChats.length > 0) {
      badge.textContent = String(savedChats.length);
      badge.classList.remove("hidden");
    } else {
      badge.classList.add("hidden");
    }
  }

  if (!currentUser) {
    listEl.innerHTML = "";
    return;
  }

  if (subtitle) {
    subtitle.textContent = `${savedChats.length} saved conversation${savedChats.length === 1 ? "" : "s"} in your account.`;
  }

  if (!savedChats.length) {
    listEl.innerHTML = `
      <div class="history-zero">
        <p><strong>No saved chats yet.</strong></p>
        <p class="muted">Send a troubleshooting question in the Chat tab and it will appear here automatically.</p>
      </div>`;
    return;
  }

  listEl.innerHTML = savedChats
    .map((c) => {
      const deviceTag = c.deviceName
        ? `<span class="history-device-tag">${esc(c.deviceName)}</span>`
        : "";
      return `
        <article class="history-card" data-chat-id="${esc(c.id)}">
          <div class="history-card-top">
            <h3 class="history-card-title">${esc(c.title)}</h3>
            <span class="history-time">${esc(formatRelativeTime(c.updatedAt || c.createdAt))}</span>
          </div>
          <div class="history-card-meta">
            ${deviceTag}
            <span class="muted">${esc(c.messageCount || 0)} message${c.messageCount === 1 ? "" : "s"}</span>
          </div>
          <p class="history-snippet">${esc(c.lastMessage || "Saved troubleshooting conversation")}</p>
          <div class="history-card-actions">
            <button type="button" class="btn-primary btn-open-chat" data-chat-id="${esc(c.id)}">Open chat</button>
            <button type="button" class="btn-ghost btn-delete-chat" data-chat-id="${esc(c.id)}" aria-label="Delete saved chat">Delete</button>
          </div>
        </article>`;
    })
    .join("");

  listEl.querySelectorAll(".btn-open-chat").forEach((btn) => {
    btn.addEventListener("click", () => {
      const item = savedChats.find((x) => x.id === btn.dataset.chatId);
      if (!item) return;
      let messages = [];
      try {
        messages = JSON.parse(item.messagesJson || "[]");
      } catch {
        messages = [];
      }
      if (window.CeleronovaChatUI && typeof window.CeleronovaChatUI.restoreChat === "function") {
        window.CeleronovaChatUI.restoreChat({
          sessionId: item.id,
          deviceName: item.deviceName || "",
          messages,
        });
      }
      document.querySelector('[data-tab="chat"]')?.click();
    });
  });

  listEl.querySelectorAll(".btn-delete-chat").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.dataset.chatId;
      if (!id || !db || !currentUser) return;
      btn.disabled = true;
      btn.textContent = "Deleting…";
      try {
        await sdk.deleteDoc(sdk.doc(db, "chats", id));
        knownDocIds.delete(id);
      } catch (err) {
        btn.disabled = false;
        btn.textContent = "Delete";
        const banner = $("#history-error-banner");
        if (banner) {
          banner.textContent = "Could not delete chat right now. Please try again.";
          banner.classList.remove("hidden");
        }
        try {
          handleFirestoreError(err, OperationType.DELETE, `chats/${id}`);
        } catch {}
      }
    });
  });
}

function attachHistoryListener(user) {
  if (unsubChats) {
    unsubChats();
    unsubChats = null;
  }
  if (!user || !db || !sdk) return;

  const q = sdk.query(
    sdk.collection(db, "chats"),
    sdk.where("ownerId", "==", user.uid),
    sdk.limit(50)
  );

  unsubChats = sdk.onSnapshot(
    q,
    (snap) => {
      const items = [];
      const nextIds = new Set();
      snap.forEach((docSnap) => {
        nextIds.add(docSnap.id);
        items.push({ id: docSnap.id, ...docSnap.data() });
      });
      // Sort newest first client-side to avoid requiring a manual composite index
      items.sort((a, b) => {
        const am = a.updatedAt && typeof a.updatedAt.toMillis === "function" ? a.updatedAt.toMillis() : 0;
        const bm = b.updatedAt && typeof b.updatedAt.toMillis === "function" ? b.updatedAt.toMillis() : 0;
        return bm - am;
      });
      knownDocIds = nextIds;
      savedChats = items;
      renderHistoryList();
    },
    (err) => {
      const banner = $("#history-error-banner");
      if (banner) {
        banner.textContent = "Could not load saved chats. Check your connection or sign in again.";
        banner.classList.remove("hidden");
      }
      try {
        handleFirestoreError(err, OperationType.LIST, "chats");
      } catch {}
    }
  );
}

function trimMessagesForStorage(messages) {
  const clean = (Array.isArray(messages) ? messages : [])
    .slice(-MAX_MESSAGES)
    .map((m) => {
      if (m.role === "user") {
        return {
          role: "user",
          text: String(m.text || "").slice(0, 1000),
          deviceTag: String(m.deviceTag || "").slice(0, 160),
          hasImage: Boolean(m.hasImage),
        };
      }
      // Keep assistant tutorial/handoff payload compact and strip any trace blobs
      const payload = m.data && typeof m.data === "object" ? { ...m.data } : {};
      delete payload.trace;
      return {
        role: "assistant",
        originalQuery: String(m.originalQuery || "").slice(0, 600),
        data: payload,
      };
    });

  let serialized = JSON.stringify(clean);
  while (serialized.length > MAX_MESSAGES_JSON_LEN && clean.length > 2) {
    clean.splice(0, 2);
    serialized = JSON.stringify(clean);
  }
  if (serialized.length > MAX_MESSAGES_JSON_LEN) {
    const slim = clean.map((m) =>
      m.role === "assistant"
        ? {
            role: "assistant",
            originalQuery: m.originalQuery,
            data: {
              status: m.data?.status || "answered",
              answer_intro: String(m.data?.answer_intro || "").slice(0, 2000),
              steps: (m.data?.steps || []).slice(0, 8),
              citations: [],
              suggested_followups: [],
            },
          }
        : m
    );
    serialized = JSON.stringify(slim);
    return { messages: slim, serialized };
  }
  return { messages: clean, serialized };
}

const saveQueues = new Map();

function saveConversation(payload) {
  if (!currentUser || !db || !sdk || !payload || !Array.isArray(payload.messages) || !payload.messages.length) {
    return Promise.resolve();
  }
  const chatId = sanitizeChatId(payload.sessionId);
  const prev = saveQueues.get(chatId) || Promise.resolve();
  const next = prev.catch(() => {}).then(() => _saveConversationOnce(chatId, payload));
  saveQueues.set(chatId, next);
  return next;
}

async function _saveConversationOnce(chatId, { deviceName, messages }) {
  if (!currentUser || !db || !sdk || !Array.isArray(messages) || !messages.length) return;
  const firstUser = messages.find((m) => m.role === "user");
  const lastMsg = messages[messages.length - 1];
  const rawTitle = firstUser
    ? firstUser.text || (firstUser.hasImage ? "Photo troubleshooting" : "Saved chat")
    : "Saved chat";
  const title = String(rawTitle).trim().slice(0, 155) || "Saved chat";
  const cleanDevice = String(deviceName || firstUser?.deviceTag || "").trim().slice(0, 160);
  const rawSnippet =
    lastMsg.role === "user"
      ? lastMsg.text || "[Photo attached]"
      : String(lastMsg.data?.answer_intro || "").replace(/[*_`>#]/g, "");
  const lastMessage = String(rawSnippet).replace(/\s+/g, " ").trim().slice(0, 290);

  const { messages: trimmed, serialized } = trimMessagesForStorage(messages);
  const ref = sdk.doc(db, "chats", chatId);

  setSaveStatus("Saving…", "saving");
  try {
    if (knownDocIds.has(chatId)) {
      await sdk.updateDoc(ref, {
        title,
        deviceName: cleanDevice,
        lastMessage,
        messageCount: trimmed.length,
        messagesJson: serialized,
        updatedAt: sdk.serverTimestamp(),
      });
    } else {
      await sdk.setDoc(ref, {
        ownerId: currentUser.uid,
        title,
        deviceName: cleanDevice,
        lastMessage,
        messageCount: trimmed.length,
        messagesJson: serialized,
        createdAt: sdk.serverTimestamp(),
        updatedAt: sdk.serverTimestamp(),
      });
      knownDocIds.add(chatId);
    }
    setSaveStatus("Saved", "ok");
  } catch (err) {
    // If deleted in another tab, re-create cleanly once
    if (err && err.code === "not-found") {
      try {
        await sdk.setDoc(ref, {
          ownerId: currentUser.uid,
          title,
          deviceName: cleanDevice,
          lastMessage,
          messageCount: trimmed.length,
          messagesJson: serialized,
          createdAt: sdk.serverTimestamp(),
          updatedAt: sdk.serverTimestamp(),
        });
        knownDocIds.add(chatId);
        setSaveStatus("Saved", "ok");
        return;
      } catch {}
    }
    setSaveStatus("Save failed", "err");
    try {
      handleFirestoreError(err, OperationType.WRITE, `chats/${chatId}`);
    } catch {}
  }
}

async function signInWithGoogle() {
  clearAuthError();
  if (!cloudReady || !auth || !sdk) {
    showAuthError("Account sign-in isn't available in offline mode. You can keep using Celeronova freely!", false);
    return;
  }

  // Normalize 127.0.0.1 to localhost before popup sign-in
  if (window.location.hostname === "127.0.0.1") {
    const target = new URL(window.location.href);
    target.hostname = "localhost";
    window.location.replace(target.toString());
    return;
  }

  // Embedded webviews / preview panes may block Google OAuth popups
  const inIframe = window.self !== window.top;
  try {
    const provider = new sdk.GoogleAuthProvider();
    provider.setCustomParameters({ prompt: "select_account" });
    await sdk.signInWithPopup(auth, provider);
    showToast("Signed in! Your chats will auto-save privately to your account.");
  } catch (err) {
    const code = err?.code || "";
    if (
      inIframe ||
      code === "auth/popup-blocked" ||
      code === "auth/popup-closed-by-user" ||
      code === "auth/cancelled-popup-request" ||
      code === "auth/unauthorized-domain"
    ) {
      const msg =
        code === "auth/unauthorized-domain"
          ? "This address isn't authorized for sign-in yet. Open the live Celeronova app in your browser or wait a moment and reload."
          : "Google sign-in popup was blocked or closed. Open Celeronova directly in your browser to sign in.";
      showAuthError(msg, true);
    } else {
      showAuthError("Sign-in didn't finish. Please try again — or keep using Celeronova without signing in.", inIframe);
    }
  }
}

async function signOutUser() {
  if (!auth || !sdk) return;
  if (unsubChats) {
    unsubChats();
    unsubChats = null;
  }
  await sdk.signOut(auth);
  showToast("Signed out. You can still use Celeronova freely as a guest.");
}

async function initFirebase() {
  try {
    const res = await fetch("/api/firebase-config");
    if (!res.ok) return;
    const cfg = await res.json();
    if (!cfg || !cfg.enabled) return;

    const [appMod, authMod, fsMod] = await Promise.all([
      import(`${FIREBASE_SDK}/firebase-app.js`),
      import(`${FIREBASE_SDK}/firebase-auth.js`),
      import(`${FIREBASE_SDK}/firebase-firestore.js`),
    ]);

    sdk = { ...appMod, ...authMod, ...fsMod };
    app = sdk.initializeApp({
      apiKey: cfg.apiKey,
      appId: cfg.appId,
      authDomain: cfg.authDomain,
      messagingSenderId: cfg.messagingSenderId,
      projectId: cfg.projectId,
      storageBucket: cfg.storageBucket,
    });
    auth = sdk.getAuth(app);
    db = sdk.getFirestore(app, cfg.firestoreDatabaseId);
    cloudReady = true;

    sdk.onAuthStateChanged(auth, (user) => {
      currentUser = user || null;
      updateAuthUI(currentUser);
      attachHistoryListener(currentUser);
    });
  } catch (err) {
    console.warn("Optional cloud history unavailable:", err);
    cloudReady = false;
  }
}

// Wire UI events
$("#btn-auth-signin")?.addEventListener("click", signInWithGoogle);
$("#btn-history-signin")?.addEventListener("click", signInWithGoogle);
$("#btn-auth-signout")?.addEventListener("click", signOutUser);
$("#btn-continue-guest")?.addEventListener("click", () => {
  document.querySelector('[data-tab="chat"]')?.click();
});
$("#btn-history-new-chat")?.addEventListener("click", () => {
  document.querySelector("#btn-clear-chat")?.click();
  document.querySelector('[data-tab="chat"]')?.click();
});
$("#auth-toast-close")?.addEventListener("click", () => {
  $("#auth-toast")?.classList.add("hidden");
});

window.CeleronovaHistory = {
  isSignedIn: () => Boolean(currentUser),
  saveConversation,
  signIn: signInWithGoogle,
};

// Also render initial signed-out notice link if embedded in iframe
if (window.self !== window.top) {
  const link = $("#auth-open-browser");
  if (link) link.href = standaloneUrl();
}

initFirebase();
