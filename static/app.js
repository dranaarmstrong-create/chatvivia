const SPEECH_LOCALES = {
  en: "en-US",
  es: "es-ES",
  fr: "fr-FR",
  pt: "pt-BR",
  it: "it-IT",
  de: "de-DE",
  sr: "sr-RS",
  ar: "ar-SA",
  ja: "ja-JP",
  hi: "hi-IN",
  el: "el-GR",
  tr: "tr-TR",
  ur: "ur-PK",
  id: "id-ID",
  ru: "ru-RU",
  sw: "sw-KE",
};

const state = {
  sessionId: null,
  guidedMode: true,
  language: "en",
  languages: [],
  uiStrings: {},
  busy: false,
  listening: false,
  activeSpeakBtn: null,
  activeAudio: null,
  ttsCache: new Map(),
};

const STEP_INDEX = {
  age: 1,
  family_history: 2,
  reproductive_history: 3,
  lifestyle: 4,
  symptoms: 5,
};

const els = {
  brandTitle: document.getElementById("brand-title"),
  brandSubtitle: document.getElementById("brand-subtitle"),
  languageSelect: document.getElementById("language-select"),
  clinicModalBtn: document.getElementById("clinic-modal-btn"),
  privacyPill: document.getElementById("privacy-pill"),
  clearBtn: document.getElementById("clear-btn"),
  disclaimerPrefix: document.getElementById("disclaimer-prefix"),
  disclaimerBody: document.getElementById("disclaimer-body"),
  progressStrip: document.getElementById("progress-strip"),
  progressLabel: document.getElementById("progress-label"),
  progressFill: document.getElementById("progress-fill"),
  switchFreeBtn: document.getElementById("switch-free-btn"),
  chatMessages: document.getElementById("chat-messages"),
  quickReplies: document.getElementById("quick-replies"),
  chatForm: document.getElementById("chat-form"),
  uploadReportBtn: document.getElementById("upload-report-btn"),
  uploadReportCardBtn: document.getElementById("upload-report-card-btn"),
  micBtn: document.getElementById("mic-btn"),
  chatInput: document.getElementById("chat-input"),
  sendBtn: document.getElementById("send-btn"),
  startSessionTitle: document.getElementById("start-session-title"),
  startGuidedBtn: document.getElementById("start-guided-btn"),
  startFreeBtn: document.getElementById("start-free-btn"),
  signalTitle: document.getElementById("signal-title"),
  riskBadge: document.getElementById("risk-badge"),
  riskHeadline: document.getElementById("risk-headline"),
  riskSummary: document.getElementById("risk-summary"),
  notedFactorsTitle: document.getElementById("noted-factors-title"),
  riskIndicatorsWrap: document.getElementById("risk-indicators-wrap"),
  riskIndicators: document.getElementById("risk-indicators"),
  screeningNotesTitle: document.getElementById("screening-notes-title"),
  riskScreeningWrap: document.getElementById("risk-screening-wrap"),
  riskScreening: document.getElementById("risk-screening"),
  visitPrepBtn: document.getElementById("visit-prep-btn"),
  calendarExportBtn: document.getElementById("calendar-export-btn"),
  clinicBookCta: document.getElementById("clinic-book-cta"),
  guidesTitle: document.getElementById("guides-title"),
  guidesCaption: document.getElementById("guides-caption"),
  articlesList: document.getElementById("articles-list"),
  hospitalSearch: document.getElementById("hospital-search"),
  hospitalsList: document.getElementById("hospitals-list"),
  regionTabs: document.querySelectorAll(".region-tab"),
  // Clinic White-Label Modal
  clinicModal: document.getElementById("clinic-modal"),
  clinicModalClose: document.getElementById("clinic-modal-close"),
  clinicForm: document.getElementById("clinic-form"),
  clinicNameInput: document.getElementById("clinic-name-input"),
  clinicColorInput: document.getElementById("clinic-color-input"),
  clinicCtaInput: document.getElementById("clinic-cta-input"),
  clinicBookInput: document.getElementById("clinic-book-input"),
  clinicResetBtn: document.getElementById("clinic-reset-btn"),
  clinicWidgetCode: document.getElementById("clinic-widget-code"),
  copyWidgetBtn: document.getElementById("copy-widget-btn"),
  clinicEmbedCode: document.getElementById("clinic-embed-code"),
  copyEmbedBtn: document.getElementById("copy-embed-btn"),
  // Doctor Visit Prep Modal
  visitPrepModal: document.getElementById("visit-prep-modal"),
  visitPrepClose: document.getElementById("visit-prep-close"),
  prepLanguageSelect: document.getElementById("prep-language-select"),
  prepRefreshBtn: document.getElementById("prep-refresh-btn"),
  prepPrintBtn: document.getElementById("prep-print-btn"),
  prepSheet: document.getElementById("printable-prep-sheet"),
  prepBrandName: document.getElementById("prep-brand-name"),
  prepMeta: document.getElementById("prep-meta"),
  prepTierBadge: document.getElementById("prep-tier-badge"),
  prepProfileList: document.getElementById("prep-profile-list"),
  prepRiskHeadline: document.getElementById("prep-risk-headline"),
  prepRiskSummary: document.getElementById("prep-risk-summary"),
  prepScreeningList: document.getElementById("prep-screening-list"),
  prepQuestionsList: document.getElementById("prep-questions-list"),
  prepDisclaimer: document.getElementById("prep-disclaimer"),
  // Report Upload Modal
  reportModal: document.getElementById("report-modal"),
  reportModalClose: document.getElementById("report-modal-close"),
  reportForm: document.getElementById("report-form"),
  reportTypeSelect: document.getElementById("report-type-select"),
  reportFileInput: document.getElementById("report-file-input"),
  reportNotesInput: document.getElementById("report-notes-input"),
  reportError: document.getElementById("report-error"),
  reportSubmitBtn: document.getElementById("report-submit-btn"),
};

