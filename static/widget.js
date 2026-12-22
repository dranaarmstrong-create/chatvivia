/**
 * ChatVivia 1-Line Floating Clinic Chat Widget
 * Usage:
 *   <script src="https://chatvivia.com/static/widget.js"
 *           data-clinic="Your Clinic Name"
 *           data-color="#8e3b63"
 *           data-book="https://yourclinic.com/book"></script>
 */
(function () {
  if (window.__chatViviaWidgetLoaded) return;
  window.__chatViviaWidgetLoaded = true;

  var scriptEl =
    document.currentScript ||
    document.querySelector('script[src*="widget.js"]');

  var origin = "https://chatvivia.com";
  if (scriptEl && scriptEl.src) {
    try {
      origin = new URL(scriptEl.src).origin;
    } catch (_) {}
  }

  var clinic = (scriptEl && scriptEl.getAttribute("data-clinic")) || "";
  var color = (scriptEl && scriptEl.getAttribute("data-color")) || "#8e3b63";
  if (!/^#[0-9a-fA-F]{6}$/.test(color)) color = "#8e3b63";
  var bookUrl = (scriptEl && scriptEl.getAttribute("data-book")) || "";
  var ctaLabel = (scriptEl && scriptEl.getAttribute("data-cta")) || "";
  var position =
    (scriptEl && scriptEl.getAttribute("data-position")) === "left"
      ? "left"
      : "right";
  var label =
    (scriptEl && scriptEl.getAttribute("data-label")) ||
    (clinic ? clinic + " Assistant" : "ChatVivia");

  var params = new URLSearchParams();
  params.set("embed", "1");
  if (clinic) params.set("clinic", clinic);
  if (color !== "#8e3b63") params.set("color", color);
  if (bookUrl) params.set("book", bookUrl);
  if (ctaLabel) params.set("cta", ctaLabel);

  var iframeSrc = origin + "/?" + params.toString();

  // Inject isolated styles
  var style = document.createElement("style");
  style.textContent = [
    ".cv-launcher{position:fixed;bottom:22px;" +
      position +
      ":22px;z-index:2147483000;display:flex;align-items:center;gap:10px;background:" +
      color +
      ";color:#fff;border:none;border-radius:999px;padding:12px 18px;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;font-size:14px;font-weight:600;cursor:pointer;box-shadow:0 10px 28px rgba(20,10,18,0.24);transition:transform .15s ease,box-shadow .15s ease;}",
    ".cv-launcher:hover{transform:translateY(-2px);box-shadow:0 14px 32px rgba(20,10,18,0.3);}",
    ".cv-launcher-heart{font-size:17px;line-height:1;}",
    ".cv-drawer{position:fixed;bottom:84px;" +
      position +
      ":22px;z-index:2147483001;width:420px;max-width:calc(100vw - 24px);height:660px;max-height:calc(100vh - 110px);background:#fff;border-radius:18px;box-shadow:0 22px 60px rgba(20,10,18,0.28);border:1px solid #eadce3;overflow:hidden;display:none;flex-direction:column;}",
    ".cv-drawer.cv-open{display:flex;}",
    ".cv-drawer-bar{display:flex;align-items:center;justify-content:space-between;padding:10px 14px;background:" +
      color +
      ";color:#fff;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;font-size:13px;font-weight:600;}",
    ".cv-close{background:rgba(255,255,255,0.2);color:#fff;border:none;border-radius:8px;width:28px;height:28px;cursor:pointer;font-size:14px;line-height:1;}",
    ".cv-close:hover{background:rgba(255,255,255,0.32);}",
    ".cv-iframe{flex:1;width:100%;border:none;background:#fbf8f9;}",
    "@media(max-width:520px){.cv-drawer{bottom:0;left:0;right:0;width:100vw;max-width:100vw;height:90vh;max-height:90vh;border-radius:16px 16px 0 0;}}",
  ].join("");
  document.head.appendChild(style);

  // Build drawer + iframe (lazy-loaded on first open)
  var drawer = document.createElement("div");
  drawer.className = "cv-drawer";
  drawer.setAttribute("role", "dialog");
  drawer.setAttribute("aria-label", label);

  var bar = document.createElement("div");
  bar.className = "cv-drawer-bar";
  var titleSpan = document.createElement("span");
  titleSpan.textContent = "♡ " + label;
  var closeBtn = document.createElement("button");
  closeBtn.type = "button";
  closeBtn.className = "cv-close";
  closeBtn.setAttribute("aria-label", "Close chat");
  closeBtn.textContent = "✕";
  bar.appendChild(titleSpan);
  bar.appendChild(closeBtn);

  var iframe = document.createElement("iframe");
  iframe.className = "cv-iframe";
  iframe.setAttribute("title", label);
  iframe.setAttribute("allow", "microphone");
  var loaded = false;

  drawer.appendChild(bar);
  drawer.appendChild(iframe);

  // Floating launcher button
  var launcher = document.createElement("button");
  launcher.type = "button";
  launcher.className = "cv-launcher";
  launcher.setAttribute("aria-label", "Open " + label);
  launcher.innerHTML =
    '<span class="cv-launcher-heart" aria-hidden="true">♡</span><span></span>';
  launcher.querySelector("span:last-child").textContent = label;

  function toggleDrawer(forceOpen) {
    var shouldOpen =
      typeof forceOpen === "boolean"
        ? forceOpen
        : !drawer.classList.contains("cv-open");
    if (shouldOpen && !loaded) {
      iframe.src = iframeSrc;
      loaded = true;
    }
    drawer.classList.toggle("cv-open", shouldOpen);
  }

  launcher.addEventListener("click", function () {
    toggleDrawer();
  });
  closeBtn.addEventListener("click", function () {
    toggleDrawer(false);
  });

  document.body.appendChild(drawer);
  document.body.appendChild(launcher);
})();
