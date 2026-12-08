// Study guide: priority filter, search, expand/collapse, reviewed tracking.
const cards = [...document.querySelectorAll(".card")];
const done = new Set(store.get("guide-done", []));
const q = document.getElementById("q"), hideDone = document.getElementById("hideDone");
const chips = [...document.querySelectorAll(".chip[data-pri]")];

cards.forEach(c => {
  const box = c.querySelector(".done input");
  box.checked = done.has(box.dataset.id);
  c.classList.toggle("reviewed", box.checked);
  box.addEventListener("change", () => {
    box.checked ? done.add(box.dataset.id) : done.delete(box.dataset.id);
    c.classList.toggle("reviewed", box.checked);
    store.set("guide-done", [...done]);
    apply();
  });
});

function apply() {
  const on = new Set(chips.filter(b => b.classList.contains("on")).map(b => b.dataset.pri));
  const term = q.value.trim().toLowerCase();
  cards.forEach(c => {
    const show = on.has(c.dataset.pri) && (!term || c.textContent.toLowerCase().includes(term)) && !(hideDone.checked && c.classList.contains("reviewed"));
    c.classList.toggle("hidden", !show);
    if (term && show) c.open = true;
  });
  document.querySelectorAll(".topic").forEach(t => t.classList.toggle("hidden", !t.querySelector(".card:not(.hidden)")));
  document.querySelectorAll(".unit").forEach(u => u.classList.toggle("hidden", !u.querySelector(".topic:not(.hidden)")));
  const n = cards.filter(c => c.classList.contains("reviewed")).length;
  document.getElementById("progress").textContent = `${n} / ${cards.length} reviewed`;
}

chips.forEach(b => b.addEventListener("click", () => {
  b.classList.toggle("on"); b.setAttribute("aria-pressed", b.classList.contains("on")); apply();
}));
q.addEventListener("input", apply);
hideDone.addEventListener("change", apply);
document.getElementById("expand").onclick = () => cards.forEach(c => { if (!c.classList.contains("hidden")) c.open = true; });
document.getElementById("collapse").onclick = () => cards.forEach(c => c.open = false);
// Opening a link to a card or topic expands it.
function openHash() { const el = document.getElementById(location.hash.slice(1)); if (el && el.tagName === "DETAILS") el.open = true; }
addEventListener("hashchange", openHash); openHash();
apply();
