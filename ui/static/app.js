
// const queryInput = document.getElementById("queryInput");
// const geminiKey = document.getElementById("geminiKey");
// const serpapiKey = document.getElementById("serpapiKey");
// const chatList = document.getElementById("chatList");

// const panels = {
//   answer: document.getElementById("answer"),
//   sources: document.getElementById("sources"),
//   inspector: document.getElementById("inspector"),
//   confidence: document.getElementById("confidence")
// };

// const tabs = document.querySelectorAll(".tab");

// /* ===============================
//    API KEY STORAGE
// =============================== */
// function saveKeys() {
//   if (!geminiKey.value || !serpapiKey.value) {
//     alert("Please enter both Gemini & SerpAPI keys");
//     return;
//   }
//   localStorage.setItem("gemini", geminiKey.value.trim());
//   localStorage.setItem("serpapi", serpapiKey.value.trim());
//   alert("✅ API keys saved");
// }

// window.onload = () => {
//   geminiKey.value = localStorage.getItem("gemini") || "";
//   serpapiKey.value = localStorage.getItem("serpapi") || "";
//   activateTab("answer");
// };

// /* ===============================
//    TAB HANDLING
// =============================== */
// function activateTab(tabName) {
//   tabs.forEach(t => t.classList.remove("active"));
//   Object.values(panels).forEach(p => (p.style.display = "none"));

//   const tab = document.querySelector(`.tab[data-tab="${tabName}"]`);
//   const panel = panels[tabName];
//   if (!tab || !panel) return;

//   tab.classList.add("active");
//   panel.style.display = "block";
// }

// tabs.forEach(tab => {
//   tab.addEventListener("click", () => activateTab(tab.dataset.tab));
// });

// /* ===============================
//    HELPERS
// =============================== */
// function clearPanels() {
//   Object.values(panels).forEach(p => (p.innerHTML = ""));
// }

// function addHistory(query) {
//   const li = document.createElement("li");
//   li.innerText = query;
//   li.onclick = () => {
//     queryInput.value = query;
//     sendQuery();
//   };
//   chatList.prepend(li);
// }

// /* ===============================
//    LOADER
// =============================== */
// function showLoader() {
//   panels.answer.innerHTML = `
//     <div class="process-box" id="loaderBox">
//       <h3>🔎 Analyzing company intelligence</h3>
//       <div class="process-status">
//         <span class="spinner"></span>
//         <span>Running agent pipeline...</span>
//       </div>
//     </div>
//   `;
//   activateTab("answer");
// }

// /* ===============================
//    MAIN QUERY HANDLER
// =============================== */
// async function sendQuery() {
//   const query = queryInput.value.trim();
//   if (!query) return;

//   if (!localStorage.getItem("gemini") || !localStorage.getItem("serpapi")) {
//     panels.answer.innerHTML =
//       "<p style='color:red'>❌ Please save both API keys first.</p>";
//     activateTab("answer");
//     return;
//   }

//   queryInput.value = "";
//   clearPanels();
//   showLoader();
//   addHistory(query);

//   try {
//     const res = await fetch("/api/chat", {
//       method: "POST",
//       headers: { "Content-Type": "application/json" },
//       body: JSON.stringify({
//         query,
//         serpapi_key: localStorage.getItem("serpapi"),
//         gemini_api_key: localStorage.getItem("gemini")
//       })
//     });

//     const data = await res.json();
//     if (!res.ok) throw new Error(data.detail || "Backend error");

//     renderResponse(data);

//   } catch (err) {
//     panels.answer.innerHTML = `<p style="color:red">❌ ${err.message}</p>`;
//     activateTab("answer");
//   }
// }

// /* ===============================
//    RESPONSE RENDERING
// =============================== */

// function renderResponse(response) {
//   document.getElementById("loaderBox")?.remove();

//   const { answer, sources, inspector, confidence } = response;