function currentUi() {
  return state.uiStrings[state.language] || state.uiStrings.en || {};
}

function applyUiLanguage(langCode) {
  state.language = langCode;
  const meta = state.languages.find((l) => l.code === langCode) || { rtl: false };
  document.documentElement.lang = langCode;
  document.documentElement.dir = meta.rtl ? "rtl" : "ltr";

  const ui = currentUi();
  if (!ui.subtitle) return;

  els.brandSubtitle.textContent = ui.subtitle;
  els.privacyPill.textContent = ui.privacy_pill;
  els.clearBtn.textContent = ui.erase_btn;
  els.disclaimerPrefix.textContent = ui.disclaimer_prefix;
  els.disclaimerBody.textContent = ui.disclaimer_body;
  els.switchFreeBtn.textContent = ui.skip_free;
  els.chatInput.placeholder = ui.placeholder;
  els.sendBtn.textContent = ui.send;
  els.startSessionTitle.textContent = ui.start_session;
  els.startGuidedBtn.textContent = ui.guided_btn;
  els.startFreeBtn.textContent = ui.free_btn;
  els.signalTitle.textContent = ui.signal_title;
  els.notedFactorsTitle.textContent = ui.noted_factors;
  els.screeningNotesTitle.textContent = ui.screening_notes;
  els.guidesTitle.textContent = ui.guides_title;
  els.guidesCaption.textContent = ui.guides_caption;
}

function escapeHtml(text) {
  return text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function formatMessageHtml(text) {
  const escaped = escapeHtml(text);
  const lines = escaped.split("\n");
  let html = "";
  let inList = false;

  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (line.startsWith("- ") || line.startsWith("* ")) {
      if (!inList) {
        html += "<ul>";
        inList = true;
      }
      const item = line.slice(2)
        .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
        .replace(/\*(.+?)\*/g, "<em>$1</em>");
      html += `<li>${item}</li>`;
    } else {
      if (inList) {
        html += "</ul>";
        inList = false;
      }
      if (line.length > 0) {
        const formatted = line
          .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
          .replace(/\*(.+?)\*/g, "<em>$1</em>");
        html += `<p>${formatted}</p>`;
      }
    }
  }
  if (inList) html += "</ul>";
  return html;
}

