"""Practice questions: short answer and code."""

SHORT = [
    dict(t="l23", type="short", q=r"""
Distinguish a **mistake** from a **slip**. Give a UI example of each, and one design remedy suited to each.
""", a=r"""
- **Mistake:** conscious deliberation leads to the wrong choice. The action is intended, but the plan or understanding is wrong.
  - Example: saving a report as PDF to "edit it later", not knowing the app can't edit PDFs.
  - Remedy: a better **conceptual model**. Match the real world (H2), explain consequences ("PDFs can't be edited here; save as .docx?"), give good help (H10).
- **Slip:** the goal is right, but unconscious, automatic behaviour misfires on the way. Common in **skilled** users.
  - Example: pressing Redo instead of Undo because the buttons sit side by side.
  - Remedy: **prevent and recover**. Separate or differentiate similar controls, give rich feedback, and provide undo (H3, H5).

**Marking points:**
- correct definitions (conscious vs unconscious);
- one valid example each;
- a remedy that fits the error type.
"""),
    dict(t="l23", type="short", q=r"""
Classify each error as a **mistake**, **mode error**, **capture error**, **description error** or **loss of activation**. Justify each in one line.

a) A photo app has **Export** and **Export All** next to each other. A user exports all 2,000 photos when they meant one.
b) Every morning a user opens a fitness app and taps *Workouts → Start*. Today they wanted *Workouts → History*, but tapped Start anyway.
c) Halfway through a 6-screen settings wizard, a user can't remember what they came to change.
d) In a drawing app, a user drags on a shape to move it, but the pen tool is active, so a line is drawn.
e) A user deletes a folder believing the files are backed up to the cloud. The sync was off.
""", a=r"""
a) **Description error.** The intended and wrong controls are similar and physically adjacent.
b) **Capture error.** The frequent sequence (Workouts → Start) took over a rarer one with the same beginning.
c) **Loss of activation.** The goal was forgotten partway through a long sequence. Fix: show the path or breadcrumbs, or let the user search settings.
d) **Mode error.** They acted as if in "select" mode while the app was in "pen" mode. Fix: a highly visible mode, or spring-loaded modes.
e) **Mistake.** A deliberate action based on a wrong belief about the system's state. Fix: H1 (show the sync status), a confirmation, an undo/recycle bin.
"""),
    dict(t="l23", type="short", q=r"""
(a) What three factors combine into a **severity rating**?
(b) Give the 0–4 scale.
(c) Why does heuristic evaluation use **3–5 evaluators working independently** rather than one, or a group working together?
""", a=r"""
(a) **Frequency** (how many users, how often), **impact / size of effect** (annoyance vs blocker), **persistence** (one-time vs recurring).

(b) The scale:
- 0 = not a problem;
- 1 = cosmetic;
- 2 = minor;
- 3 = major (important to fix);
- 4 = catastrophe (imperative to fix).

(c) Different evaluators find **different problems**. One person finds about 35%; five find about 75%. Beyond 5, returns diminish.
- They work **independently** so that one evaluator's views don't bias the others and problems aren't missed through groupthink.
- Results are pooled in the **debriefing** session.
"""),
    dict(t="l23", type="short", q=r"""
Describe the **three stages** of a heuristic evaluation, and the **two passes** each evaluator makes.
""", a=r"""
1. **Briefing session:** introduce the system and example tasks, and review the heuristics.
2. **Evaluation period:** each evaluator works alone for 1–2 hours.
   - **Task-based pass:** follow the interaction flow of the example tasks, checking every heuristic at each step.
   - **Element-based pass:** inspect individual UI elements (dialogs, icons, labels) in the context of the whole system.
   - Record each problem, the heuristic(s) it breaks, and its severity.
3. **Debriefing session:** pool the findings, identify common and severe problems, prioritize them, and suggest fixes.
"""),
    dict(t="l23", type="short", q=r"""
A cloud-storage app uploads files. Depending on file size, an upload takes about **0.08 s**, **4 s** or **45 s**. For each case, what feedback should the UI give, and why? Name the heuristic.
""", a=r"""
**H1 Visibility of system status:**
- **0.08 s** (under 0.1 s): feels instant. Just show the result (the file appears in the list). Extra indicators would only flicker.
- **4 s** (1–10 s): the user's flow is interrupted, so show a **busy indicator** (spinner) on that file.
- **45 s** (over 10 s): beyond the attention limit, and users will switch tasks. Show a **progress bar** with percent or time remaining and a **Cancel** button (H3). Notify the user when it finishes.
"""),
    dict(t="l25", type="short", q=r"""
Compare **baseline + forward undo** with **backward undo** (command objects). Give two advantages of each.
""", a=r"""
**Baseline + forward:**
1. No inverses are needed. It works even for destructive actions, because replaying from the baseline recreates the state.
2. The log doubles as a **script/macro** mechanism and a full history. Checkpoints can speed it up.

**Backward (Command pattern):**
1. **Efficient:** each undo applies one inverse instead of rebuilding the whole model.
2. Each command class keeps its forward and backward logic **together**. This makes redo easy (`doIt` again) and suits stack- or list-based history.

**Downsides to mention:**
- Forward undo is slow with long logs, and every model method must log itself.
- Backward undo needs an inverse (or a Memento) for every action, and careful reference management.
"""),
    dict(t="l25", type="short", q=r"""
What is a **destructive action** in the context of undo? Explain how the **Memento** pattern handles it, and what it costs.
""", a=r"""
A **destructive action** has no computable inverse, so information is lost (convert to greyscale, blur, crop, flatten). Move(3,2) can be undone with move(−3,−2), but nothing "un-greys" an image.

**Memento:**
- Before the command runs, it **saves a snapshot of the state it will change** (the original pixels or objects).
- `undo()` restores the snapshot.
- `redo()` re-applies the action, or restores a saved "after" state.

**Cost:** memory, possibly a lot for images. Reduce it by snapshotting only the affected region or objects, or by limiting persistence (how many undo levels are kept).
"""),
    dict(t="l25", type="short", q=r"""
Explain why most undo systems **clear the redo stack** whenever the user performs a new action. Use a concrete three-action example.
""", a=r"""
**Example:**
1. Create A, create B, move A by (100, 200).
2. Undo, so the move goes on the redo stack.
3. Now **group A and B** (a new action).

If the redo stack kept "move A", redo would move A in a timeline where A is now inside a group. That history never happened together; it's the **grandfather paradox**. The command may even hold references that are no longer valid.

**Clearing the redo stack** keeps history **linear and consistent**. The alternative is a **branching history** (versioning), which is far more complex.
"""),
    dict(t="l26", type="short", q=r"""
Name the **three problems** of clipboard data transfer. For the **data format** problem, describe both solutions from lecture, and how you'd put a custom `Box` object on the system clipboard.
""", a=r"""
**Problems:**
1. **Data format:** what can both apps understand?
2. **Where to store it:** the system clipboard vs an app clipboard; how many items.
3. **What to do with the data:** no relationship, a link to the source, or a live link.

**Format solutions:**
- **Standardized types (MIME):** `text/plain`, `text/html`, `image/png`.
- **Store several formats at once**, so each destination picks the richest one it understands.

**For a Box:**
- serialize it (e.g. JSON) under a custom MIME/DataFormat such as `application/x-boxdemo`;
- **also** put a plain-text description and/or a rendered image, so other apps can still paste something useful.
"""),
    dict(t="l26", type="short", q=r"""
`g1` is a `BoxGroup` with children `[b1, b2]`. Describe what you get from (a) a reference copy, (b) a shallow copy and (c) a deep copy of `g1`. For each, what happens to `g1` when you move the copy?
""", a=r"""
**(a) Reference copy** (`g2 = g1`):
- one object, two names;
- moving g2 **is** moving g1.

**(b) Shallow copy** (new `BoxGroup`, children list copied or shared):
- a new group object, but its children are the **same** b1 and b2;
- moving the copy (which forwards to its children) **moves g1's boxes too**.

**(c) Deep copy** (`g1.duplicate()`, recursively duplicating children):
- a new group with **new** boxes b1′ and b2′;
- moving it leaves g1 unchanged.

**Only (c) is correct for copy/paste.**
"""),
    dict(t="l26", type="short", q=r"""
In an app clipboard:
(a) why does **Copy** store deep copies, rather than references to the selected objects?
(b) why does **Paste** add deep copies of the clipboard's items, rather than the items themselves?
""", a=r"""
**(a)** If the clipboard held references, **later edits to the originals** (moving, recolouring) would change what's on the clipboard. The paste would then reflect the edited state, not the state at copy time.

**(b)** If Paste added the clipboard objects themselves, **pasting twice would put the same object in the model twice**. Moving one "copy" would move the other, and deleting one would delete both. The clipboard would also then share objects with the model.

Paste copies on **every** paste, so each paste is independent and the clipboard stays reusable.
"""),
    dict(t="l27", type="short", q=r"""
(a) Contrast **event-driven** and **animation-driven** interaction.
(b) Give two situations where event-driven alone is not enough.
(c) Explain how a timer tick fits the MVC architecture.
""", a=r"""
(a) Two styles:
- **Event-driven:** user events change the model or iModel, and redraws follow. No events means no redraws.
- **Animation-driven:** a **timer tick** changes the model or iModel repeatedly, with no user input. Redraws follow each tick.

(b) Any two of:
- autonomous objects (a game enemy, a bouncing ball);
- external data sources (a stock ticker, incoming chat);
- operations that generate no events (holding a key to scroll continuously);
- rate control or smooth transitions.

(c) The tick is a **pseudo-event**. The timer's handler calls `model.tick()` (or updates the iModel), the model calls `notifySubscribers()` as usual, and the views redraw. **Nothing else in MVC changes.**
"""),
    dict(t="l27", type="short", q=r"""
Explain the **causality problem** that animation helps with. Name and briefly describe the three Disney animation principles recommended for UIs.
""", a=r"""
**Causality:**
- When the user acts, they connect their input to the visible change.
- When a change is **autonomous**, or happens **abruptly**, users are confused or **don't notice it**.

Animation helps in two ways:
- it gives the change **duration**, which makes it noticeable;
- it shows **continuity** from the before state to the after state (movement connects A to B).

**Principles:**
1. **Squash and stretch:** deform the object to convey mass, speed and impact.
2. **Anticipation:** a small preparatory movement signals the action that's coming.
3. **Slow in, slow out (easing):** accelerate at the start and decelerate at the end. It feels physical and the endpoints are easier to track.
"""),
    dict(t="l24", type="short", q=r"""
Compare the **pass-to-children** and **hierarchical** approaches to transforming groups. Which is simpler to ungroup, and why?
""", a=r"""
**Pass-to-children:**
- The group stores **no** transform.
- `move`/`rotate` are forwarded recursively to the leaves. Rotation and scaling use the group's centre as the pivot.
- **Ungroup is trivial:** the children already hold their final coordinates.

**Hierarchical:**
- The group stores its own translation, rotation and scale. The children are made **relative to the group** when it is created (`groupAdjust`).
- Transforms only change the group's fields, which is cheap. Drawing uses `gc.save` → translate/rotate → draw children → `gc.restore`.
- **Ungroup is harder:** each child must **absorb the group's transform** so it stays where it appears, still rotated. Hit testing must inverse-transform the click.

**Pass-to-children is simpler to ungroup.**
"""),
    dict(t="l12", type="short", q=r"""
A diagram editor has a canvas view and a minimap. Say whether each item belongs in the **model** or the **iModel**, and why:
1. the list of nodes and edges;
2. which nodes are selected;
3. the viewport's left/top and zoom;
4. a dashed edge following the mouse while the user creates a link;
5. the node colours;
6. the copy-drag ghost.
""", a=r"""
1. **Model:** domain data.
2. **iModel:** selection is view state, shared by both views.
3. **iModel:** viewport state. The minimap draws a rectangle for it, and the canvas uses it to convert coordinates.
4. **iModel:** a temporary object. It's validated on mouse-up and only then added to the model.
5. **Model:** a property of the domain objects (it gets saved). The *current colour tool* would be iModel.
6. **iModel:** a temporary object. Only the final copy goes into the model.

**Rule:** if it would be saved with the document, it's model. If it describes the user's current interaction, it's iModel.
"""),
    dict(t="l09", type="short", q=r"""
The scene graph is Stage → Scene → BorderPane → VBox → Button. Each node has an event **filter** and an event **handler** for `MOUSE_PRESSED`, and each prints its node name plus "F" or "H". The VBox's **filter** calls `consume()`. The user presses the Button. What is printed, in order? What changes if the consume is in the VBox's **handler** instead?
""", a=r"""
**Consume in the VBox's filter:**
- Capture runs top-down: Stage F, Scene F, BorderPane F, VBox F. That filter consumes the event.
- Output: **Stage F, Scene F, BorderPane F, VBox F**. The Button and every handler never see the event.

**Consume in the VBox's handler:**
- All filters run top-down: Stage F, Scene F, BorderPane F, VBox F, Button F.
- Then handlers run bottom-up: Button H, VBox H. That handler consumes the event.
- Output: **Stage F, Scene F, BorderPane F, VBox F, Button F, Button H, VBox H**. BorderPane H, Scene H and Stage H don't run.
"""),
    dict(t="l22", type="short", q=r"""
Define **hidden affordance**, **false affordance** and **signifier**. Give a GUI example of each.
""", a=r"""
- **Hidden affordance:** an action that is possible but not perceivable.
  - Example: swipe left on an email to delete it, or long-press an app icon for a menu. Nothing visible suggests it.
- **False affordance:** something looks like it supports an action it doesn't.
  - Example: blue underlined text that isn't a link, or a "button-looking" label that does nothing when clicked.
- **Signifier:** a cue that communicates where and how to act ("advertising about the affordance"). It can be implicit (appearance) or explicit (instructions).
  - Example: a drag grip ⋮⋮ on a list row, or the placeholder text "Search…" in a field.

**Link between them:** a hidden affordance lacks a signifier; a false affordance is a signifier with nothing behind it.
"""),
    dict(t="l20", type="short", q=r"""
Contrast **imperative** and **declarative** UI creation and updating. Why is FXML called a hybrid?
""", a=r"""
**Imperative:**
- Creation: widgets are held in variables and assembled step by step in code.
- Updating: call methods on those references (`label.setText(...)`).

**Declarative:**
- Creation: the view declares its whole structure, with no widget variables.
- Updating: **rebuild the view from state**. The toolkit detects state changes (reactivity) and redraws.

**FXML:**
- creation is **declarative** (an XML tree);
- updating is **imperative**: inject the node with `@FXML` (via `fx:id`) and call setters.
"""),
]