//   if (!inspector || !inspector.decision) {
//     panels.answer.innerHTML = "<p style='color:red'>Invalid response</p>";
//     return;
//   }

//   const decision = inspector.decision;

//   /* ---------- ANSWER ---------- */
//   panels.answer.innerHTML = `
//     <h2>${decision.company}</h2>
//     <div class="intent-chip">Intent: ${decision.intent}</div>
//     <p><b>Tools used:</b> ${(decision.tools || []).join(", ")}</p>
//     <div class="answer-text">
//       ${markdownToHtml(answer)}
//     </div>
//   `;

//   /* ---------- SOURCES (✅ FIXED) ---------- */
//   renderSources(sources || []);

//   /* ---------- INSPECTOR ---------- */
//   panels.inspector.innerHTML = `
//     <pre>${JSON.stringify(inspector, null, 2)}</pre>
//   `;

//   /* ---------- CONFIDENCE ---------- */
//   renderConfidence(confidence);

//   activateTab("answer");
// }

// /* ===============================
//    SOURCES TAB (STRUCTURED)
// =============================== */
// function renderSources(sources) {
//   panels.sources.innerHTML = "";

//   if (!sources.length) {
//     panels.sources.innerHTML = "<i>No sources available.</i>";
//     return;
//   }

//   const grouped = {};

//   sources.forEach(s => {
//     if (!grouped[s.tool]) grouped[s.tool] = [];
//     grouped[s.tool].push(s);
//   });

//   Object.entries(grouped).forEach(([tool, items]) => {
//     panels.sources.innerHTML += `
//       <h3 style="margin-top:20px">🔹 ${tool.toUpperCase()}</h3>
//     `;

//     items.forEach(item => {
//       panels.sources.innerHTML += `
//         <div class="card">
//           <b>${item.title || "Untitled"}</b>
//           <p>${item.snippet || ""}</p>
//           <a href="${item.link}" target="_blank">${item.link}</a>
//         </div>
//       `;
//     });
//   });
// }

// /* ===============================
//    CONFIDENCE TAB
// =============================== */
// function renderConfidence(confidence) {
//   panels.confidence.innerHTML = "";

//   if (!confidence) {
//     panels.confidence.innerHTML = "<i>No confidence available.</i>";
//     return;
//   }

//   panels.confidence.innerHTML = `
//     <h3>Confidence Score</h3>
//     <div class="confidence-score">${confidence.score}/100</div>
//     <ul>
//       ${Object.entries(confidence.breakdown || {})
//         .map(([k, v]) => `<li><b>${k}</b>: ${v}</li>`)
//         .join("")}
//     </ul>
//     <p><i>${confidence.explanation || ""}</i></p>
//   `;
// }

// /* ===============================
//    MARKDOWN → HTML
// =============================== */
// function markdownToHtml(text) {
//   if (!text) return "";

//   return text
//     .replace(/^### (.*$)/gim, "<h3>$1</h3>")
//     .replace(/^## (.*$)/gim, "<h2>$1</h2>")
//     .replace(/^# (.*$)/gim, "<h1>$1</h1>")
//     .replace(/\*\*(.*?)\*\*/gim, "<b>$1</b>")
//     .replace(/\*(.*?)\*/gim, "<i>$1</i>")
//     .replace(/^- (.*$)/gim, "<li>$1</li>")
//     .replace(/(<li>.*<\/li>)/gims, "<ul>$1</ul>")
//     .replace(/\n/g, "<br>");
// }
/* ======================================================
   DOM ELEMENTS
====================================================== */
const queryInput = document.getElementById("queryInput");
const geminiKey = document.getElementById("geminiKey");
const serpapiKey = document.getElementById("serpapiKey");
const chatList = document.getElementById("chatList");

const panels = {
  answer: document.getElementById("answer"),
  sources: document.getElementById("sources"),
  inspector: document.getElementById("inspector"),
  confidence: document.getElementById("confidence")
};

const tabs = document.querySelectorAll(".tab");