function stopSpeaking() {
  if (state.activeAudio) {
    state.activeAudio.pause();
    state.activeAudio.currentTime = 0;
    state.activeAudio = null;
  }
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
  if (state.activeSpeakBtn) {
    state.activeSpeakBtn.textContent = "🔊 Listen";
    state.activeSpeakBtn.disabled = false;
    state.activeSpeakBtn = null;
  }
}

function pickBestBrowserVoice(locale) {
  if (!("speechSynthesis" in window)) return null;
  const voices = window.speechSynthesis.getVoices() || [];
  const langPrefix = locale.split("-")[0].toLowerCase();
  const preferredNames = [
    "Samantha",
    "Karen",
    "Moira",
    "Tessa",
    "Google US English",
    "Google UK English Female",
    "Microsoft Aria",
    "Natural",
    "Enhanced",
    "Premium",
  ];
  const matching = voices.filter((v) => (v.lang || "").toLowerCase().startsWith(langPrefix));
  for (const name of preferredNames) {
    const found = matching.find((v) => v.name.includes(name));
    if (found) return found;
  }
  return matching[0] || null;
}

async function speakText(rawText, btn) {
  if (state.activeSpeakBtn === btn) {
    stopSpeaking();
    return;
  }
  stopSpeaking();

  state.activeSpeakBtn = btn;
  const cacheKey = `${state.language}::${rawText}`;

  try {
    let audioUrl = state.ttsCache.get(cacheKey);
    if (!audioUrl) {
      btn.textContent = "⏳ Preparing voice…";
      btn.disabled = true;
      const res = await fetch("/api/tts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: rawText, language: state.language }),
      });
      if (!res.ok) throw new Error("TTS fallback");
      const blob = await res.blob();
      audioUrl = URL.createObjectURL(blob);
      state.ttsCache.set(cacheKey, audioUrl);
    }

    // User may have clicked Stop or switched messages while loading
    if (state.activeSpeakBtn !== btn) return;

    const audio = new Audio(audioUrl);
    state.activeAudio = audio;
    btn.disabled = false;
    btn.textContent = "⏹ Stop";
    audio.onended = () => stopSpeaking();
    audio.onerror = () => stopSpeaking();
    await audio.play();
    return;
  } catch {
    // Graceful fallback to best available browser voice if in Demo Mode
    btn.disabled = false;
    if (!("speechSynthesis" in window)) {
      stopSpeaking();
      return;
    }
    const plain = rawText.replace(/\*\*/g, "").replace(/\*/g, "").replace(/#+\s?/g, "");
    const utter = new SpeechSynthesisUtterance(plain);
    const locale = SPEECH_LOCALES[state.language] || "en-US";
    utter.lang = locale;
    const bestVoice = pickBestBrowserVoice(locale);
    if (bestVoice) utter.voice = bestVoice;
    utter.rate = 0.96;
    utter.onend = () => stopSpeaking();
    utter.onerror = () => stopSpeaking();
    btn.textContent = "⏹ Stop";
    window.speechSynthesis.speak(utter);
  }
}

function appendMessage(role, content, isTyping = false, savePayload = null) {
  const div = document.createElement("div");
  div.className = `message ${role}${isTyping ? " typing-indicator" : ""}`;
  div.innerHTML = isTyping ? escapeHtml(content) : formatMessageHtml(content);

  if (role === "assistant" && !isTyping) {
    const footer = document.createElement("div");
    footer.className = "msg-footer";
    footer.style.gap = "8px";

    if (savePayload && window.ChatViviaJournal) {
      const saveBtn = document.createElement("button");
      saveBtn.type = "button";
      saveBtn.className = "msg-speak-btn";
      saveBtn.textContent = "💾 Save to My Journal";
      saveBtn.addEventListener("click", () => {
        window.ChatViviaJournal.saveReportExplanation(savePayload);
      });
      footer.appendChild(saveBtn);
    }

    const speakBtn = document.createElement("button");
    speakBtn.type = "button";
    speakBtn.className = "msg-speak-btn";
    speakBtn.textContent = "🔊 Listen";
    speakBtn.addEventListener("click", () => speakText(content, speakBtn));
    footer.appendChild(speakBtn);

    if (footer.children.length > 0) {
      div.appendChild(footer);
    }
  }

  els.chatMessages.appendChild(div);
  els.chatMessages.scrollTop = els.chatMessages.scrollHeight;
  return div;
}

