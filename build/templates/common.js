// Shared helpers: localStorage progress and the midterm-weight rule.
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem("cmpt381:" + k)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem("cmpt381:" + k, JSON.stringify(v)); } catch {} },
};

// Mirrors weight() in build.py. target = m + (100 - m) / 2.
function midtermWeight(m, f) {
  const target = m + (100 - m) / 2;
  if (f >= target) return 0;
  if (f <= m) return 20;
  return 20 * (target - f) / (target - m);
}
console.assert(midtermWeight(50, 50) === 20 && midtermWeight(50, 75) === 0 && midtermWeight(50, 62.5) === 10, "weight rule");

function initCalc() {
  document.querySelectorAll(".calc").forEach(box => {
    const m = box.querySelector('[data-calc="m"]'), f = box.querySelector('[data-calc="f"]'), out = box.querySelector('[data-calc="out"]');
    const saved = store.get("calc", null);
    if (saved) { m.value = saved.m; f.value = saved.f; }
    const run = () => {
      const mv = +m.value, fv = +f.value;
      if (m.value === "" || f.value === "" || mv < 0 || mv > 100 || fv < 0 || fv > 100) { out.textContent = "Enter marks from 0 to 100."; return; }
      const w = midtermWeight(mv, fv), target = mv + (100 - mv) / 2;
      out.textContent = `Target ${target.toFixed(1)}% → midterm weight ${w.toFixed(1)}% (the other ${(20 - w).toFixed(1)}% moves onto the final).`;
      store.set("calc", { m: m.value, f: f.value });
    };
    m.addEventListener("input", run); f.addEventListener("input", run); run();
    box.setFinal = v => { f.value = v; run(); box.open = true; box.scrollIntoView({ behavior: "smooth", block: "center" }); };
  });
}
initCalc();