CODE = [
    dict(t="l25", type="code", q=r"""
`Groupable` has `rotate(double radians, Point2D pivot)`. Write a `RotateCommand` that implements `Command { void doIt(); void undo(); }` and rotates a selected item about its own centre. Make sure undo puts it back exactly, even if the item's centre would be recomputed after rotation.
""", a=r"""
```java
public class RotateCommand implements Command {
    private final BoxModel model;
    private final Groupable item;
    private final double radians;
    private final Point2D pivot;              // fixed at creation time

    public RotateCommand(BoxModel model, Groupable item, double radians) {
        this.model = model;
        this.item = item;
        this.radians = radians;
        this.pivot = item.getCentre();        // store it: the bounding-box centre can change after rotating
    }
    public void doIt() { model.rotate(item, radians, pivot); }
    public void undo() { model.rotate(item, -radians, pivot); }
}
```
**Marking points:**
- stores the model, the item and the angle;
- **inverse = −angle about the same pivot**;
- stores the pivot once (the centre of an axis-aligned bounding box can shift after rotation);
- calls the model (which notifies subscribers) rather than mutating the item directly.
"""),
    dict(t="l25", type="code", q=r"""
Write `GroupCommand` and `UngroupCommand` for the BoxDemo model, with methods `group(List<Groupable>)` → `BoxGroup`, `ungroup(Groupable)` → `List<Groupable>`, `addItem`, `removeItem`. They must survive **undo → redo → undo** without breaking later commands that refer to the group or its children.
""", a=r"""
```java
public class GroupCommand implements Command {
    private final BoxModel model;
    private final List<Groupable> members;    // copy of the selection at command time
    private BoxGroup group = null;

    public GroupCommand(BoxModel m, List<Groupable> selection) { model = m; members = new ArrayList<>(selection); }

    public void doIt() {
        if (group == null) group = model.group(members);      // first time: create the group
        else {                                                // redo: reuse the SAME group object
            members.forEach(model::removeItem);
            model.addItem(group);
        }
    }
    public void undo() {
        model.removeItem(group);
        members.forEach(model::addItem);                      // the group object keeps its children list
    }
    public BoxGroup getGroup() { return group; }
}

public class UngroupCommand implements Command {
    private final BoxModel model;
    private final Groupable group;
    private final List<Groupable> children;

    public UngroupCommand(BoxModel m, Groupable g) { model = m; group = g; children = new ArrayList<>(g.getChildren()); }

    public void doIt() { model.ungroup(group); }              // removes the group, adds its children
    public void undo() {                                      // regroup with the SAME object
        children.forEach(model::removeItem);
        model.addItem(group);
    }
}
```
**Marking points:**
- each is the inverse of the other;
- **reuses the same group and child objects** on redo and undo, so later MoveCommands still hold valid references;
- `ungroup` must not clear the group's children list, or undo can't restore it;
- the controller updates the iModel selection after `execute`/`undo`.
"""),
    dict(t="l25", type="code", q=r"""
(a) Write an `UndoManager` with `execute(Command)`, `undo()` and `redo()` using two stacks.
(b) Trace both stacks (top on the right) for: **create A, create B, move A, undo, undo, redo, delete B, undo, redo**.
""", a=r"""
**(a)**
```java
public class UndoManager {
    private final Deque<Command> undoStack = new ArrayDeque<>();
    private final Deque<Command> redoStack = new ArrayDeque<>();
    public void execute(Command c) { c.doIt(); undoStack.push(c); redoStack.clear(); }
    public void undo() { if (!undoStack.isEmpty()) { Command c = undoStack.pop(); c.undo(); redoStack.push(c); } }
    public void redo() { if (!redoStack.isEmpty()) { Command c = redoStack.pop(); c.doIt(); undoStack.push(c); } }
}
```
**(b)**

| Step | Undo | Redo | Model |
|---|---|---|---|
| create A | [cA] | [] | A |
| create B | [cA, cB] | [] | A, B |
| move A | [cA, cB, mA] | [] | A moved, B |
| undo | [cA, cB] | [mA] | A back, B |
| undo | [cA] | [mA, cB] | A |
| redo | [cA, cB] | [mA] | A, B |
| delete B | [cA, cB, dB] | **[]** | A |
| undo | [cA, cB] | [dB] | A, B |
| redo | [cA, cB, dB] | [] | A |

Note that **mA is lost** when "delete B" clears the redo stack.
"""),
    dict(t="l25", type="code", q=r"""
The user does: create box, move box, undo, undo, redo, redo. After the final redo **the box is in its original position**, not the moved one. Find the bug and fix it.

```java
public class CreateCommand implements Command {
    BoxModel model; double x, y; Box box;
    public void doIt() { box = model.createBox(x, y); }
    public void undo() { model.deleteBox(box); }
}
public class MoveCommand implements Command {
    BoxModel model; Box box; double dx, dy;     // box captured when the move happened
    public void doIt() { model.moveBox(box, dx, dy); }
    public void undo() { model.moveBox(box, -dx, -dy); }
}
```
""", a=r"""
**Bug (reference management):**
- The redo of `CreateCommand` calls `createBox` again, which makes a **new** Box object and adds it to the model.
- `MoveCommand` still references the **old** box, which is no longer in the model.
- So the redone move changes an object nobody draws, and the visible (new) box stays at the original position.

**Fix:** create the object once, then **re-add the same object** on redo.
```java
public void doIt() {
    if (box == null) box = model.createBox(x, y);
    else model.addBox(box);                 // reuse: MoveCommand's reference stays valid
}
public void undo() { model.deleteBox(box); }   // must not null out box
```
"""),
    dict(t="l25", type="code", q=r"""
Write a `DeleteCommand` for a model that stores `List<Groupable> items` in **Z-order** (the last item is drawn on top). After undo, the item must come back at the **same Z position**, not on top.
""", a=r"""
```java
public class DeleteCommand implements Command {
    private final BoxModel model;
    private final Groupable item;
    private int index = -1;

    public DeleteCommand(BoxModel m, Groupable g) { model = m; item = g; }

    public void doIt() {
        index = model.indexOf(item);         // remember the Z position before removing
        model.removeItem(item);
    }
    public void undo() {
        model.insertItem(index, item);       // same object, same Z position; the model notifies
    }
}
```
**Marking points:**
- saves the **index** (Z position) at `doIt` time;
- restores the **same object** (reference management);
- needs a model method `insertItem(int, Groupable)` that notifies subscribers;
- the controller removes the item from the iModel selection on delete.
"""),
    dict(t="l24", type="code", q=r"""
Write the **model** method `group` and the **controller** key handler for Ctrl-G. Only group when two or more items are selected. Then write the **ungroup** handler for Ctrl-U with its precondition.
""", a=r"""
```java
// Model
public BoxGroup group(List<Groupable> selection) {
    BoxGroup g = new BoxGroup();
    for (Groupable item : selection) g.addChild(item);   // the same objects, not copies
    items.removeAll(selection);
    items.add(g);                                          // new group goes on top of the Z-order
    notifySubscribers();
    return g;
}
public List<Groupable> ungroup(Groupable g) {
    items.remove(g);
    items.addAll(g.getChildren());
    notifySubscribers();
    return g.getChildren();
}

// Controller
public void handleKeyPressed(KeyEvent e) {
    List<Groupable> sel = new ArrayList<>(iModel.getSelection());   // defensive copy
    if (e.isControlDown() && e.getCode() == KeyCode.G && sel.size() >= 2) {
        BoxGroup g = model.group(sel);
        iModel.clearSelection();
        iModel.addSelected(g);
    } else if (e.isControlDown() && e.getCode() == KeyCode.U
               && sel.size() == 1 && sel.get(0).hasChildren()) {
        List<Groupable> kids = model.ungroup(sel.get(0));
        iModel.clearSelection();
        kids.forEach(iModel::addSelected);
    }
}
```
**Marking points:**
- the 5 model steps for group and 3 for ungroup;
- iModel updates are done **by the controller**;
- the preconditions;
- notify after each change.
"""),
    dict(t="l24", type="code", q=r"""
Complete `BoxGroup implements Groupable` with: `getLeft/getRight/getTop/getBottom` (the bounding box of all children, **including nested groups**), `contains(x, y)` and `move(dx, dy)`.
""", a=r"""
```java
public class BoxGroup implements Groupable {
    private final List<Groupable> children = new ArrayList<>();

    public void addChild(Groupable g) { children.add(g); }
    public boolean hasChildren() { return true; }
    public List<Groupable> getChildren() { return children; }

    public double getLeft()   { return children.stream().mapToDouble(Groupable::getLeft).min().orElse(0); }
    public double getRight()  { return children.stream().mapToDouble(Groupable::getRight).max().orElse(0); }
    public double getTop()    { return children.stream().mapToDouble(Groupable::getTop).min().orElse(0); }
    public double getBottom() { return children.stream().mapToDouble(Groupable::getBottom).max().orElse(0); }

    public boolean contains(double x, double y) {
        for (Groupable c : children) if (c.contains(x, y)) return true;   // precise test
        return false;
        // alternative: return x >= getLeft() && x <= getRight() && y >= getTop() && y <= getBottom();
    }
    public void move(double dx, double dy) { children.forEach(c -> c.move(dx, dy)); }
}
```
Nesting works automatically. A child group's `getLeft()` recurses into its own children, which is the **Composite pattern** at work.
"""),
    dict(t="l24", type="code", q=r"""
Write a recursive view method `drawItem(GraphicsContext gc, Groupable item)` that:
- draws leaf boxes filled;
- draws a **dashed bounding box around every group**;
- draws a **red outline** around any item (box or group) in the iModel's selection.
""", a=r"""
```java
private void drawItem(GraphicsContext gc, Groupable item) {
    if (item.hasChildren()) {
        for (Groupable child : item.getChildren()) drawItem(gc, child);    // recurse first
        gc.setStroke(Color.GRAY);
        gc.setLineDashes(4);
        gc.strokeRect(item.getLeft(), item.getTop(),
                      item.getRight() - item.getLeft(), item.getBottom() - item.getTop());
        gc.setLineDashes(0);                                                // reset the GC state
    } else {
        Box b = (Box) item;
        gc.setFill(b.getColour());
        gc.fillRect(b.getLeft(), b.getTop(), b.getWidth(), b.getHeight());
    }
    if (iModel.isSelected(item)) {
        gc.setStroke(Color.RED);
        gc.setLineWidth(2);
        gc.strokeRect(item.getLeft() - 3, item.getTop() - 3,
                      item.getRight() - item.getLeft() + 6, item.getBottom() - item.getTop() + 6);
        gc.setLineWidth(1);
    }
}
public void draw() {
    gc.clearRect(0, 0, canvas.getWidth(), canvas.getHeight());
    model.getItems().forEach(i -> drawItem(gc, i));
}
```
"""),
    dict(t="l26", type="code", q=r"""
(a) Add `Groupable duplicate()` to the interface. Implement it in `Box` and `BoxGroup` as a **deep copy**.
(b) Write a controller `paste()` that adds copies **offset by (20, 20)** and selects them. Pasting twice must give two independent sets.
""", a=r"""
**(a)**
```java
public interface Groupable { /* ... */ Groupable duplicate(); }

public class Box implements Groupable {
    public Groupable duplicate() { return new Box(x, y, w, h, colour); }   // copy the primitive fields
}
public class BoxGroup implements Groupable {
    public Groupable duplicate() {
        BoxGroup twin = new BoxGroup();
        for (Groupable c : children) twin.addChild(c.duplicate());         // recursive deep copy
        return twin;
    }
}
```
**(b)**
```java
public void paste() {
    List<Groupable> copies = new ArrayList<>();
    for (Groupable g : clipboard.getItems()) {
        Groupable c = g.duplicate();          // a fresh copy on EVERY paste
        c.move(20, 20);
        copies.add(c);
    }
    model.addAll(copies);                     // notifies
    iModel.clearSelection();
    copies.forEach(iModel::addSelected);
}
```
**Marking points:**
- recursion in `BoxGroup`;
- a leaf copy in `Box`;
- paste duplicates again (so the clipboard objects never enter the model);
- the controller updates the iModel.
"""),
    dict(t="l26", type="code", q=r"""
Write controller methods `cut()`, `copy()` and `paste()` for an app clipboard class `AppClipboard { void setItems(List<Groupable>); List<Groupable> getItems(); }`. State the change to the model, the clipboard and the iModel in each.
""", a=r"""
```java
public void copy() {
    List<Groupable> sel = iModel.getSelection();
    if (sel.isEmpty()) return;
    clipboard.setItems(sel.stream().map(Groupable::duplicate).toList());  // snapshot: deep copies
    // model: unchanged · iModel: unchanged
}
public void cut() {
    List<Groupable> sel = new ArrayList<>(iModel.getSelection());
    if (sel.isEmpty()) return;
    clipboard.setItems(sel);              // the originals move to the clipboard
    model.removeAll(sel);                 // notifies
    iModel.clearSelection();
}
public void paste() {
    List<Groupable> copies = clipboard.getItems().stream().map(Groupable::duplicate).toList();
    model.addAll(copies);                 // the clipboard keeps its items, so paste can repeat
    iModel.clearSelection();
    copies.forEach(iModel::addSelected);
}
```
"""),
    dict(t="l27", type="code", q=r"""
Animate a box sliding from its current position to `(tx, ty)` over **400 ms** with **ease-in-out**. Keep MVC: the animation must update the **model**, and the view must redraw through normal notification. Use `AnimationTimer`.
""", a=r"""
```java
// Controller
public void slideTo(Box b, double tx, double ty) {
    double x0 = b.getX(), y0 = b.getY();
    new AnimationTimer() {
        long start = -1;
        @Override public void handle(long now) {          // now is in nanoseconds
            if (start < 0) start = now;
            double t = Math.min(1.0, (now - start) / 400_000_000.0);
            double e = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;   // ease in-out
            model.setPosition(b, x0 + (tx - x0) * e, y0 + (ty - y0) * e);       // model notifies, view redraws
            if (t >= 1.0) stop();
        }
    }.start();
}
```
**Marking points:**
- the per-frame `handle(long now)`;
- t from elapsed time, **not** a frame count (frame rate varies);
- an easing curve applied to t;
- interpolation `start + (end − start)·e`;
- updates go through the model (the tick is a pseudo-event);
- the timer stops at t = 1.
"""),
    dict(t="l26", type="code", q=r"""
Implement the key handling for **copy-drag** with an enum state machine (states READY, DRAGGING, CTRL_READY, CTRL_DRAGGING). Write `handleKeyPressed` and `handleKeyReleased` only. The ghost lives in the iModel. When the drag started, the controller saved the box's original position in `originX, originY`.
""", a=r"""
```java
public void handleKeyPressed(KeyEvent e) {
    if (e.getCode() != KeyCode.CONTROL) return;
    switch (state) {
        case READY -> { view.setCursor(Cursor.CROSSHAIR); state = State.CTRL_READY; }
        case DRAGGING -> {
            Groupable sel = iModel.getSelected();
            double dx = sel.getLeft() - originX, dy = sel.getTop() - originY;
            model.move(sel, -dx, -dy);                    // send the original back to its origin
            Groupable ghost = sel.duplicate();
            ghost.move(dx, dy);                           // the ghost sits where the box was
            iModel.setGhost(ghost);
            view.setCursor(Cursor.CROSSHAIR);
            state = State.CTRL_DRAGGING;
        }
        default -> {}
    }
}
public void handleKeyReleased(KeyEvent e) {
    if (e.getCode() != KeyCode.CONTROL) return;
    switch (state) {
        case CTRL_READY -> { view.setCursor(Cursor.DEFAULT); state = State.READY; }
        case CTRL_DRAGGING -> {
            Groupable ghost = iModel.getGhost();
            Groupable sel = iModel.getSelected();
            model.move(sel, ghost.getLeft() - sel.getLeft(), ghost.getTop() - sel.getTop()); // box jumps to the ghost
            iModel.clearGhost();
            view.setCursor(Cursor.DEFAULT);
            state = State.DRAGGING;
        }
        default -> {}
    }
}
```
The views need focus to receive key events (e.g. `canvas.setFocusTraversable(true)` / `requestFocus()`).
"""),
    dict(t="l16", type="code", q=r"""
The iModel stores `viewLeft`, `viewTop`, `zoom`, and the world is `worldW × worldH`. The model stores normalized coordinates (0–1). Write `toModelX/Y(double screenX/Y)`, and use them in a `handlePressed` that selects the item under the mouse.
""", a=r"""
```java
private double toModelX(double sx) { return (sx / iModel.getZoom() + iModel.getViewLeft()) / worldW; }
private double toModelY(double sy) { return (sy / iModel.getZoom() + iModel.getViewTop()) / worldH; }

public void handlePressed(MouseEvent e) {
    double mx = toModelX(e.getX()), my = toModelY(e.getY());
    Groupable hit = model.whichItem(mx, my);          // the model works in normalized coordinates
    if (hit == null) iModel.clearSelection();
    else { iModel.clearSelection(); iModel.addSelected(hit); }
}
```
**Check:** this is the inverse of `screenX = (normX·worldW − viewLeft)·zoom`. Divide by zoom first, then add viewLeft, then divide by worldW.
"""),
    dict(t="l17", type="code", q=r"""
Write `handleReleased` for a **rubber-band** selection with add/subtract. If Shift is held, items inside the band **toggle**. Otherwise the band **replaces** the selection. The band rectangle is in the iModel (`getBand()` returns `x, y, w, h`, normalized so w and h are positive).
""", a=r"""
```java
public void handleReleased(MouseEvent e) {
    if (state != State.RUBBER_BANDING) return;
    Rect band = iModel.getBand();
    List<Groupable> adjust = model.getItems().stream()
        .filter(g -> g.getLeft() >= band.x() && g.getRight() <= band.x() + band.w()
                  && g.getTop() >= band.y() && g.getBottom() <= band.y() + band.h())  // fully inside
        .toList();
    if (e.isShiftDown()) {
        for (Groupable g : adjust)                          // toggle each item in the adjustment set
            if (iModel.isSelected(g)) iModel.removeSelected(g); else iModel.addSelected(g);
    } else {
        iModel.clearSelection();
        adjust.forEach(iModel::addSelected);
    }
    iModel.clearBand();
    state = State.READY;
}
```
State your containment choice (fully inside vs intersects) in the answer.
"""),
]