/* ======================================================
   API KEY STORAGE
====================================================== */
function saveKeys() {
  if (!geminiKey.value || !serpapiKey.value) {
    alert("Please enter both Gemini & SerpAPI keys");
    return;
  }
  localStorage.setItem("gemini", geminiKey.value.trim());
  localStorage.setItem("serpapi", serpapiKey.value.trim());
  alert("✅ API keys saved");
}

window.onload = () => {
  geminiKey.value = localStorage.getItem("gemini") || "";
  serpapiKey.value = localStorage.getItem("serpapi") || "";
  activateTab("answer");
};

/* ======================================================
   TAB HANDLING
====================================================== */
function activateTab(tabName) {
  tabs.forEach(t => t.classList.remove("active"));
  Object.values(panels).forEach(p => (p.style.display = "none"));

  const tab = document.querySelector(`.tab[data-tab="${tabName}"]`);
  const panel = panels[tabName];
  if (!tab || !panel) return;

  tab.classList.add("active");
  panel.style.display = "block";
}

tabs.forEach(tab => {
  tab.addEventListener("click", () => activateTab(tab.dataset.tab));
});

/* ======================================================
   HELPERS
====================================================== */
function clearPanels() {
  Object.values(panels).forEach(p => (p.innerHTML = ""));
}

function addHistory(query) {
  const li = document.createElement("li");
  li.innerText = query;
  li.onclick = () => {
    queryInput.value = query;
    sendQuery();
  };
  chatList.prepend(li);
}

/* ======================================================
   LOADER
====================================================== */
function showLoader() {
  panels.answer.innerHTML = `
    <div class="process-box" id="loaderBox">
      <h3>🔎 Analyzing company intelligence</h3>
      <div class="process-status">
        <span class="spinner"></span>
        <span>Running agent pipeline...</span>
      </div>
    </div>
  `;
  activateTab("answer");
}

/* ======================================================
   MAIN QUERY HANDLER
====================================================== */
async function sendQuery() {
  const query = queryInput.value.trim();
  if (!query) return;

  if (!localStorage.getItem("gemini") || !localStorage.getItem("serpapi")) {
    panels.answer.innerHTML =
      "<p style='color:red'>❌ Please save both API keys first.</p>";
    activateTab("answer");
    return;
  }

  queryInput.value = "";
  clearPanels();
  showLoader();
  addHistory(query);

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        query,
        serpapi_key: localStorage.getItem("serpapi"),
        gemini_api_key: localStorage.getItem("gemini")
      })
    });

    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Backend error");

    renderResponse(data);

  } catch (err) {
    panels.answer.innerHTML = `<p style="color:red">❌ ${err.message}</p>`;
    activateTab("answer");
  }
}

/* ======================================================
   INTENT SIGNALS (NEW)
====================================================== */
function renderIntentSignals(signals) {
  if (!signals || !signals.length) return "";

  return `
    <div class="intent-signals-box">
      <h3>🔎 Key Intent Signals</h3>
      <ul>
        ${signals.map(s => `
          <li>
            <b>${s.label}</b>
            <span class="signal-confidence">(${s.confidence})</span>
          </li>
        `).join("")}
      </ul>
    </div>
  `;
}

/* ======================================================
   RESPONSE RENDERING
====================================================== */
function renderResponse(response) {
  document.getElementById("loaderBox")?.remove();

  const {
    answer,
    sources,
    inspector,
    confidence,
    intent_signals
  } = response;

  if (!inspector || !inspector.decision) {
    panels.answer.innerHTML = "<p style='color:red'>Invalid response</p>";
    return;
  }

  const decision = inspector.decision;
  const intentSignalsHtml = renderIntentSignals(intent_signals);

  /* ---------- ANSWER TAB ---------- */
  panels.answer.innerHTML = `
    ${intentSignalsHtml}

    <h2>${decision.company}</h2>
    <div class="intent-chip">Intent: ${decision.intent}</div>
    <p><b>Tools used:</b> ${(decision.tools || []).join(", ")}</p>

    <div class="answer-text">
      ${markdownToHtml(answer)}
    </div>
  `;

  /* ---------- SOURCES TAB ---------- */
  renderSources(sources);

  /* ---------- INSPECTOR TAB ---------- */
  panels.inspector.innerHTML = `
    <pre>${JSON.stringify(inspector, null, 2)}</pre>
  `;

  /* ---------- CONFIDENCE TAB ---------- */
  renderConfidence(confidence);

  activateTab("answer");
}

