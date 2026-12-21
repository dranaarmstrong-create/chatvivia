const state = {
  sessionId: null,
  guidedMode: true,
  busy: false,
};

const STEP_INDEX = {
  age: 1,
  family_history: 2,
  reproductive_history: 3,
  lifestyle: 4,
  symptoms: 5,
};

const els = {
  modeBadge: document.getElementById("mode-badge"),
  clearBtn: document.getElementById("clear-btn"),
  progressStrip: document.getElementById("progress-strip"),
  progressLabel: document.getElementById("progress-label"),
  progressFill: document.getElementById("progress-fill"),
  switchFreeBtn: document.getElementById("switch-free-btn"),
  chatMessages: document.getElementById("chat-messages"),
  quickReplies: document.getElementById("quick-replies"),
  chatForm: document.getElementById("chat-form"),
  chatInput: document.getElementById("chat-input"),
  sendBtn: document.getElementById("send-btn"),
  startGuidedBtn: document.getElementById("start-guided-btn"),
  startFreeBtn: document.getElementById("start-free-btn"),
  riskBadge: document.getElementById("risk-badge"),
  riskHeadline: document.getElementById("risk-headline"),
  riskSummary: document.getElementById("risk-summary"),
  riskIndicatorsWrap: document.getElementById("risk-indicators-wrap"),
  riskIndicators: document.getElementById("risk-indicators"),
  riskScreeningWrap: document.getElementById("risk-screening-wrap"),
  riskScreening: document.getElementById("risk-screening"),
  articlesList: document.getElementById("articles-list"),
};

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

function appendMessage(role, content, isTyping = false) {
  const div = document.createElement("div");
  div.className = `message ${role}${isTyping ? " typing-indicator" : ""}`;
  div.innerHTML = isTyping ? escapeHtml(content) : formatMessageHtml(content);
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
  els.progressStrip.classList.remove("hidden");
  els.progressLabel.textContent = `Awareness Check · Step ${idx} of 5`;
  els.progressFill.style.width = `${idx * 20}%`;
}

function updateRiskCard(risk) {
  if (!risk) {
    els.riskBadge.className = "risk-badge risk-pending";
    els.riskBadge.textContent = "Pending";
    els.riskHeadline.textContent = "Complete the check or share symptoms";
    els.riskSummary.textContent =
      "As you share age, history, or symptoms, personalized non-diagnostic awareness signals and screening reminders will appear here.";
    els.riskIndicatorsWrap.classList.add("hidden");
    els.riskScreeningWrap.classList.add("hidden");
    return;
  }

  const tier = risk.tier || "low";
  els.riskBadge.className = `risk-badge risk-${tier}`;
  els.riskBadge.textContent = `${tier} awareness`;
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

function setModeBadge(mode) {
  if (mode === "gemini") {
    els.modeBadge.textContent = "✨ Gemini AI Active";
  } else {
    els.modeBadge.textContent = "🧪 Local Demo Mode";
    els.modeBadge.title = "Add GEMINI_API_KEY in .env to enable live Gemini responses";
  }
}

function setBusy(isBusy) {
  state.busy = isBusy;
  els.sendBtn.disabled = isBusy;
  els.chatInput.disabled = isBusy;
}

async function startSession(guidedMode = true) {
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
      body: JSON.stringify({ guided_mode: guidedMode }),
    });
    const data = await res.json();
    state.sessionId = data.session_id;
    setModeBadge(data.mode);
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
  const typingEl = appendMessage("assistant", "Thinking…", true);
  setBusy(true);

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ session_id: state.sessionId, message: clean }),
    });
    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`);
    }
    const data = await res.json();
    typingEl.remove();
    setModeBadge(data.mode);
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

els.clearBtn.addEventListener("click", () => startSession(state.guidedMode));
els.startGuidedBtn.addEventListener("click", () => startSession(true));
els.startFreeBtn.addEventListener("click", () => startSession(false));
els.switchFreeBtn.addEventListener("click", () => startSession(false));

// Initialize on load
startSession(true);
