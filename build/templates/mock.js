// Mock exam: variant tabs, MCQ marking, self-marking total, countdown timer.
const tabs = [...document.querySelectorAll(".tab")], variants = [...document.querySelectorAll(".variant")];
function pick(v) {
  tabs.forEach(t => t.setAttribute("aria-selected", t.dataset.v === v));
  variants.forEach(s => s.hidden = s.dataset.v !== v);
  store.set("mock-variant", v);
}
tabs.forEach(t => t.onclick = () => pick(t.dataset.v));
pick(store.get("mock-variant", tabs[0].dataset.v));

variants.forEach(sec => {
  let mcq = null;
  const total = () => {
    const self = [...sec.querySelectorAll(".selfmark")].reduce((s, x) => s + Math.min(+x.max, Math.max(0, +x.value || 0)), 0);
    const all = +sec.dataset.total;
    const got = (mcq ?? 0) + self;
    sec.querySelector(".total").textContent = mcq === null
      ? `Mark the multiple choice first. Written so far: ${self}`
      : `${got} / ${all} = ${(100 * got / all).toFixed(1)}%`;
    return 100 * got / all;
  };
  sec.querySelector(".grade").onclick = () => {
    mcq = 0;
    sec.querySelectorAll(".mcq > li").forEach(li => {
      const ans = li.dataset.ans, chosen = li.querySelector("input:checked");
      li.querySelectorAll("label").forEach(l => l.classList.remove("right", "wrong"));
      li.querySelector(`input[value="${ans}"]`).parentElement.classList.add("right");
      if (chosen && chosen.value === ans) mcq++;
      else if (chosen) chosen.parentElement.classList.add("wrong");
      li.querySelector(".why").hidden = false;
    });
    sec.querySelector(".mcqscore").textContent = `${mcq} / 15`;
    total();
  };
  sec.querySelectorAll(".selfmark").forEach(x => x.oninput = total);
  sec.querySelector(".tocalc").onclick = () => {
    const c = document.querySelector(".calc");
    if (mcq === null) { alert("Mark the multiple choice first."); return; }
    c.setFinal(total().toFixed(1));
  };
});

// Timer
let left = null, tick = null;
const clock = document.getElementById("clock"), mins = document.getElementById("mins"), start = document.getElementById("tstart");
const fmt = s => `${Math.floor(s / 3600)}:${String(Math.floor(s / 60) % 60).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
const reset = () => { clearInterval(tick); tick = null; left = Math.max(1, +mins.value || 120) * 60; clock.textContent = fmt(left); clock.classList.remove("low"); start.textContent = "Start timer"; };
start.onclick = () => {
  if (tick) { clearInterval(tick); tick = null; start.textContent = "Resume"; return; }
  if (left === null) reset();
  start.textContent = "Pause";
  tick = setInterval(() => {
    left--; clock.textContent = fmt(Math.max(0, left)); clock.classList.toggle("low", left <= 600);
    if (left <= 0) { clearInterval(tick); tick = null; start.textContent = "Start timer"; alert("Time is up."); }
  }, 1000);
};
document.getElementById("treset").onclick = reset;
mins.onchange = reset;
reset();
