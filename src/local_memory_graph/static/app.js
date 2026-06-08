const state = {
  notes: [],
  graph: { nodes: [], edges: [] },
  positions: new Map(),
};

const notesEl = document.querySelector("#notes");
const searchEl = document.querySelector("#search");
const formEl = document.querySelector("#note-form");
const canvas = document.querySelector("#graph");
const ctx = canvas.getContext("2d");

async function requestJson(url, options) {
  const response = await fetch(url, options);
  if (!response.ok) {
    throw new Error(await response.text());
  }
  return response.json();
}

async function loadNotes(query = "") {
  const url = query.trim() ? `/api/search?q=${encodeURIComponent(query.trim())}` : "/api/notes";
  state.notes = await requestJson(url);
  renderNotes();
}

async function loadGraph() {
  state.graph = await requestJson("/api/graph");
  document.querySelector("#graph-count").textContent = `${state.graph.edges.length} links`;
  drawGraph();
}

function renderNotes() {
  if (!state.notes.length) {
    notesEl.innerHTML = '<div class="empty">No notes yet.</div>';
    return;
  }

  notesEl.innerHTML = state.notes.map((note) => `
    <article class="note">
      <h3>${escapeHtml(note.title)}</h3>
      <p>${escapeHtml(shorten(note.body, 360))}</p>
      <div class="tags">
        ${note.keywords.map((keyword) => `<span class="tag">${escapeHtml(keyword)}</span>`).join("")}
      </div>
    </article>
  `).join("");
}

function drawGraph() {
  const rect = canvas.getBoundingClientRect();
  const scale = window.devicePixelRatio || 1;
  canvas.width = Math.floor(rect.width * scale);
  canvas.height = Math.floor(rect.height * scale);
  ctx.setTransform(scale, 0, 0, scale, 0, 0);
  ctx.clearRect(0, 0, rect.width, rect.height);

  const nodes = state.graph.nodes;
  if (!nodes.length) {
    drawEmptyGraph(rect.width, rect.height);
    return;
  }

  const centerX = rect.width / 2;
  const centerY = rect.height / 2;
  const radius = Math.max(90, Math.min(rect.width, rect.height) * 0.34);

  nodes.forEach((node, index) => {
    const angle = (Math.PI * 2 * index) / nodes.length - Math.PI / 2;
    state.positions.set(node.id, {
      x: centerX + Math.cos(angle) * radius,
      y: centerY + Math.sin(angle) * radius,
    });
  });

  state.graph.edges.forEach((edge) => drawEdge(edge));
  nodes.forEach((node) => drawNode(node));
}

function drawEdge(edge) {
  const from = state.positions.get(edge.source);
  const to = state.positions.get(edge.target);
  if (!from || !to) return;

  ctx.beginPath();
  ctx.moveTo(from.x, from.y);
  ctx.lineTo(to.x, to.y);
  ctx.strokeStyle = `rgba(31, 122, 100, ${Math.min(0.85, 0.18 + edge.weight)})`;
  ctx.lineWidth = 1 + edge.weight * 5;
  ctx.stroke();
}

function drawNode(node) {
  const position = state.positions.get(node.id);
  const size = 18 + Math.min(node.keywords.length, 8) * 1.5;

  ctx.beginPath();
  ctx.arc(position.x, position.y, size, 0, Math.PI * 2);
  ctx.fillStyle = "#ffffff";
  ctx.fill();
  ctx.lineWidth = 2;
  ctx.strokeStyle = "#1f7a64";
  ctx.stroke();

  ctx.fillStyle = "#1c2430";
  ctx.font = "600 13px Inter, sans-serif";
  ctx.textAlign = "center";
  ctx.fillText(shorten(node.title, 22), position.x, position.y + size + 18);
}

function drawEmptyGraph(width, height) {
  ctx.fillStyle = "#657184";
  ctx.font = "15px Inter, sans-serif";
  ctx.textAlign = "center";
  ctx.fillText("Add a few notes to reveal idea links.", width / 2, height / 2);
}

function shorten(text, max) {
  return text.length > max ? `${text.slice(0, max - 1)}...` : text;
}

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, (char) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#039;",
  })[char]);
}

formEl.addEventListener("submit", async (event) => {
  event.preventDefault();
  const form = new FormData(formEl);
  await requestJson("/api/notes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      title: form.get("title"),
      body: form.get("body"),
    }),
  });
  formEl.reset();
  await refresh();
});

searchEl.addEventListener("input", () => {
  window.clearTimeout(searchEl.timer);
  searchEl.timer = window.setTimeout(() => loadNotes(searchEl.value), 160);
});

document.querySelector("#refresh").addEventListener("click", refresh);
window.addEventListener("resize", drawGraph);

async function refresh() {
  await Promise.all([loadNotes(searchEl.value), loadGraph()]);
}

refresh();
