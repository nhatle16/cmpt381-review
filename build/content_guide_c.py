"""Study-guide cards for L23–L27 (post-midterm, highest priority)."""

CARDS_C = [
    # ---------------- L23 ----------------
    dict(t="l23", title="What heuristics are", body=r"""
**Heuristics** are rules of thumb that describe features of usable systems. They have two uses:

- **As design principles:** broad usability statements that guide design. They come from studying common problems across many systems.
- **As evaluation criteria:** the same principles are used to **inspect** a UI for usability problems. That inspection is **heuristic evaluation**.

**Nielsen's 10 heuristics** (learn the numbers; answers often cite them as "H5"):

1. Visibility of system status
2. Match between system and the real world
3. User control and freedom
4. Consistency and standards
5. Error prevention
6. Recognition rather than recall
7. Flexibility and efficiency of use
8. Aesthetic and minimalist design
9. Help users recognize, diagnose and recover from errors
10. Help and documentation
""", exam=r"""
- "List the 10 heuristics." Mnemonic: **V**ery **M**any **C**ats **C**an **E**at **R**ice, **F**ish, **A**nd **H**am **H**appily.
- "Which heuristic does this violate?" Most questions are this one.
"""),
    dict(t="l23", title="H1 Visibility of system status", body=r"""
Keep users informed about what is going on, through appropriate, timely feedback:
- What is the current state?
- Was my input recognized?
- Is the system doing what I intended?

This is Norman's **gulf of evaluation**.

**Response-time thresholds:**

| Delay | Effect | Feedback needed |
|---|---|---|
| ≤ 0.1 s | Feels instantaneous | None beyond the result |
| ~1 s | The user's flow is kept, but they notice the delay | A cursor change or small spinner |
| 1–10 s | The user's flow is interrupted | A busy indicator |
| > 10 s | The limit for keeping attention; users switch tasks | A **progress bar** with time or items remaining, and a cancel button |

**Be as specific as the context allows.** Copying from a phone over MTP showed no overall progress (bad). Unzipping showed progress and files remaining (good).
"""),
    dict(t="l23", title="H2 Match between system and the real world", body=r"""
Speak the **user's language**, not system jargon. Follow real-world conventions so information appears in a natural, logical order.

**Examples:**
- **Jargon:** "Local account" and "more complex password" vs "offline account" and "a password that uses numbers or symbols".
- **Disk eject:** dragging a disk to the trash to eject it didn't match any real-world convention. Later the trash icon turned into an eject icon during the drag: better, but still not obvious.
- **Erasers:** a "stroke eraser" removes every whole stroke it touches, which doesn't match the real world. A pixel eraser removes only the ink it touches, which does.
- **Terminology from the task:** an ATM says "withdraw", not "debit transaction".

This links to **mappings, metaphors and transfer** (L22).
"""),
    dict(t="l23", title="H3 User control and freedom", body=r"""
Users choose wrong functions by mistake and need **clearly marked exits**. Don't force them down fixed paths.

**Strategies:**
- **Cancel** for dialogs waiting on input;
- **Universal undo**, back to the previous state;
- **Interrupt** for long operations;
- **Quit** at any time;
- **Defaults**, to restore a property sheet;
- **Choices** about what to do next.

**Examples:**
- An image editor's undo includes **selection** actions. With complex selections, even a deselect can be a costly mistake.
- **Problems:** an app that can't be quit until every dialog is closed; an update install that can't be interrupted.

This is the motivation for **undo/redo** (L25).
"""),
    dict(t="l23", title="H4 Consistency and standards", body=r"""
Users shouldn't have to wonder whether different words, situations or actions mean the same thing.

- **Consistency of effects (predictability):** the same command has the same effect in equivalent situations.
- **Consistency of language and graphics:** the same information and controls in the same place on every screen.
- **Consistency of input:** the same syntax across the whole system.
- **Internal** (within the app) **and external** (with the platform and other apps) consistency.

**Examples:**
- Consistent: the File menu across Word, Excel and PowerPoint.
- Inconsistent:
  - Office's different font dialogs;
  - Windows' Back button appearing in the title bar, the taskbar or inside the app;
  - Adobe Reader's Save-as-PDF flow vs the platform's.
"""),
    dict(t="l23", title="H5 Error prevention: mistakes, slips and modes", body=r"""
Better than good error messages is a design that **prevents errors** in the first place.

- **Mistake:** conscious deliberation leads to the wrong choice. The action is intended, but the plan is wrong.
- **Slip:** unconscious behaviour gets misdirected on the way to a correct goal. Slips are frequent in **skilled** users, come from inattention, and often involve similar actions.
- **Mode error:** doing something in one mode while thinking you're in another. Examples:
  - typing commands in Vim's insert mode;
  - moving a Photoshop selection while a different layer is active;
  - looking for a file in the wrong directory.
  - **Fix:** have few or no modes, and make the current mode **highly visible**.

**Prevention techniques:**
- **Make errors impossible.** Allow only legal data and commands: a calendar widget instead of three free-text date fields.
- **Check input for reasonableness:** "50,000 pencils is an unusually large order. Did you mean 50?"
- **Constraints**, disabled controls, confirmations for destructive actions.
"""),
    dict(t="l23", title="Three kinds of slips", body=r"""
| Slip | What happens | Examples | How to reduce it |
|---|---|---|---|
| **Capture error** | A frequent action **takes over** a rare one that starts the same way | Confirming "Replace?" out of habit; choosing Restart instead of Sleep | **Undo** (a recycle bin) |
| **Description error** | The intended action is **similar to** others, and the right and wrong objects are **physically near** each other | Pouring juice into the cereal bowl; moving a file into a similarly named folder; pressing Redo instead of Undo | **Rich feedback**, input checks, undo; separate or differentiate similar controls |
| **Loss of activation** | You **forget the goal** partway through | Walking into a room and forgetting why; getting lost in menus; opening Settings and forgetting what to change | If the system knows the goal, show it; otherwise **show the path taken** (breadcrumbs, history) |
""", exam=r"""
- "Classify each scenario as a mistake, capture, description or loss-of-activation, and suggest a fix." Look for the tell-tale cue:
  - *habit / same start* → capture;
  - *similar or adjacent* → description;
  - *forgot why* → loss of activation;
  - *wrong plan, done deliberately* → mistake.
"""),
    dict(t="l23", title="H6 Recognition rather than recall", body=r"""
**Show options instead of making people remember them.** Computers are good at remembering; people are better at recognizing than recalling.

- Prefer **menus, icons and choice dialogs** over typed commands and blank entry fields.
- Rely on visible objects, but less is more.

**Examples:**
- Word's **Recent files**;
- browser **history** ("where was I?");
- **font lists that show each name in its own font**;
- file icons in a GUI vs remembering file names at a command line.
"""),
    dict(t="l23", title="H7 Flexibility and efficiency of use", body=r"""
**Accelerators**, unseen by novices, speed up experts. The system should serve both.

- **Keyboard and mouse accelerators:**
  - abbreviations and command completion;
  - menu shortcuts and function keys;
  - double-click as a shortcut for a menu choice.
- **Type-ahead** and autocomplete (e.g. addresses).
- **Navigation jumps:** direct links to common places (account, cart, help).
- **Customization:** fully remappable shortcuts.
- **History systems:** about 60% of web page views are revisits, so a new tab shows frequent sites.
"""),
    dict(t="l23", title="H8 Aesthetic and minimalist design", body=r"""
Dialogs shouldn't contain **irrelevant or rarely needed information**. Every extra unit of information competes with the relevant ones and makes them less visible.

**Example:** a music player shows only song, artist and album.
- Hovering reveals the relevant controls.
- Upcoming tracks are one swipe away.

This links to **visual economy** (L06). Minimalism doesn't mean removing *needed* information. That would hurt H1 or H6.
"""),
    dict(t="l23", title="H9 Help users recognize, diagnose and recover from errors", body=r"""
Error messages should:
- use **plain language**, not codes;
- **say precisely what the problem is**;
- **constructively suggest a solution**.

**Bad:** "Error 0x80070005", or "Something went wrong" with no cause and no next step.

**Better:** "The app couldn't be downloaded because of a problem on our end. Try again later."
- It states the cause.
- It says it's not the user's fault.
- It gives an action.

**H5 vs H9:** H5 *prevents* the error. H9 handles it *after* it happens.
"""),
    dict(t="l23", title="H10 Help and documentation", body=r"""
**Help is not a replacement for good design.**
- Simple systems should be walk-up-and-use with minimal instructions.
- Feature-rich systems should make simple things simple and provide a learning path for advanced features.

Most users don't read manuals. They open help **when they're in trouble**, or for **quick reference** (syntax, shortcuts).

**Provide:**
- searchable online documentation;
- context-sensitive help.

**Types of help:**
- tutorials and getting-started guides;
- tours, exercises and demos;
- reminders (reference cards, keyboard templates);
- tooltips and other context-sensitive help.
"""),
    dict(t="l23", title="Heuristic evaluation: who and how", body=r"""
**Heuristic evaluation** finds usability problems by **systematic inspection** against the heuristics.

- **3–5 evaluators** inspect **independently**. Different people find different problems: 1 evaluator finds about **35%**, 5 find about **75%**.
- It works on a **working UI or on sketches**, and needs **no end users**.

**Three stages:**
1. **Briefing session:** introduce the system and example tasks; review the heuristics.
2. **Evaluation period:** each evaluator works alone for 1–2 hours in **two passes**:
   - a **task-based pass**: walk the interaction flow, checking every heuristic at each step;
   - an **element-based pass**: inspect specific UI elements in the context of the whole system.
3. **Debriefing session:** pool the findings, find common and severe problems, prioritize, and suggest fixes.

**Where problems turn up:**
- in a single location;
- in two or more locations that must be compared (inconsistency);
- as an overall structural problem;
- as **something missing**, which is common with paper prototypes and easy to overlook.

**One problem can violate several heuristics.** Example: details typed in one window aren't carried to the others. That breaks H3, H5, H6 and H7. Fix: propagate the data.
"""),
    dict(t="l23", title="Severity ratings", body=r"""
Severity sets the **priority** (what to fix first). It combines three factors:
- **Frequency:** does it affect one user or everyone, rarely or often?
- **Size of effect (impact):** a mild annoyance, or a blocker?
- **Persistence:** a one-time problem users learn around, or one that keeps happening?

| Rating | Meaning |
|---|---|
| 0 | Not a usability problem |
| 1 | Cosmetic: fix only if there is extra time |
| 2 | Minor: low priority |
| 3 | Major: **important to fix**, high priority |
| 4 | Catastrophe: **imperative to fix** before release |

**Worked example:** "Save" is a hyperlink on screen 1, missing on screen 2 (autosave), and a pair of Save/Cancel buttons on screen 3.
- Heuristic: **H4**.
- Severity **3**:
  - frequency: all users, until they learn it;
  - impact: users may forget to save, or hunt for Save and not find it;
  - persistence: it happens several times per session.
""", exam=r"""
- Always **justify a rating with all three factors**. A bare number earns little.
"""),
    dict(t="l23", title="Writing up a heuristic problem (answer template)", body=r"""
For each problem in an apply-your-knowledge question, write:

1. **Where:** which screen or element.
2. **Problem:** what goes wrong for the user, in one sentence.
3. **Heuristic(s):** number and name, e.g. "H1 Visibility of system status".
4. **Why it violates it:** link the evidence to the principle.
5. **Severity (0–4):** with frequency, impact and persistence.
6. **Fix:** concrete, and connected to the heuristic.

**Example:** A kiosk payment screen shows nothing for 8 seconds after a card tap.
- Problem: users tap again or walk away.
- Heuristic: **H1**. There is no status feedback, and 8 s falls in the "flow interrupted" range.
- Severity **3**: every user, every transaction, and it can cause double charges.
- Fix: an immediate "Processing…" indicator with progress, and disable a second tap.
"""),
    dict(t="l23", title="Strengths and weaknesses of heuristic evaluation", body=r"""
**Advantages:**
- **cheap and fast** ("discount usability engineering");
- general guidelines find **many** problems;
- easy to remember and apply with modest effort;
- **no end users needed**; works on sketches.

**Disadvantages:**
- principles must be applied **intuitively and carefully**; it can't be treated as a simple checklist;
- **hard to simulate the real context** of use;
- doesn't predict **overall satisfaction**;
- **less credible** than data from user tests.

**Compared with a task walkthrough (L05):**

| | Walkthrough | Heuristic evaluation |
|---|---|---|
| Driven by | Persona + task scenario | 10 general principles |
| Who | The designer, one task at a time | 3–5 independent evaluators |
| Finds | Task-flow problems | Broad problems, including missing elements |
"""),
    # ---------------- L24 ----------------
    dict(t="l24", title="Why grouping", body=r"""
Grouping lets the user treat several objects as **one composite object**.

- **Manipulate composites:** move, rotate or scale them together. Without grouping, rotating a "house" leaves its roof behind.
- **Organize items into a hierarchy.**
- **Help selection and transformation:** one click selects the whole group.
- **Package objects for reuse:** copy and paste the group.

**User operations:**
- **Group** (e.g. Ctrl-G) turns the current multiple selection into one group.
- **Ungroup** (e.g. Ctrl-U) turns a selected group back into its children.
"""),
    dict(t="l24", title="Groupable and the Composite pattern", body=r"""
**Problem:** the model holds a `List<Box>`, and a `BoxGroup` can't go in it.

**Solution: polymorphism.** Groups and boxes share a type, so one list holds both, and groups can contain groups. This is the **Composite pattern**:
- the **component interface** is `Groupable`;
- the **leaf** is `Box`;
- the **composite** is `BoxGroup`, which holds a `List<Groupable>` of children.

```java
public interface Groupable {
    boolean hasChildren();
    List<Groupable> getChildren();
    boolean contains(double x, double y);
    void move(double dx, double dy);
    double getLeft();  double getRight();     // bounding box
    double getTop();   double getBottom();
    Groupable duplicate();                    // added for copy/paste (L26)
}

public class Box implements Groupable {       // leaf
    double x, y, w, h;
    public boolean hasChildren() { return false; }
    public List<Groupable> getChildren() { return List.of(); }
    public boolean contains(double px, double py) { return px >= x && px <= x + w && py >= y && py <= y + h; }
    public void move(double dx, double dy) { x += dx; y += dy; }
    public double getLeft() { return x; }   // getRight = x + w, etc.
}

public class BoxGroup implements Groupable {  // composite
    private final List<Groupable> children = new ArrayList<>();
    public void addChild(Groupable g) { children.add(g); }
    public boolean hasChildren() { return true; }
    public List<Groupable> getChildren() { return children; }
    public boolean contains(double px, double py) { return children.stream().anyMatch(c -> c.contains(px, py)); }
    public void move(double dx, double dy) { children.forEach(c -> c.move(dx, dy)); }
    public double getLeft() { return children.stream().mapToDouble(Groupable::getLeft).min().orElse(0); }
    // getRight = max of getRight, getTop = min of getTop, getBottom = max of getBottom
}
```
The model now stores `List<Groupable> items`.
""", traps=r"""
- **Design choice for `BoxGroup.contains`:** "any child contains the point" is precise. "Inside the group's bounding box" is simpler, but a click in the gap between children would select the group. State which one you chose.
"""),
    dict(t="l24", title="The group operation", svg="group", body=r"""
The multiple-selection set lives in the **iModel**.

**Model** (`group(selection)`):
1. Create a new `BoxGroup`.
2. Add every item from the selection set to the group.
3. Remove those items from the model's list.
4. Add the new group to the model's list.
5. Return the new group (and notify subscribers).

**iModel:** clear the selection, then select the new group.

```java
// Model
public BoxGroup group(List<Groupable> selection) {
    BoxGroup g = new BoxGroup();
    selection.forEach(g::addChild);
    items.removeAll(selection);
    items.add(g);
    notifySubscribers();
    return g;
}
// Controller (key handler)
if (e.isControlDown() && e.getCode() == KeyCode.G && iModel.getSelection().size() > 1) {
    BoxGroup g = model.group(iModel.getSelection());
    iModel.clearSelection();
    iModel.addSelected(g);
}
```
""", exam=r"""
- "Give the model and iModel contents before and after." Before: items [A,B,C,D,E], selection [B,C,D]. After: items [A,G,E], G.children [B,C,D], selection [G].
- "Write `group()`."
""", traps=r"""
- The children are the **same objects**, moved into the group by reference, **not copies**.
- The controller coordinates the model and iModel. The model never touches the iModel.
- Copy the selection list before the iModel clears it, if your iModel hands out its internal list.
"""),
    dict(t="l24", title="The ungroup operation", body=r"""
Only allowed when the selection has **exactly one item, and that item has children**.

**Model** (`ungroup(group)`):
1. Remove the group from the list.
2. Add each child to the list.
3. Return the list of children.

**iModel:** clear the selection, then select each child.

```java
// Model
public List<Groupable> ungroup(Groupable g) {
    items.remove(g);
    items.addAll(g.getChildren());
    notifySubscribers();
    return g.getChildren();
}
// Controller
List<Groupable> sel = iModel.getSelection();
if (e.getCode() == KeyCode.U && sel.size() == 1 && sel.get(0).hasChildren()) {
    List<Groupable> kids = model.ungroup(sel.get(0));
    iModel.clearSelection();
    kids.forEach(iModel::addSelected);
}
```
Ungrouping a nested group releases only **one level**. Its children may themselves be groups.
"""),
    dict(t="l24", title="Transforms on groups: two approaches", body=r"""
**1. Pass to children.** The group stores no transform of its own. Every transform is **forwarded to the children** recursively until it reaches the leaves, which do the actual work.
- Rotation and scaling use the **group's centre**, so each child moves around a common pivot.

```java
public void move(double dx, double dy) { children.forEach(c -> c.move(dx, dy)); }
public void rotate(double rad) {
    Point2D centre = getCentre();                      // centre of the group's bounding box
    children.forEach(c -> c.rotate(rad, centre));      // the leaf rotates about the given pivot
}
```

**2. Hierarchical.** The group **stores its own transform** (groupTX, groupTY, groupRotation).
- **On group:** each child is adjusted to be **relative to the group**, e.g. `child.groupAdjust(groupTX, groupTY)`.
- `move()` and `rotate()` then change **only the group's fields**.
- **Drawing:**
```java
gc.save();
gc.translate(groupTX, groupTY);
gc.rotate(groupRotation);
for (Groupable c : children) drawItem(c);   // drawn in group-relative coordinates
gc.restore();
```
- **On ungroup:** children must **absorb the group transform** so they stay where they appear, still rotated.

| | Pass to children | Hierarchical |
|---|---|---|
| Group state | None | Its own transform |
| Cost of `move` | Touches every leaf | Touches one object |
| Ungroup | Trivial | Must bake the group transform into the children |
| Hit testing | Direct | Inverse-transform the click first |
"""),
    dict(t="l24", title="Drawing and hit-testing hierarchies", body=r"""
Drawing is **recursive**: one method handles both leaves and groups.

```java
public void draw() {
    gc.clearRect(0, 0, w, h);
    model.getItems().forEach(this::drawItem);
}
private void drawItem(Groupable item) {
    if (item.hasChildren()) {                   // or: if (item instanceof BoxGroup g)
        if (iModel.isSelected(item)) drawBoundingBox(item);   // group-specific decoration
        item.getChildren().forEach(this::drawItem);           // recurse
    } else {
        drawBox((Box) item);
    }
}
```
**Hit testing at the top level:** `model.whichItem(x, y)` checks **only top-level items**, in reverse Z-order. A click on any child of a group returns the **group**, which is what users expect.
"""),
    dict(t="l24", title="Call traces for group operations", body=r"""
**Pass-to-children approach:**

| Call | Trace |
|---|---|
| move a single box | `Box.move(dx,dy)` |
| move group {B,C,D} | `BoxGroup.move(dx,dy)` → `B.move`, `C.move`, `D.move` |
| rotate group {B,C,D} | `BoxGroup.rotate(r)` → `B.rotate(r, centre)` ×3, one per child |
| move a nested group G1{A, G2{B,C}} | `G1.move` → `A.move`, `G2.move` → `B.move`, `C.move` |

**Hierarchical approach:** `BoxGroup.move(dx,dy)` only changes `groupTX`/`groupTY`. **No child methods are called.** The children were made relative to the group with `groupAdjust` at group time.
""", exam=r"""
- "Trace the method calls when the user rotates a group containing a box and a nested group."
"""),
    # ---------------- L25 ----------------
    dict(t="l25", title="Why undo matters", body=r"""
"**Undo is time travel.**" It is a core part of **direct manipulation**, which needs:
- visible objects;
- incremental actions with rapid feedback;
- **reversibility**.

**Undo lets users:**
- **fix errors** (H3 User control and freedom; the remedy for capture slips);
- **explore** with trial and error, because nothing is permanent.

**"Is undo like playing a video in reverse?"** Not quite. You undo **discrete commands**, not frames. And the iModel, external effects and destructive actions complicate it (see the "More issues" cards).
"""),
    dict(t="l25", title="Five design issues for undo", body=r"""
1. **Pervasiveness:** which actions can be undone?
   - Model actions only, iModel actions too (selection, viewport), or external actions (save, send email)?
   - Some actions can be reversed in the UI directly (scrolling).
   - How much effort would losing the action cost the user? Selection in Word vs Photoshop.
   - Discrete (Ctrl-Z) or continuous (a history slider)?
2. **Granularity:** how big is one undoable action?
   - Is a drag 100 tiny moves or **one** start-to-finish move?
   - Typing: per character, per word, or per burst? (Word and PowerPoint differ.)
3. **Linearity:** can actions be undone **out of order**? Undo #5 but keep #6?
4. **Persistence:** how far back? The last action, the last N, the whole session, across sessions?
5. **Presentation:** how is history shown? A history list (PowerPoint, Paint.NET), or menu labels like "Undo Move".
""", exam=r"""
- "For app X, decide each of the five issues and justify." Example: drawing app — model and iModel selection actions; one command per drag; linear; unlimited within a session; a history panel.
"""),
    dict(t="l25", title="Baseline + forward undo", body=r"""
- Store the **original model** (the **baseline**).
- Log **every action** as its change to the model (text, XML or objects).
- **To undo action N:** reset to the baseline and **replay actions 1..N−1** in order.

**Text-editor trace** (baseline: empty string):

| # | Logged action | Text after |
|---|---|---|
| 1 | `insert(0, "hekko")` | hekko |
| 2 | `delete(2, 4)` | heo |
| 3 | `insert(2, "ll")` | hello |
| 4 | `insert(3, "x")` | helxlo |

Undoing #4 replays #1–#3 from empty, giving "hello".

**Limitations:**
- the whole model is rebuilt from the baseline **every time**;
- inefficient when there are many commands;
- many logged commands may have no lasting effect;
- **every** model-changing method must log itself.

**Extension:** **checkpoints** (several baselines) to shorten the replay.

**Bonus:** the action log is also a **scripting / macro** mechanism, e.g. record "insert address at cursor".
"""),
    dict(t="l25", title="Backward undo and the Command pattern", body=r"""
**Backward undo** restores the state before the action by applying its **inverse**. This is more efficient than replaying from a baseline.

**Command pattern:**
- one class per action type;
- each object can run **forward (`doIt`)** and **backward (`undo`)**;
- **each command stores everything it needs for both directions**.

```java
public interface Command { void doIt(); void undo(); }

public class MoveCommand implements Command {
    private final BoxModel model; private final Groupable item; private final double dx, dy;
    public MoveCommand(BoxModel m, Groupable g, double dx, double dy) { model = m; item = g; this.dx = dx; this.dy = dy; }
    public void doIt() { model.move(item, dx, dy); }
    public void undo() { model.move(item, -dx, -dy); }
}

public class DeleteTextCommand implements Command {
    private final TextModel model; private final int start, end; private final String removed;
    public DeleteTextCommand(TextModel m, int s, int e) {
        model = m; start = s; end = e;
        removed = m.getText(s, e);          // save the deleted text NOW so undo can restore it
    }
    public void doIt() { model.deleteText(start, end); }
    public void undo() { model.insertText(start, removed); }
}
```
**Inverse pairs:**
- text: insert ↔ delete;
- shapes: create ↔ delete;
- move(dx,dy) ↔ move(−dx,−dy);
- rotate(θ) ↔ rotate(−θ);
- **group ↔ ungroup**, which must re-use the **same** group and child objects.
""", traps=r"""
- A delete command must **capture what it deletes** (in the constructor or the first `doIt`), or undo has nothing to restore.
"""),
    dict(t="l25", title="Undo and redo stacks", verify=True, body=r"""
```java
private final Deque<Command> undoStack = new ArrayDeque<>(), redoStack = new ArrayDeque<>();

public void execute(Command c) {   // every new user action
    c.doIt();
    undoStack.push(c);
    redoStack.clear();             // a new action invalidates the redo history
}
public void undo() {
    if (undoStack.isEmpty()) return;
    Command c = undoStack.pop(); c.undo(); redoStack.push(c);
}
public void redo() {
    if (redoStack.isEmpty()) return;
    Command c = redoStack.pop(); c.doIt(); undoStack.push(c);
}
```
**Trace** (top of each stack on the right):

| Step | Undo stack | Redo stack |
|---|---|---|
| create A | [cA] | [] |
| create B | [cA, cB] | [] |
| move A | [cA, cB, mA] | [] |
| undo | [cA, cB] | [mA] |
| undo | [cA] | [mA, cB] |
| redo | [cA, cB] | [mA] |
| delete A (new action) | [cA, cB, dA] | **[] (cleared)** |

**Alternative:** one **history list with a current-position pointer**. Undo moves the pointer back; a new action truncates everything after it. This fits a history widget.
"""),
    dict(t="l25", title="Granularity: one command per drag", verify=True, body=r"""
Dragging produces dozens of mouse-drag events, but the user thinks of it as **one move**. So build **one command for the whole drag**:

```java
// Moving state
case PRESSED_ON_ITEM -> { startX = e.getX(); startY = e.getY(); prevX = startX; prevY = startY; }
case DRAGGED -> { model.move(sel, e.getX() - prevX, e.getY() - prevY); prevX = e.getX(); prevY = e.getY(); }
case RELEASED -> {
    double dx = e.getX() - startX, dy = e.getY() - startY;
    if (dx != 0 || dy != 0)
        undoStack.push(new MoveCommand(model, sel, dx, dy));  // record only: the model already moved
    redoStack.clear();
}
```
- The model is updated **live** during the drag, for feedback.
- On release, **record** a single command with the **total** dx/dy and **don't execute it again**.
- Zero-distance drags (a plain click) create no command.
"""),
    dict(t="l25", title="Issue: changing history after undo", body=r"""
**The "grandfather paradox":**
1. create A, create B, move A by (100, 200);
2. **undo** the move, so the undo stack is [cA, cB] and the redo stack is [mA];
3. do a **new** action, "group A & B";
4. now **redo**? It would move A, which is now inside a group, in a history that no longer exists.

**Standard fix:** **clear the redo stack on any new action**. History is linear.

**Alternative:** keep branches, which moves toward **versioning** (a history tree, as in git or some editors).
"""),
    dict(t="l25", title="Issue: iModel actions not on the undo stack", body=r"""
**Scenario:**
1. set colour to red (iModel);
2. create rectangle A (model);
3. set colour to blue (iModel);
4. create rectangle B (model).

The undo stack holds **only the two creates**. Undo twice, back to "before step 2", then create a rectangle. It comes out **blue**, not red, because the colour (iModel state) wasn't rolled back.

So the "time travel" is **inconsistent**. The user expects the state they returned to, including the tool settings.

**Options:**
- make iModel changes into commands too (selection, tool, colour);
- or deliberately exclude them (selection changes on the stack can annoy users), and accept or explain the inconsistency.

This is a **pervasiveness** decision.
"""),
    dict(t="l25", title="Issue: destructive actions and Memento", body=r"""
Some actions have **no computable inverse**:
- convert to greyscale;
- blur;
- crop;
- "flatten layers".

Moving by (3,2) has the inverse (−3,−2), but nothing un-greys an image.

**Fix: the Memento pattern.**
- **Before** running the action, the command **saves the original state** (the pixels, or the affected objects).
- `undo()` **restores** the saved state.
- The cost is memory, so save only the affected part.

```java
public class GreyscaleCommand implements Command {
    private final ImageModel model; private int[] before;
    public void doIt() { before = model.copyPixels(); model.toGreyscale(); }
    public void undo() { model.setPixels(before); }
}
```
"""),
    dict(t="l25", title="Issue: follow-on actions (compound commands)", body=r"""
One user action can trigger **follow-on changes**. Deleting a graph node also deletes all its links. Undo must restore the node **and** its links.

**Fix:** make the follow-on changes **their own commands, stored with the main one**, in a **compound (macro) command**:

```java
public class CompoundCommand implements Command {
    private final List<Command> parts = new ArrayList<>();
    public void add(Command c) { parts.add(c); }
    public void doIt() { parts.forEach(Command::doIt); }
    public void undo() {                                  // reverse order
        for (int i = parts.size() - 1; i >= 0; i--) parts.get(i).undo();
    }
}
// delete node N: compound = [DeleteLink l1, DeleteLink l2, DeleteNode N]
```
**Undo in reverse order:** restore the node before the links that point to it.
"""),
    dict(t="l25", title="Issue: reference management on redo", body=r"""
**Scenario:** create A, move A, undo, undo, redo (create), redo (move).

If `CreateCommand.doIt()` always calls `model.createBox(...)`, **redo makes a brand-new Box object**. But `MoveCommand` still holds a reference to the **old** box, which is no longer in the model. The redone move silently does nothing visible.

**Fix:** the command creates the object **once**, then **re-adds the same object** on redo.

```java
public class CreateCommand implements Command {
    private final BoxModel model; private final double x, y; private Box box = null;
    public void doIt() {
        if (box == null) box = model.createBox(x, y);   // first time: create
        else model.addBox(box);                          // redo: re-add the SAME object
    }
    public void undo() { model.removeBox(box); }        // keep the reference
}
```
The same rule applies to **ungroup/group, delete and paste**: their undo and redo must reuse the original objects so later commands' references stay valid.
""", exam=r"""
- "This redo sequence doesn't work. Explain why and fix `CreateCommand`." This is the classic exam bug.
"""),
    # ---------------- L26 ----------------
    dict(t="l26", title="Data transfer: 4 steps and 3 problems", body=r"""
**Basic process:**
1. **Obtain** the data from the source app.
2. **Store** it somewhere accessible.
3. **Retrieve** it from the destination app.
4. **Use** it.

**Three problems:**
1. **Data format:** what can both source and destination understand?
2. **Where to store it:** the system clipboard, or an app clipboard? How many items?
3. **What to do with the data:** what relationship does the paste keep with the source?

**"What will happen?" cases:**
- HTML from a browser into a word processor: keeps formatting.
- HTML into Notepad: plain text only.
- An image into a word processor: the image is embedded.
- Syntax-coloured IDE code into Word: the colours may come along as RTF/HTML.

The outcome depends on **which formats the source offers and which ones the destination accepts**.
"""),
    dict(t="l26", title="Problem 1: data format", body=r"""
**Part 1: standard data types.**
- Early GUIs allowed only text or bitmaps.
- Email raised the same sharing problem, which led to **MIME types** (Multipurpose Internet Mail Extensions): `text/plain`, `text/html`, `image/png`, and others in the IANA registry.

**Custom objects** (e.g. a BoxDemo box) can be:
- **serialized** to JSON or XML and stored as text;
- rendered and stored as a **picture**;
- registered as a **new MIME type**.

**Part 2: store several formats at once.** The source puts the object on the clipboard in several representations (custom, HTML, plain text, image). The destination **picks the richest one it understands**. This gives a better chance that any destination can use it.
"""),
    dict(t="l26", title="Problems 2 and 3: storage and the relationship to the source", body=r"""
**Problem 2: where to store.**
- **System clipboard:** OS-level shared memory, available across apps. Hard to implement: MIME formats, concurrency, separate processes, security.
- Questions:
  - How many items are kept?
  - Can several versions coexist?
  - What happens to the contents on the next cut?
- **App clipboard:** private to the app. It can hold real model objects (see *Implementing an app clipboard*).

**Problem 3: what the destination does with the data.**
- **Use the data, with no lasting relationship.** Plain paste.
- **Keep a link to the source app**, so you can open the source later to edit it (embedded objects).
- **Keep a live link**, so the pasted copy **updates when the source changes** (linked spreadsheet charts).
"""),
    dict(t="l26", title="Drag and drop; multi-clipboards", body=r"""
**Drag and drop** is cut/copy-and-paste done with a gesture. Design questions:
- How do you tell the user is drag-dropping, rather than moving? For example, when the pointer crosses the window boundary.
- On a failed drop, does the object go back to its origin?
- What **feedback** is shown during the drag, including **outside the app**?
- **Highlight valid drop targets** in the destination.

The meaning of "drop" = **paste + the target's own semantics** (dropping a file on the trash deletes it; dropping it on a printer prints it).

**Multi-clipboards:** you cut a crucial string, then press **Ctrl-C instead of Ctrl-V** on the text you meant to replace. The clipboard now holds the wrong text and the original is gone.
- A **clipboard history** (Windows 10, 2018) fixes this.
- This is a **description slip** (L23), and multi-clipboards add **user control and freedom** (H3).
"""),
    dict(t="l26", title="Implementing an app clipboard", body=r"""
When objects don't need to leave the app, the clipboard can store **model objects directly**, with no MIME conversion. It holds a **collection**, even without multi-clipboard support, because a **multiple selection** is cut or copied as a unit.

| Operation | Model | Clipboard | iModel |
|---|---|---|---|
| **Cut** | **Remove** the selected items | Store the items (move them in) | Clear the selection |
| **Copy** | Unchanged | Store **deep copies** of the selected items | Unchanged |
| **Paste** | Add **deep copies** of the clipboard items (optionally offset) | **Unchanged**, so you can paste again | Select the pasted items |

```java
public class AppClipboard {
    private final List<Groupable> items = new ArrayList<>();
    public void set(List<Groupable> sel) { items.clear(); sel.forEach(g -> items.add(g.duplicate())); }
    public List<Groupable> getCopies() { return items.stream().map(Groupable::duplicate).toList(); }
}
// copy:  clipboard.set(iModel.getSelection());
// cut:   clipboard.set(sel); model.removeAll(sel); iModel.clearSelection();
// paste: List<Groupable> p = clipboard.getCopies(); model.addAll(p); iModel.setSelection(p);
```
""", exam=r"""
- "Why must paste add a *copy* of the clipboard items rather than the items themselves?" Otherwise two pastes would put the **same object** in the model twice, and moving one would move both.
- "Why copy on Copy?" So later edits to the original don't change what's on the clipboard.
""", traps=r"""
- With undo (L25), make cut/paste into commands too, and reuse the same objects on redo.
"""),
    dict(t="l26", title="Reference, shallow and deep copy", body=r"""
- **Reference copy:** `Box b2 = b1;` gives **one object** with two names.
- **Shallow copy:** a new object whose fields are copied, but **referenced objects are shared**.
```java
g2.children = g1.children;                                        // same list object
g2.children = new ArrayList<>(g1.children);                       // new list, SAME child objects
```
- **Deep copy:** also duplicates everything the object references, **recursively**.

```java
// Declared in Groupable; each class implements it
public Groupable duplicate() {                     // Box (leaf)
    return new Box(x, y, w, h, colour);
}
public Groupable duplicate() {                     // BoxGroup (composite)
    BoxGroup twin = new BoxGroup();
    for (Groupable c : children) twin.addChild(c.duplicate());   // recursion
    return twin;
}
```
- `duplicate()` is declared in the **Groupable interface** and implemented in **both** `Box` and `BoxGroup`. This is polymorphic recursion over the Composite.
- **Other approaches:** a **copy constructor**, or overriding **`clone()`**.
""", traps=r"""
- A shallow copy of a group pastes a "new" group whose children are the originals. Moving the pasted group moves the originals too.
"""),
    dict(t="l26", title="Copy-drag interaction", svg="copydrag", body=r"""
**Behaviour** (like Ctrl-drag in file managers and PowerPoint):
- **Ctrl pressed before or during a drag:** the original **stays (or returns) at its origin**, and a **ghost** copy follows the mouse.
- **Ctrl released mid-drag:** it becomes a normal move. The ghost disappears and the object jumps to the cursor.
- **Mouse released with Ctrl down:** a **copy is pasted at the ghost's location**. The object stays on the clipboard.

**States:** Ready, Dragging, Ctrl-Ready, Ctrl-Dragging. Ctrl is modelled as **parallel states** (L19), not context, so the cursor and ghost can change the moment Ctrl goes down.

| From | Event / Context / Side effect | To |
|---|---|---|
| Ready | MousePressed / on box / select box | Dragging |
| Dragging | MouseDragged / – / move box | Dragging |
| Dragging | MouseReleased / – / unselect | Ready |
| Ready | KeyPressed Ctrl / – / change cursor | Ctrl-Ready |
| Ctrl-Ready | KeyReleased Ctrl / – / change cursor | Ready |
| Ctrl-Ready | MousePressed / on box / create ghost | Ctrl-Dragging |
| Ctrl-Dragging | MouseDragged / – / move ghost | Ctrl-Dragging |
| Ctrl-Dragging | MouseReleased / – / add copy at ghost, delete ghost | Ready |
| Dragging | KeyPressed Ctrl / – / box back to origin, create ghost | Ctrl-Dragging |
| Ctrl-Dragging | KeyReleased Ctrl / – / delete ghost, move box to cursor | Dragging |

**Where things live:** the ghost is a **temporary object in the iModel**. The copy added on release goes into the **model** via `duplicate()`.
""", exam=r"""
- Draw it for a new scenario, e.g. Alt-drag to duplicate in a diagram editor, or copy-drag between two views.
""", traps=r"""
- The slides return to **Ready** after a Ctrl-release of the mouse. Since Ctrl is still held, **Ctrl-Ready** is arguably more correct. Either is fine if you **say which** you chose.
- Remember to save the drag **origin** on press so the box can be sent back.
"""),
    dict(t="l26", title="JavaFX system clipboard", verify=True, body=r"""
```java
Clipboard clip = Clipboard.getSystemClipboard();     // on the slides
ClipboardContent content = new ClipboardContent();   // the rest is standard JavaFX API
content.putString("plain text");                     // several formats at once
content.putHtml("<b>rich</b> text");
content.putImage(snapshotImage);
clip.setContent(content);

if (clip.hasString()) { String s = clip.getString(); }
```
- Custom formats use `new DataFormat("application/x-boxdemo")`.
- Put serialized data under that format, plus a plain-text fallback.
"""),
    # ---------------- L27 ----------------
    dict(t="l27", title="Event-driven vs animation-driven", body=r"""
- **Event-driven:**
  - a user event changes the model or iModel;
  - redraws happen downstream of those changes;
  - **no user events means no redraws**.
- **Animation-driven (an animation loop):**
  - a **timer tick** changes the model or iModel;
  - redraws follow, **with no user input**.

**When event-driven alone isn't enough:**
- **autonomous objects** (a bouncing ball, game enemies);
- **external information sources** (a stock ticker, a chat feed);
- any interactive operation that **doesn't generate events** (holding a key to scroll continuously);
- **rate control** (smooth motion at a fixed frame rate).

**In MVC terms both are the same.** The timer tick is a **pseudo-event** that prompts model or iModel changes, and the notify → redraw path is unchanged.

**Event-driven is still needed** for user input and efficiency: it doesn't redraw when nothing changes.
"""),
    dict(t="l27", title="Why animate; causality", body=r"""
**Five reasons to animate a UI:**
1. **Make transitions understandable:** show where things went.
2. **Draw attention.**
3. **Provide feedback.**
4. **Teach users how the UI works:** show where a minimized window lives.
5. **Branding.**

**The causality problem:**
- **Event-based:** the user acts, something changes, and the user links the cause to the effect. Even so there's a gulf of evaluation, and **abrupt jumps** give little feedback.
- **Autonomous changes:** a background process changes the model. The display jumps, and the user is **confused, or doesn't notice at all**.

**How animation helps:**
- it makes the change **more noticeable** because it takes time;
- it gives **visual continuity** linking the before and after states (movement connects A to B).

Example: Material Design motion.
"""),
    dict(t="l27", title="Animation principles: squash and stretch, anticipation, slow in and out", verify=True, body=r"""
These come from Disney's **12 principles of animation** (Johnston and Thomas, *The Illusion of Life*, 1981). Three of them are useful in UIs:

1. **Squash and stretch:** deform an object as it moves or hits something, to convey mass, speed and impact. Example: a button that squishes slightly when pressed.
2. **Anticipation:** a small preparatory movement before the main action signals what's about to happen. Example: an icon dips before it launches upward.
3. **Slow in, slow out (ease in, ease out):** accelerate at the start and decelerate at the end instead of moving at constant speed. Motion looks physical and the endpoints are easy to track.

**Interpolation:**
- linear: `value = start + (end − start) · t` for `t` in 0..1;
- easing replaces `t` with a curve `f(t)` that is slow near 0 and 1.

The slides show these as demos. The definitions here are the standard ones.
"""),
    dict(t="l27", title="JavaFX animation tools", verify=True, body=r"""
The slides compare ways to drive the loop:

- **`Timer` + `TimerTask`** (marked with a "?"): it runs on a **background thread**, so every UI change must go through `Platform.runLater(...)`. Error-prone.
- **`AnimationTimer`** (preferred): `handle(long now)` is called **once per frame** (about 60 Hz) **on the JavaFX thread**. Tick the model there.
- **Transitions:** ready-made animations of one property (`TranslateTransition`, `FadeTransition`, `ScaleTransition`, `PauseTransition`). **All include easing.**
- **Timelines:** compound animations built from `KeyFrame`s and `KeyValue`s.

```java
AnimationTimer loop = new AnimationTimer() {
    @Override public void handle(long now) {       // now is in nanoseconds
        model.tick();                              // pseudo-event: update the model or iModel
    }                                              // model notifies, and views redraw as usual
};
loop.start();                                      // loop.stop() to end

TranslateTransition tt = new TranslateTransition(Duration.millis(400), node);
tt.setToX(200);
tt.setInterpolator(Interpolator.EASE_BOTH);        // slow in, slow out
tt.play();
```
""", traps=r"""
- Moving a node directly with a Transition bypasses MVC. For model objects, tick the **model** in an AnimationTimer and let the view redraw.
"""),
]