function renderQuickReplies(replies) {
  els.quickReplies.innerHTML = "";
  (replies || []).forEach((item) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "chip";
    btn.textContent = item.label;
    btn.addEventListener("click", () => sendMessage(item.value));
    els.quickReplies.appendChild(btn);
  });
}

function updateProgress(intakeStep, guidedMode) {
  if (!guidedMode || intakeStep === "completed" || !STEP_INDEX[intakeStep]) {
    els.progressStrip.classList.add("hidden");
    return;
  }
  const idx = STEP_INDEX[intakeStep];
  const ui = currentUi();
  els.progressStrip.classList.remove("hidden");
  els.progressLabel.textContent = `${ui.step_prefix || "Step"} ${idx} ${ui.of || "of"} 5`;
  els.progressFill.style.width = `${idx * 20}%`;
}

function updateRiskCard(risk) {
  const ui = currentUi();
  if (!risk) {
    els.riskBadge.className = "risk-badge risk-pending";
    els.riskBadge.textContent = ui.signal_pending || "Pending";
    els.riskHeadline.textContent = ui.signal_headline_default || "Complete the check or share symptoms";
    els.riskSummary.textContent =
      ui.signal_summary_default ||
      "As you share age, history, or symptoms, personalized non-diagnostic awareness signals and screening reminders will appear here.";
    els.riskIndicatorsWrap.classList.add("hidden");
    els.riskScreeningWrap.classList.add("hidden");
    return;
  }

  const tier = risk.tier || "low";
  els.riskBadge.className = `risk-badge risk-${tier}`;
  els.riskBadge.textContent = tier.toUpperCase();
  els.riskHeadline.textContent = risk.headline;
  els.riskSummary.textContent = risk.summary;

  if (risk.triggered_indicators && risk.triggered_indicators.length > 0) {
    els.riskIndicators.innerHTML = risk.triggered_indicators
      .map((item) => `<li>${escapeHtml(item)}</li>`)
      .join("");
    els.riskIndicatorsWrap.classList.remove("hidden");
  } else {
    els.riskIndicatorsWrap.classList.add("hidden");
  }

  if (risk.screening_recommendations && risk.screening_recommendations.length > 0) {
    els.riskScreening.innerHTML = risk.screening_recommendations
      .map((item) => `<li>${escapeHtml(item)}</li>`)
      .join("");
    els.riskScreeningWrap.classList.remove("hidden");
  } else {
    els.riskScreeningWrap.classList.add("hidden");
  }
}

function renderArticles(articles) {
  els.articlesList.innerHTML = "";
  (articles || []).forEach((art) => {
    const a = document.createElement("a");
    a.className = "article-item";
    a.href = art.url;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
    a.innerHTML = `
      <div class="article-source">${escapeHtml(art.source)}</div>
      <div class="article-title">${escapeHtml(art.title)} ↗</div>
      <div class="article-summary">${escapeHtml(art.summary)}</div>
    `;
    els.articlesList.appendChild(a);
  });
}

function setBusy(isBusy) {
  state.busy = isBusy;
  els.sendBtn.disabled = isBusy;
  els.chatInput.disabled = isBusy;
  els.languageSelect.disabled = isBusy;
}

async function loadLanguages() {
  try {
    const res = await fetch("/api/languages");
    const data = await res.json();
    state.languages = data.languages || [];
    state.uiStrings = data.ui || {};

    els.languageSelect.innerHTML = "";
    els.prepLanguageSelect.innerHTML = "";
    state.languages.forEach((lang) => {
      const opt = document.createElement("option");
      opt.value = lang.code;
      opt.textContent = `${lang.native_name} (${lang.name})`;
      els.languageSelect.appendChild(opt);
      els.prepLanguageSelect.appendChild(opt.cloneNode(true));
    });

    // Auto-select browser language if supported
    const browserLang = (navigator.language || "en").toLowerCase().split("-")[0];
    const matched = state.languages.find((l) => l.code === browserLang);
    state.language = matched ? matched.code : "en";
    els.languageSelect.value = state.language;
    applyUiLanguage(state.language);
  } catch {
    state.language = "en";
  }
}

