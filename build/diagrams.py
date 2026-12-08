"""SVG diagrams for the study guide (white background so they read in light and dark themes)."""
import math
from html import escape

INK, MUTED, ACCENT, RED = "#1e293b", "#64748b", "#2563eb", "#dc2626"


def _svg(name, w, h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}" '
        f'font-family="system-ui,-apple-system,Segoe UI,Helvetica,Arial,sans-serif" font-size="13" fill="{INK}">'
        f'<title>{escape(title)}</title><defs><marker id="ah-{name}" viewBox="0 0 10 10" refX="9" refY="5" '
        f'markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>'
        f'<rect width="{w}" height="{h}" rx="12" fill="#ffffff"/>{body}</svg>'
    ).replace("MARK", f"url(#ah-{name})")


def _text(x, y, s, size=13, weight="normal", fill=INK, anchor="middle", bg=False):
    lines = s.split("\n")
    out = ""
    if bg:
        w = max(len(l) for l in lines) * size * 0.56 + 8
        h = len(lines) * (size + 3) + 4
        out += f'<rect x="{x - w / 2 if anchor == "middle" else x - 4:.1f}" y="{y - size - 1:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="#ffffff" opacity="0.92"/>'
    for i, l in enumerate(lines):
        out += (f'<text x="{x:.1f}" y="{y + i * (size + 3):.1f}" font-size="{size}" font-weight="{weight}" '
                f'fill="{fill}" text-anchor="{anchor}">{escape(l)}</text>')
    return out


