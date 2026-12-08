// Flashcards: decks, flip, shuffle, got-it / again piles saved in localStorage.
const ALL = JSON.parse(document.getElementById("data").textContent);
const POST = new Set(["l23", "l24", "l25", "l26", "l27"]);
const known = new Set(store.get("flash-known", []));
const $ = id => document.getElementById(id);
let deck = [], i = 0, back = false;

function build(shuffle = false) {
  const d = $("deck").value;
  deck = ALL.filter(c => d === "all" || (d === "post" && POST.has(c.t)) || (d === "must" && c.pri === "must") ||
    (d === "mustHigh" && (c.pri === "must" || c.pri === "high")) || c.t === d);
  if ($("missedOnly").checked) deck = deck.filter(c => !known.has(c.id));
  if (shuffle) for (let k = deck.length - 1; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [deck[k], deck[j]] = [deck[j], deck[k]]; }
  i = 0; back = false; show();
}

function show() {
  const k = deck.filter(c => known.has(c.id)).length;
  $("stats").textContent = deck.length ? `${i + 1} / ${deck.length} · got it: ${k}` : "";
  $("barfill").style.width = deck.length ? `${100 * k / deck.length}%` : "0";
  if (!deck.length) { $("meta").textContent = ""; $("face").textContent = "No cards here. Every card in this deck is marked \"got it\"."; $("hint").textContent = ""; return; }
  const c = deck[i];
  $("card").classList.toggle("back", back);
  $("meta").textContent = `${c.lec} · ${c.topic}${known.has(c.id) ? " · ✓ got it" : ""}`;
  $("face").innerHTML = back ? c.b : c.f;
  $("hint").textContent = back ? "answer" : "click to flip";
}

const move = d => { if (!deck.length) return; i = (i + d + deck.length) % deck.length; back = false; show(); };
const flip = () => { back = !back; show(); };
function mark(ok) {
  if (!deck.length) return;
  const c = deck[i];
  ok ? known.add(c.id) : known.delete(c.id);
  store.set("flash-known", [...known]);
  move(1);
}

$("card").onclick = flip; $("flip").onclick = flip;
$("prev").onclick = () => move(-1); $("next").onclick = () => move(1);
$("got").onclick = () => mark(true); $("again").onclick = () => mark(false);
$("shuffle").onclick = () => build(true);
$("reset").onclick = () => { if (confirm("Clear all got-it marks?")) { known.clear(); store.set("flash-known", []); build(); } };
$("deck").onchange = () => build(); $("missedOnly").onchange = () => build();
addEventListener("keydown", e => {
  if (e.target.tagName === "SELECT" || e.target.tagName === "INPUT") return;
  if (e.key === " ") { e.preventDefault(); flip(); }
  else if (e.key === "ArrowRight") move(1);
  else if (e.key === "ArrowLeft") move(-1);
  else if (e.key === "1") mark(false);
  else if (e.key === "2") mark(true);
});
build();