async function startSession(guidedMode = true) {
  stopSpeaking();
  if (state.sessionId) {
    await fetch(`/api/sessions/${state.sessionId}`, { method: "DELETE" }).catch(() => {});
  }
  state.guidedMode = guidedMode;
  els.startGuidedBtn.classList.toggle("active", guidedMode);
  els.startFreeBtn.classList.toggle("active", !guidedMode);
  els.chatMessages.innerHTML = "";
  els.quickReplies.innerHTML = "";
  updateRiskCard(null);

  setBusy(true);
  try {
    const res = await fetch("/api/sessions", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ guided_mode: guidedMode, language: state.language }),
    });
    const data = await res.json();
    state.sessionId = data.session_id;
    appendMessage("assistant", data.reply);
    renderQuickReplies(data.quick_replies);
    updateProgress(data.intake_step, data.guided_mode);
    renderArticles(data.recommended_articles);
  } catch (err) {
    appendMessage("assistant", "Sorry, I couldn't connect to the server. Please refresh and try again.");
  } finally {
    setBusy(false);
    els.chatInput.focus();
  }
}

async function sendMessage(text) {
  const clean = text.trim();
  if (!clean || state.busy || !state.sessionId) return;

  appendMessage("user", clean);
  els.chatInput.value = "";
  els.quickReplies.innerHTML = "";
  const ui = currentUi();
  const typingEl = appendMessage("assistant", ui.thinking || "Thinking…", true);
  setBusy(true);

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        session_id: state.sessionId,
        message: clean,
        language: state.language,
      }),
    });
    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`);
    }
    const data = await res.json();
    typingEl.remove();
    appendMessage("assistant", data.reply);
    renderQuickReplies(data.quick_replies);
    updateProgress(data.intake_step, data.guided_mode);
    if (data.risk_assessment) {
      updateRiskCard(data.risk_assessment);
    }
    if (data.recommended_articles && data.recommended_articles.length > 0) {
      renderArticles(data.recommended_articles);
    }
  } catch (err) {
    typingEl.remove();
    appendMessage("assistant", "I ran into a connection issue. Please try sending your message again.");
  } finally {
    setBusy(false);
    els.chatInput.focus();
  }
}

els.chatForm.addEventListener("submit", (e) => {
  e.preventDefault();
  sendMessage(els.chatInput.value);
});

els.languageSelect.addEventListener("change", () => {
  applyUiLanguage(els.languageSelect.value);
  startSession(state.guidedMode);
});

els.clearBtn.addEventListener("click", () => startSession(state.guidedMode));
els.startGuidedBtn.addEventListener("click", () => startSession(true));
els.startFreeBtn.addEventListener("click", () => startSession(false));
els.switchFreeBtn.addEventListener("click", () => startSession(false));

// ---- Clinic White-Label Demo & URL Theming ----
function applyClinicBranding({ name, color, bookUrl, ctaLabel }) {
  const brand = (name || "").trim() || "ChatVivia";
  els.brandTitle.textContent = brand;
  document.title = `${brand} — Women Oncology Support & Awareness`;

  const accent = /^#[0-9a-fA-F]{6}$/.test(color || "") ? color : "#8e3b63";
  document.documentElement.style.setProperty("--primary", accent);
  document.documentElement.style.setProperty("--primary-hover", accent);

  const cleanUrl = (bookUrl || "").trim();
  if (cleanUrl && /^https?:\/\//i.test(cleanUrl)) {
    els.clinicBookCta.href = cleanUrl;
    els.clinicBookCta.textContent = `${(ctaLabel || "Book a Screening / Consult").trim()} ↗`;
    els.clinicBookCta.classList.remove("hidden");
  } else {
    els.clinicBookCta.classList.add("hidden");
  }

  updateClinicEmbedCode({ name: brand, color: accent, bookUrl: cleanUrl, ctaLabel });
}

function updateClinicEmbedCode({ name, color, bookUrl, ctaLabel }) {
  const params = new URLSearchParams();
  params.set("embed", "1");
  if (name && name !== "ChatVivia") params.set("clinic", name);
  if (color && color !== "#8e3b63") params.set("color", color);
  if (bookUrl) params.set("book", bookUrl);
  if (ctaLabel && ctaLabel !== "Book a Screening / Consult") params.set("cta", ctaLabel);

  const base = window.location.origin;
  const src = `${base}/?${params.toString()}`;
  els.clinicEmbedCode.value = `<iframe src="${src}" width="100%" height="760" style="border:1px solid #eadce3;border-radius:16px;" allow="microphone" title="${name || "ChatVivia"}"></iframe>`;

  // 1-Line Floating Chat Bubble Script
  const attrs = [`src="${base}/static/widget.js"`];
  if (name && name !== "ChatVivia") attrs.push(`data-clinic="${name.replace(/"/g, "&quot;")}"`);
  if (color && color !== "#8e3b63") attrs.push(`data-color="${color}"`);
  if (bookUrl) attrs.push(`data-book="${bookUrl.replace(/"/g, "&quot;")}"`);
  if (ctaLabel && ctaLabel !== "Book a Screening / Consult") attrs.push(`data-cta="${ctaLabel.replace(/"/g, "&quot;")}"`);
  els.clinicWidgetCode.value = `<script ${attrs.join(" ")}></script>`;
}

