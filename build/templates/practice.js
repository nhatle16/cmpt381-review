// Practice questions: type filter, post-midterm filter, done tracking.
const qs = [...document.querySelectorAll(".q")];
const done = new Set(store.get("practice-done", []));
const chips = [...document.querySelectorAll(".chip[data-type]")];

qs.forEach(q => {
  const box = q.querySelector(".done input");
  box.checked = done.has(box.dataset.id);
  q.classList.toggle("done-q", box.checked);
  box.addEventListener("change", () => {
    box.checked ? done.add(box.dataset.id) : done.delete(box.dataset.id);
    q.classList.toggle("done-q", box.checked);
    store.set("practice-done", [...done]);
    apply();
  });
});

function apply() {
  const on = new Set(chips.filter(b => b.classList.contains("on")).map(b => b.dataset.type));
  const post = document.getElementById("postOnly").checked, hide = document.getElementById("hideDone").checked;
  qs.forEach(q => q.classList.toggle("hidden", !on.has(q.dataset.type) || (post && q.dataset.post !== "1") || (hide && q.classList.contains("done-q"))));
  document.querySelectorAll(".qtype").forEach(s => s.classList.toggle("hidden", !s.querySelector(".q:not(.hidden)")));
  document.getElementById("progress").textContent = `${qs.filter(q => q.classList.contains("done-q")).length} / ${qs.length} done`;
}
chips.forEach(b => b.addEventListener("click", () => { b.classList.toggle("on"); b.setAttribute("aria-pressed", b.classList.contains("on")); apply(); }));
document.getElementById("postOnly").onchange = apply;
document.getElementById("hideDone").onchange = apply;
apply();