// /* ======================================================
//    SOURCES TAB
// ====================================================== */
// function renderSources(sources) {
//   panels.sources.innerHTML = "";

//   if (!sources || !Object.keys(sources).length) {
//     panels.sources.innerHTML = "<i>No sources available.</i>";
//     return;
//   }

//   Object.entries(sources).forEach(([tool, payload]) => {
//     const results = payload?.results || [];
//     if (!results.length) return;

//     panels.sources.innerHTML += `
//       <h3 style="margin-top:20px">🔹 ${tool.toUpperCase()}</h3>
//     `;

//     results.forEach(item => {
//       panels.sources.innerHTML += `
//         <div class="card">
//           <b>${item.title || "Untitled"}</b>
//           <p>${item.snippet || ""}</p>
//           ${item.link ? `<a href="${item.link}" target="_blank">${item.link}</a>` : ""}
//         </div>
//       `;
//     });
//   });
// }
  function renderSources(sources) {
    panels.sources.innerHTML = "";

    // ✅ BACKEND NOW SENDS ARRAY
    if (!Array.isArray(sources) || sources.length === 0) {
      panels.sources.innerHTML = "<i>No sources available.</i>";
      return;
    }

    // 🔹 Group sources by tool
    const grouped = {};
    sources.forEach(s => {
      if (!grouped[s.tool]) grouped[s.tool] = [];
      grouped[s.tool].push(s);
    });

    Object.entries(grouped).forEach(([tool, items]) => {
      panels.sources.innerHTML += `
        <h3 style="margin-top:20px">🔹 ${tool.toUpperCase()}</h3>
      `;

      items.forEach(item => {
        panels.sources.innerHTML += `
          <div class="card">
            <b>${item.title || "Untitled"}</b>
            <p>${item.snippet || ""}</p>
            <a href="${item.link}" target="_blank">${item.link}</a>
          </div>
        `;
      });
    });
  }

/* ======================================================
   CONFIDENCE TAB
====================================================== */
function renderConfidence(confidence) {
  panels.confidence.innerHTML = "";

  if (!confidence || confidence.score == null) {
    panels.confidence.innerHTML = "<i>No confidence available.</i>";
    return;
  }

  panels.confidence.innerHTML = `
    <h3>Confidence Score</h3>
    <div class="confidence-score">${confidence.score}/100</div>
    <ul>
      ${Object.entries(confidence.breakdown || {})
        .map(([k, v]) => `<li><b>${k}</b>: ${v}</li>`)
        .join("")}
    </ul>
    <p><i>${confidence.explanation || ""}</i></p>
  `;
}

/* ======================================================
   MARKDOWN → HTML
====================================================== */
function markdownToHtml(text) {
  if (!text) return "";

  return text
    .replace(/^### (.*$)/gim, "<h3>$1</h3>")
    .replace(/^## (.*$)/gim, "<h2>$1</h2>")
    .replace(/^# (.*$)/gim, "<h1>$1</h1>")
    .replace(/\*\*(.*?)\*\*/gim, "<b>$1</b>")
    .replace(/\*(.*?)\*/gim, "<i>$1</i>")
    .replace(/^- (.*$)/gim, "<li>$1</li>")
    .replace(/(<li>.*<\/li>)/gims, "<ul>$1</ul>")
    .replace(/\n/g, "<br>");
}