function initClinicBrandingFromUrl() {
  const params = new URLSearchParams(window.location.search);
  const name = params.get("clinic") || "";
  const color = params.get("color") || "#8e3b63";
  const bookUrl = params.get("book") || "";
  const ctaLabel = params.get("cta") || "Book a Screening / Consult";
  const isEmbedded = params.get("embed") === "1";

  if (isEmbedded && els.clinicModalBtn) {
    els.clinicModalBtn.classList.add("hidden");
  }

  els.clinicNameInput.value = name;
  els.clinicColorInput.value = /^#[0-9a-fA-F]{6}$/.test(color) ? color : "#8e3b63";
  els.clinicBookInput.value = bookUrl;
  els.clinicCtaInput.value = ctaLabel;

  if (name || bookUrl || color !== "#8e3b63") {
    applyClinicBranding({ name, color, bookUrl, ctaLabel });
  } else {
    updateClinicEmbedCode({ name: "ChatVivia", color: "#8e3b63", bookUrl: "", ctaLabel });
  }
}

els.clinicModalBtn.addEventListener("click", () => {
  els.clinicModal.classList.remove("hidden");
});
els.clinicModalClose.addEventListener("click", () => {
  els.clinicModal.classList.add("hidden");
});
els.clinicModal.addEventListener("click", (e) => {
  if (e.target === els.clinicModal) els.clinicModal.classList.add("hidden");
});

els.clinicForm.addEventListener("submit", (e) => {
  e.preventDefault();
  applyClinicBranding({
    name: els.clinicNameInput.value,
    color: els.clinicColorInput.value,
    bookUrl: els.clinicBookInput.value,
    ctaLabel: els.clinicCtaInput.value,
  });
});

els.clinicResetBtn.addEventListener("click", () => {
  els.clinicNameInput.value = "";
  els.clinicColorInput.value = "#8e3b63";
  els.clinicBookInput.value = "";
  els.clinicCtaInput.value = "Book a Screening / Consult";
  applyClinicBranding({ name: "ChatVivia", color: "#8e3b63", bookUrl: "", ctaLabel: "Book a Screening / Consult" });
});

els.copyWidgetBtn.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(els.clinicWidgetCode.value);
    els.copyWidgetBtn.textContent = "Copied ✓";
    setTimeout(() => (els.copyWidgetBtn.textContent = "Copy 1-Line Script"), 1800);
  } catch {
    els.clinicWidgetCode.select();
  }
});

