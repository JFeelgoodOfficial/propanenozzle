/* ELAFLEX nozzle Q&A widget. Talks to /api/chat. No cookies, no storage; history lives only in this page view. */
(function () {
  if (window.__ggchat) return; window.__ggchat = true;
  var css = `
  .gc-btn{position:fixed;left:0;right:0;bottom:0;z-index:40;height:46px;background:var(--green-2,#083a2a);color:#fff;border:0;border-top:1px solid rgba(255,255,255,.2);border-radius:0;padding:0 18px;font:700 15px/1 "Libre Franklin",system-ui,sans-serif;cursor:pointer}
  .gc-btn:hover{background:var(--green,#0c4a36)}
  @media (min-width:1600px){.gc-btn{left:auto;right:16px;bottom:16px;border:0}}
    .gc-panel{position:fixed;right:16px;bottom:58px;z-index:41;width:min(380px,calc(100vw - 32px));height:min(540px,calc(100vh - 110px));background:var(--surface,#fff);color:var(--ink,#15191f);border:1px solid var(--line,#dcd9d2);border-radius:0;box-shadow:0 10px 30px rgba(0,0,0,.25);display:none;flex-direction:column;overflow:hidden;font:15px/1.5 "Libre Franklin",system-ui,sans-serif}
    .gc-panel.open{display:flex}
  .gc-head{background:var(--gc-head-bg,#14213a);color:var(--gc-head-ink,#f3f1ec);padding:12px 14px;display:flex;justify-content:space-between;align-items:center}
  .gc-head small{display:block;color:var(--gc-head-muted,#b7bfcc);font-size:12px}
  .gc-x{background:none;border:0;color:var(--gc-head-ink,#f3f1ec);font-size:22px;cursor:pointer;line-height:1}
  .gc-log{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px}
  .gc-m{max-width:88%;padding:9px 12px;border-radius:2px;white-space:pre-wrap;word-wrap:break-word}
  .gc-u{align-self:flex-end;background:var(--action,#0c4a36);color:#fff;border-bottom-right-radius:4px}
  .gc-a{align-self:flex-start;background:var(--chip,#eeece6);border-bottom-left-radius:4px}
  .gc-a a{color:var(--link,#0a5a40)}
  .gc-sug{display:flex;flex-wrap:wrap;gap:6px}
  .gc-sug button{border:1px solid var(--line,#dcd9d2);background:transparent;color:inherit;border-radius:999px;padding:6px 10px;font:inherit;font-size:13px;cursor:pointer}
  .gc-form{display:flex;gap:8px;padding:10px;border-top:1px solid var(--line,#dcd9d2)}
  .gc-form input{flex:1;padding:10px 12px;border:1.5px solid var(--line,#dcd9d2);border-radius:8px;background:var(--bg,#f6f5f2);color:inherit;font:inherit}
  .gc-form button{background:var(--action,#0c4a36);color:#fff;border:0;border-radius:8px;padding:0 14px;font-weight:600;cursor:pointer}
  .gc-foot{font-size:11px;color:var(--muted,#5b6370);padding:0 12px 8px}`;
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  var btn = el("button", "gc-btn", "Ask about these nozzles");
  btn.setAttribute("aria-expanded", "false");
  var panel = el("div", "gc-panel"); panel.setAttribute("role", "dialog"); panel.setAttribute("aria-label", "Questions about ELAFLEX nozzles");
  panel.innerHTML = '<div class="gc-head"><div><strong>Ask the reference desk</strong><small>Answers from the guides and articles on this site</small></div><button class="gc-x" aria-label="Close">×</button></div><div class="gc-log" aria-live="polite"></div><form class="gc-form"><input maxlength="500" placeholder="e.g. Does my 2021 bus take a GG40?" aria-label="Your question" required><button type="submit">Send</button></form><div class="gc-foot">Automated answers can be wrong. For safety-critical decisions, check the ELAFLEX manual.</div>';
  document.body.appendChild(btn); document.body.appendChild(panel);
  var log = panel.querySelector(".gc-log"), form = panel.querySelector("form"), input = form.querySelector("input");
  var history = [], busy = false, asked = 0;

  say("a", "Hi. Ask about the ELAFLEX GasGuard GG40, the ZVG 2, hose kits, the NFPA 58 K15 rule or the GG20. I answer from the documents this site cites. This site sells nothing, so I can't give prices.");
  var sug = el("div", "gc-sug");
  ["GG40 vs GG20?", "Does my vehicle have a K15 valve?", "GG40 or ZVG 2?", "What has ELAFLEX not published?"].forEach(function (q) {
    var b = el("button", "", q); b.type = "button"; b.onclick = function () { sug.remove(); lastSuggestion = q; ask(q); }; sug.appendChild(b);
  });
  log.appendChild(sug);

  btn.onclick = function () { var o = panel.classList.toggle("open"); btn.setAttribute("aria-expanded", o); if (o) { input.focus(); track("chat_open"); } };
  panel.querySelector(".gc-x").onclick = function () { panel.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); };
  log.addEventListener("click", function (e) { var a = e.target.closest("a"); if (a) track("chat_link_click", { link_url: a.getAttribute("href") }); });
  form.onsubmit = function (e) { e.preventDefault(); var q = input.value.trim(); if (q) { input.value = ""; ask(q); } };

  function ask(q) {
    if (busy) return; busy = true;
    say("u", q); history.push({ role: "user", content: q }); asked++;
    // The question text is not sent to Google; only that a question was asked, whether it was a suggested one, and its number.
    track("chat_question", { question_number: asked, suggested: q === lastSuggestion ? "yes" : "no" });
    var pending = say("a", "…");
    fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ messages: history.slice(-8), page: location.pathname }) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (d) { render(pending, d.reply); history.push({ role: "assistant", content: d.reply }); track("chat_answer", { question_number: asked }); })
      .catch(function () { track("chat_error", { question_number: asked }); render(pending, "I can't answer right now. The [guides](/guides/) cover most questions."); })
      .finally(function () { busy = false; });
  }
  function say(who, text) { var m = el("div", "gc-m gc-" + who); render(m, text); log.appendChild(m); log.scrollTop = log.scrollHeight; return m; }
  function render(node, text) {
    var safe = String(text).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
    // only allow [text](/path) or [text](https://...) links
    safe = safe.replace(/\[([^\]]{1,80})\]\(((?:\/|https:\/\/)[^\s)]{0,200})\)/g, function (_, t, u) {
      var ext = u.indexOf("https://") === 0 && u.indexOf(location.host) === -1;
      return '<a href="' + u + '"' + (ext ? ' target="_blank" rel="noopener"' : "") + ">" + t + "</a>";
    });
    node.innerHTML = safe; log.scrollTop = log.scrollHeight;
  }
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; }
  var lastSuggestion = "";
  function track(ev, p) { if (window.pnTrack) window.pnTrack(ev, p); } // defined in /assets/analytics.js
})();