class Diagram:
    def __init__(self):
        self.nodes, self.parts = {}, []

    def node(self, key, x, y, label, w=130, h=46, fill="#eff6ff", stroke=ACCENT, start=False):
        self.nodes[key] = (x, y, w / 2, h / 2)
        sw = 3 if start else 1.6
        self.parts.append(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        self.parts.append(_text(x, y + 5 - (label.count("\n") * 8), label, 14, "600"))

    def _exit(self, key, tx, ty):
        x, y, hw, hh = self.nodes[key]
        dx, dy = tx - x, ty - y
        t = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
        return x + dx * t, y + dy * t

    def edge(self, a, b, label, bend=0, lx=0, ly=0, dashed=False, size=12):
        ax, ay = self.nodes[a][:2]
        bx, by = self.nodes[b][:2]
        d = math.hypot(bx - ax, by - ay)
        nx, ny = -(by - ay) / d, (bx - ax) / d
        cx, cy = (ax + bx) / 2 + nx * bend, (ay + by) / 2 + ny * bend
        sx, sy = self._exit(a, cx, cy)
        ex, ey = self._exit(b, cx, cy)
        dash = ' stroke-dasharray="6 5"' if dashed else ""
        self.parts.append(f'<path d="M{sx:.1f},{sy:.1f} Q{cx:.1f},{cy:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{INK}" stroke-width="1.5"{dash} marker-end="MARK"/>')
        mx, my = 0.25 * sx + 0.5 * cx + 0.25 * ex, 0.25 * sy + 0.5 * cy + 0.25 * ey
        if label:
            self.parts.append(_text(mx + lx, my + ly, label, size, bg=True))

    def loop(self, key, label, side="top", lx=0, ly=0):
        x, y, hw, hh = self.nodes[key]
        if side == "top":
            p = f"M{x - 22},{y - hh} C{x - 40},{y - hh - 55} {x + 40},{y - hh - 55} {x + 22},{y - hh}"
            tx, ty = x, y - hh - 52
        elif side == "bottom":
            p = f"M{x - 22},{y + hh} C{x - 40},{y + hh + 55} {x + 40},{y + hh + 55} {x + 22},{y + hh}"
            tx, ty = x, y + hh + 62
        elif side == "left":
            p = f"M{x - hw},{y - 12} C{x - hw - 60},{y - 40} {x - hw - 60},{y + 40} {x - hw},{y + 12}"
            tx, ty = x - hw - 70, y + 4
        else:
            p = f"M{x + hw},{y - 12} C{x + hw + 60},{y - 40} {x + hw + 60},{y + 40} {x + hw},{y + 12}"
            tx, ty = x + hw + 70, y + 4
        self.parts.append(f'<path d="{p}" fill="none" stroke="{INK}" stroke-width="1.5" marker-end="MARK"/>')
        self.parts.append(_text(tx + lx, ty + ly, label, 12, bg=True))

    def raw(self, s):
        self.parts.append(s)

    def svg(self, name, w, h, title):
        return _svg(name, w, h, "".join(self.parts), title)


def blob():
    d = Diagram()
    d.node("R", 140, 210, "Ready", start=True)
    d.node("P", 560, 90, "Pending Create", w=150)
    d.node("M", 560, 330, "Moving")
    d.edge("R", "P", "MousePressed / on background / –", bend=0)
    d.edge("P", "R", "MouseReleased / – / create blob", bend=-70, ly=10)
    d.edge("P", "R", "MouseDragged / – / – (cancel)", bend=70, ly=-6)
    d.edge("R", "M", "MousePressed / on blob / select blob", bend=-50, ly=0)
    d.loop("M", "MouseDragged / – / move selected by dX, dY", side="bottom")
    d.edge("M", "R", "MouseReleased / – / unselect", bend=-55, ly=10)
    d.raw(_text(20, 455, "Label format: Event / Context / Side effect.  Bold border = start state.", 12, fill=MUTED, anchor="start"))
    return d.svg("blob", 860, 470, "Blob demo controller state machine")


def longpress():
    d = Diagram()
    d.node("R", 140, 210, "Ready", start=True)
    d.node("P", 560, 90, "Prepare Create", w=150)
    d.node("M", 560, 330, "Moving")
    d.edge("R", "P", "MousePressed / on background /\nsave x,y; start 500 ms timer", bend=-70, ly=-14)
    d.edge("P", "R", "MouseReleased / – / stop timer", bend=-40, ly=10)
    d.edge("P", "M", "Timer finished / – /\ncreate blob, select it", bend=0, lx=95)
    d.edge("R", "M", "MousePressed / on blob / select blob", bend=-50)
    d.loop("M", "MouseDragged / – / move selected", side="bottom")
    d.edge("M", "R", "MouseReleased / – / unselect", bend=-55, ly=10)
    d.raw(_text(20, 455, "The timer finishing is a pseudo-event created by a side effect (start timer).", 12, fill=MUTED, anchor="start"))
    return d.svg("longpress", 860, 470, "Long-press create state machine")


def copydrag():
    d = Diagram()
    d.node("R", 170, 110, "Ready", start=True)
    d.node("D", 170, 390, "Dragging")
    d.node("CR", 650, 110, "Ctrl-Ready")
    d.node("CD", 650, 390, "Ctrl-Dragging", w=140)
    d.edge("R", "D", "MousePressed /\non box /\nselect box", bend=70, lx=-30)
    d.edge("D", "R", "MouseReleased /\n– / unselect box", bend=70, lx=30)
    d.loop("D", "MouseDragged / – / move box", side="bottom")
    d.edge("R", "CR", "KeyPressed Ctrl / – / change cursor", bend=-30, ly=-4)
    d.edge("CR", "R", "KeyReleased Ctrl / – / change cursor", bend=-30, ly=8)
    d.edge("CR", "CD", "MousePressed /\non box /\ncreate ghost", bend=0, lx=60)
    d.loop("CD", "MouseDragged / – / move ghost", side="bottom")
    d.edge("CD", "R", "MouseReleased / – / paste copy at\nghost location, delete ghost", bend=0, lx=40, ly=-30)
    d.edge("D", "CD", "KeyPressed Ctrl / – / box back to origin, create ghost", bend=-30, ly=10)
    d.edge("CD", "D", "KeyReleased Ctrl / – / delete ghost, move box to cursor", bend=-30, ly=-2)
    return d.svg("copydrag", 820, 500, "Copy-drag state machine")


def mvc_imodel():
    d = Diagram()
    d.node("U", 80, 210, "User", w=100, fill="#f8fafc", stroke=MUTED)
    d.node("C", 270, 210, "Controller")
    d.node("M", 520, 90, "Model\n(the data)", h=56, fill="#f0fdf4", stroke="#16a34a")
    d.node("I", 520, 330, "iModel\n(view state)", h=56, fill="#fefce8", stroke="#ca8a04")
    d.node("V", 760, 210, "View(s)")
    d.edge("U", "C", "events", bend=0, ly=-14)
    d.edge("C", "M", "calls public API\n(addBox, moveBox)", bend=-25, lx=-30)
    d.edge("C", "I", "set selection,\ntool, viewport", bend=25, lx=-30)
    d.edge("M", "V", "notify (pub-sub)", bend=-25, ly=-6)
    d.edge("I", "V", "notify (pub-sub)", bend=25, ly=8)
    d.edge("V", "M", "reads (getBoxes)", bend=-20, dashed=True, lx=10, ly=10)
    d.edge("V", "I", "reads (getSelection)", bend=20, dashed=True, lx=10, ly=-10)
    d.raw(f'<path d="M760,{233} C760,440 80,440 80,{233}" fill="none" stroke="{INK}" stroke-width="1.5" marker-end="MARK"/>')
    d.raw(_text(420, 432, "presents (user perceives)", 12, bg=True))
    d.raw(f'<line x1="520" y1="125" x2="520" y2="295" stroke="{RED}" stroke-width="2" stroke-dasharray="4 4"/>')
    d.raw(_text(520, 215, "no Model↔iModel\ncommunication", 12, fill=RED, bg=True))
    return d.svg("mvcimodel", 860, 450, "MVC with an interaction model")


def dispatch():
    chain = ["Stage", "Scene", "VBox1", "HBox1", "VBox2", "Button3 (clicked)"]
    parts, y0, step = [], 50, 66
    for i, n in enumerate(chain):
        y = y0 + i * step
        fill = "#fee2e2" if i == len(chain) - 1 else "#eff6ff"
        stroke = RED if i == len(chain) - 1 else ACCENT
        parts.append(f'<rect x="200" y="{y - 20}" width="160" height="40" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        parts.append(_text(280, y + 5, n, 14, "600"))
        if i:
            parts.append(f'<line x1="280" y1="{y - 46}" x2="280" y2="{y - 20}" stroke="{MUTED}" stroke-width="1.5"/>')
    sib = [(3, ["Button7", "Button8"]), (4, ["Button1", "Button2", "Button6"]), (5, ["Button4", "Button5"])]
    for lvl, names in sib:
        y = y0 + lvl * step
        for j, n in enumerate(names):
            x = 430 + j * 95
            parts.append(f'<rect x="{x}" y="{y - 16}" width="84" height="32" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>')
            parts.append(_text(x + 42, y + 5, n, 12, fill=MUTED))
        parts.append(f'<line x1="280" y1="{y - 46}" x2="{430 + 42}" y2="{y - 16}" stroke="#cbd5e1" stroke-width="1"/>')
    top, bot = y0 - 10, y0 + 5 * step + 10
    parts.append(f'<line x1="120" y1="{top}" x2="120" y2="{bot}" stroke="{ACCENT}" stroke-width="3" marker-end="MARK"/>')
    parts.append(f'<line x1="160" y1="{bot}" x2="160" y2="{top}" stroke="#16a34a" stroke-width="3" marker-end="MARK"/>')
    parts.append(_text(100, 120, "1. CAPTURE\n(top-down)\nevent filters\naddEventFilter", 12, fill=ACCENT, anchor="end"))
    parts.append(_text(100, 290, "2. BUBBLE\n(bottom-up)\nevent handlers\naddEventHandler\nsetOnXxx", 12, fill="#16a34a", anchor="end"))
    parts.append(_text(20, 470, "Every node on the path can see the event twice (6 nodes → up to 12 calls). event.consume() stops it going further.", 12, fill=MUTED, anchor="start"))
    return _svg("dispatch", 760, 485, "".join(parts), "JavaFX event capture and bubbling")


def gulfs():
    p = []
    p.append(f'<rect x="30" y="80" width="140" height="120" rx="14" fill="#eff6ff" stroke="{ACCENT}" stroke-width="1.6"/>')
    p.append(_text(100, 135, "User\n(goals,\nmental model)", 14, "600"))
    p.append(f'<rect x="590" y="80" width="140" height="120" rx="14" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.6"/>')
    p.append(_text(660, 135, "System\n(state)", 14, "600"))
    p.append(f'<path d="M170,105 C300,40 460,40 590,105" fill="none" stroke="{INK}" stroke-width="2" marker-end="MARK"/>')
    p.append(_text(380, 40, "GULF OF EXECUTION", 13, "700"))
    p.append(_text(380, 62, "goal → intention → action specification → execution", 12, bg=True))
    p.append(f'<path d="M590,175 C460,240 300,240 170,175" fill="none" stroke="{INK}" stroke-width="2" marker-end="MARK"/>')
    p.append(_text(380, 228, "perception → interpretation → evaluation", 12, bg=True))
    p.append(_text(380, 252, "GULF OF EVALUATION", 13, "700"))
    p.append(_text(380, 120, "Bridge execution with affordances,\nsignifiers, constraints, natural mappings", 12, fill=ACCENT))
    p.append(_text(380, 170, "Bridge evaluation with feedback and\nvisibility of system status (H1)", 12, fill="#16a34a"))
    return _svg("gulfs", 760, 275, "".join(p), "Norman's gulfs of execution and evaluation")


def group_tree():
    p = []

    def box(x, y, label, fill="#eff6ff", stroke=ACCENT, w=46):
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        p.append(_text(x + w / 2, y + 22, label, 14, "600"))

    sel = ("#fee2e2", RED)
    p.append(_text(30, 34, "BEFORE  (Ctrl-G pressed)", 14, "700", anchor="start"))
    p.append(_text(30, 62, "model.items", 12, fill=MUTED, anchor="start"))
    for i, n in enumerate("ABCDE"):
        box(30 + i * 56, 72, n, *(sel if n in "BCD" else ()))
    p.append(_text(30, 140, "iModel.selection = [B, C, D]   (red)", 12, fill=RED, anchor="start"))
    p.append(f'<line x1="330" y1="98" x2="420" y2="98" stroke="{INK}" stroke-width="2" marker-end="MARK"/>')
    p.append(_text(375, 86, "group()", 12))
    p.append(_text(440, 34, "AFTER", 14, "700", anchor="start"))
    p.append(_text(440, 62, "model.items", 12, fill=MUTED, anchor="start"))
    box(440, 72, "A")
    box(496, 72, "Group G", *sel, w=92)
    box(598, 72, "E")
    for i, n in enumerate("BCD"):
        x = 486 + i * 40
        p.append(f'<line x1="542" y1="106" x2="{x + 17}" y2="150" stroke="{MUTED}" stroke-width="1.3"/>')
        p.append(f'<rect x="{x}" y="150" width="34" height="30" rx="7" fill="#f8fafc" stroke="#94a3b8"/>')
        p.append(_text(x + 17, 170, n, 13))
    p.append(_text(440, 210, "G.children = [B, C, D]  (same objects, moved — not copied)", 12, fill=MUTED, anchor="start"))
    p.append(_text(440, 232, "iModel.selection = [G]", 12, fill=RED, anchor="start"))
    steps = ["Model: 1 new BoxGroup G · 2 add each selected item to G · 3 remove them from items · 4 add G to items · 5 return G",
             "iModel: clear selection, then select G.      Ungroup reverses it: remove G, add its children, select the children."]
    for i, s in enumerate(steps):
        p.append(_text(30, 270 + i * 20, s, 12, anchor="start"))
    return _svg("group", 780, 305, "".join(p), "Group operation before and after")


DIAGRAMS = {
    "blob": blob(), "longpress": longpress(), "copydrag": copydrag(), "mvcimodel": mvc_imodel(),
    "dispatch": dispatch(), "gulfs": gulfs(), "group": group_tree(),
}