els.copyEmbedBtn.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(els.clinicEmbedCode.value);
    els.copyEmbedBtn.textContent = "Copied ✓";
    setTimeout(() => (els.copyEmbedBtn.textContent = "Copy Embed Code"), 1800);
  } catch {
    els.clinicEmbedCode.select();
  }
});

// ---- Doctor Visit Prep (PDF) Modal ----
async function loadVisitPrep(targetLang) {
  if (!state.sessionId) return;
  els.prepMeta.textContent = "Generating personalized summary…";
  els.prepRefreshBtn.disabled = true;

  try {
    const res = await fetch(`/api/sessions/${state.sessionId}/visit-prep`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ target_language: targetLang || state.language }),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();

    els.prepSheet.dir = data.rtl ? "rtl" : "ltr";
    els.prepBrandName.textContent = `${els.brandTitle.textContent} — Doctor Visit Preparation Summary`;
    els.prepMeta.textContent = `Prepared ${data.generated_at} · Language: ${data.language_name} · Private (Not Saved)`;
    els.prepTierBadge.className = `risk-badge risk-${data.risk_tier}`;
    els.prepTierBadge.textContent = data.risk_tier.toUpperCase();

    els.prepProfileList.innerHTML = data.profile_summary.map((item) => `<li>${escapeHtml(item)}</li>`).join("");
    els.prepRiskHeadline.textContent = data.risk_headline;
    els.prepRiskSummary.textContent = data.risk_summary;
    els.prepScreeningList.innerHTML = data.screening_notes.map((item) => `<li>${escapeHtml(item)}</li>`).join("");
    els.prepQuestionsList.innerHTML = data.questions_for_doctor.map((q) => `<li>${escapeHtml(q)}</li>`).join("");
    els.prepDisclaimer.textContent = data.disclaimer;
  } catch {
    els.prepMeta.textContent = "Unable to generate summary right now. Please try again.";
  } finally {
    els.prepRefreshBtn.disabled = false;
  }
}

els.visitPrepBtn.addEventListener("click", () => {
  els.prepLanguageSelect.value = state.language;
  els.visitPrepModal.classList.remove("hidden");
  loadVisitPrep(state.language);
});
els.visitPrepClose.addEventListener("click", () => {
  els.visitPrepModal.classList.add("hidden");
});
els.visitPrepModal.addEventListener("click", (e) => {
  if (e.target === els.visitPrepModal) els.visitPrepModal.classList.add("hidden");
});
els.prepRefreshBtn.addEventListener("click", () => {
  loadVisitPrep(els.prepLanguageSelect.value);
});
els.prepPrintBtn.addEventListener("click", () => {
  window.print();
});

// ---- Screening Calendar (.ics) Export ----
els.calendarExportBtn.addEventListener("click", () => {
  if (!state.sessionId) return;
  window.location.href = `/api/sessions/${state.sessionId}/screening-calendar.ics`;
});

// ---- Voice Input (Web Speech API) ----
const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
let recognition = null;

if (!SpeechRec) {
  els.micBtn.classList.add("hidden");
} else {
  els.micBtn.addEventListener("click", () => {
    if (state.listening && recognition) {
      recognition.stop();
      return;
    }
    stopSpeaking();
    recognition = new SpeechRec();
    recognition.lang = SPEECH_LOCALES[state.language] || "en-US";
    recognition.interimResults = true;
    recognition.continuous = false;

    recognition.onstart = () => {
      state.listening = true;
      els.micBtn.classList.add("listening");
      els.micBtn.textContent = "⏹";
      els.micBtn.title = "Listening… click to stop";
    };

    recognition.onresult = (event) => {
      let transcript = "";
      for (let i = 0; i < event.results.length; i++) {
        transcript += event.results[i][0].transcript;
      }
      els.chatInput.value = transcript.trim();
    };

    recognition.onerror = () => {
      state.listening = false;
      els.micBtn.classList.remove("listening");
      els.micBtn.textContent = "🎙️";
      els.micBtn.title = "Speak your message";
    };

    recognition.onend = () => {
      state.listening = false;
      els.micBtn.classList.remove("listening");
      els.micBtn.textContent = "🎙️";
      els.micBtn.title = "Speak your message";
      els.chatInput.focus();
    };

    recognition.start();
  });
}

// ---- Upload Lab / Scan Report Modal ----
function openReportModal() {
  els.reportError.classList.add("hidden");
  els.reportModal.classList.remove("hidden");
}

els.uploadReportBtn.addEventListener("click", openReportModal);
els.uploadReportCardBtn.addEventListener("click", openReportModal);
els.reportModalClose.addEventListener("click", () => els.reportModal.classList.add("hidden"));
els.reportModal.addEventListener("click", (e) => {
  if (e.target === els.reportModal) els.reportModal.classList.add("hidden");
});

els.reportForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  if (!state.sessionId || state.busy) return;
  const file = els.reportFileInput.files && els.reportFileInput.files[0];
  if (!file) return;

  els.reportError.classList.add("hidden");
  els.reportSubmitBtn.disabled = true;
  els.reportSubmitBtn.textContent = "Analyzing in memory…";

  const formData = new FormData();
  formData.append("file", file);
  formData.append("report_type", els.reportTypeSelect.value);
  formData.append("notes", els.reportNotesInput.value.trim());
  formData.append("language", state.language);

  try {
    const res = await fetch(`/api/sessions/${state.sessionId}/analyze-report`, {
      method: "POST",
      body: formData,
    });
    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.detail || `Upload failed (${res.status})`);
    }
    els.reportModal.classList.add("hidden");
    const notePreview = els.reportNotesInput.value.trim();
    appendMessage(
      "user",
      `📎 Uploaded **${file.name}**${notePreview ? ` — "${notePreview}"` : ""}`
    );
    appendMessage("assistant", data.explanation, false, {
      type: data.report_type,
      title: file.name,
      notes: data.explanation,
    });
    els.reportForm.reset();
  } catch (err) {
    els.reportError.textContent = err.message || "Could not analyze file. Please upload a PDF or image under 10 MB.";
    els.reportError.classList.remove("hidden");
  } finally {
    els.reportSubmitBtn.disabled = false;
    els.reportSubmitBtn.textContent = "Explain in Plain Language";
  }
});

// ---- Leading Cancer Hospitals Directory ----
let activeHospitalRegion = "uk";

async function loadHospitals() {
  if (!els.hospitalsList) return;
  const q = (els.hospitalSearch ? els.hospitalSearch.value : "").trim();
  const params = new URLSearchParams();
  if (q) {
    params.set("q", q);
  } else if (activeHospitalRegion) {
    params.set("region", activeHospitalRegion);
  }

  try {
    const res = await fetch(`/api/hospitals?${params.toString()}`);
    const hospitals = await res.json();
    els.hospitalsList.innerHTML = "";
    if (!hospitals.length) {
      els.hospitalsList.innerHTML = '<p class="card-caption">No matching hospitals found.</p>';
      return;
    }
    hospitals.forEach((h) => {
      const a = document.createElement("a");
      a.className = "article-item";
      a.href = h.url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.innerHTML = `
        <div class="article-source">${escapeHtml(h.city)}, ${escapeHtml(h.country)}</div>
        <div class="article-title">${escapeHtml(h.name)} ↗</div>
        <div class="article-summary">${escapeHtml(h.focus)}</div>
      `;
      els.hospitalsList.appendChild(a);
    });
  } catch {
    els.hospitalsList.innerHTML = "";
  }
}

els.regionTabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    activeHospitalRegion = tab.dataset.region || "uk";
    els.regionTabs.forEach((t) => t.classList.toggle("active", t === tab));
    if (els.hospitalSearch) els.hospitalSearch.value = "";
    loadHospitals();
  });
});

if (els.hospitalSearch) {
  els.hospitalSearch.addEventListener("input", () => loadHospitals());
}

// Initialize on load
(async function init() {
  initClinicBrandingFromUrl();
  if (window.ChatViviaJournal) {
    window.ChatViviaJournal.init((promptText) => sendMessage(promptText));
  }
  loadHospitals();
  await loadLanguages();
  await startSession(true);
})();
