"""Mock final exams: 3 variants, same blueprint (15 MCQ, 4 short, 2 code, 2 diagram, 2 apply)."""


import random

# Balanced but unpredictable answer letters: each variant's 15 MCQs draw from a seeded shuffle of A–D ×4.
_rng = random.Random(381)
_targets = [t for _ in range(3) for t in _rng.sample([0, 1, 2, 3] * 4, 15)]
_slot = 0


def M(t, q, opts, ans, why):
    # Rotate options so the correct one lands on the pre-drawn letter instead of clustering on B.
    global _slot
    target = _targets[_slot % len(_targets)]
    _slot += 1
    k = (target - ans) % 4
    opts = opts[-k:] + opts[:-k] if k else opts
    return dict(t=t, q=q, opts=opts, ans=target, why=why)


def W(t, type, marks, q, a):
    return dict(t=t, type=type, marks=marks, q=q, a=a)


VARIANT_A = dict(name="A", mcq=[
    M("l23", "Users of a file manager always click **Yes** on \"Replace existing file?\". One day a user replaces a file they meant to keep. What kind of error is this?",
      ["Mistake", "Capture error", "Description error", "Loss of activation"], 1,
      "A frequent, habitual action (confirming) took over in a situation that needed a different response. Undo or a recycle bin reduces the damage."),
    M("l23", "An export takes about **25 seconds**. What is the most appropriate feedback?",
      ["None; the result appears when done", "Changing the cursor to a busy pointer", "A progress bar with time remaining and a Cancel button", "A sound when the export finishes"], 2,
      "Over 10 s is past the limit of attention (H1), so show specific progress, and allow interruption (H3)."),
    M("l23", "Which three factors combine into a **severity rating**?",
      ["Frequency, impact, persistence", "Cost, effort, development time", "Learnability, efficiency, memorability", "Number of evaluators, number of heuristics, number of screens"], 0,
      "Severity = how often × how bad × whether it keeps happening."),
    M("l24", "After the user groups selected boxes B, C and D, which statement is true?",
      ["The group holds deep copies of B, C and D", "B, C and D remain in the model list alongside the group", "The group's children are the same B, C and D objects, and they are removed from the model list", "The iModel selection still contains B, C and D"], 2,
      "Grouping moves the existing objects (by reference) into the new group, removes them from the list, adds the group, and selects the group."),
    M("l24", "When is **ungroup** allowed in the lecture design?",
      ["Whenever any item is selected", "When exactly one item is selected and it has children", "When two or more groups are selected", "Only when the group has no nested groups"], 1,
      "Ungroup applies to a single selected item that has children, and it releases one level."),
    M("l25", "A user draws a line, draws a circle, presses **Undo**, then draws a square. What is on the **redo** stack?",
      ["Draw circle", "Draw line, draw circle", "Draw square", "Nothing"], 3,
      "A new action clears the redo stack, so history stays linear (the grandfather paradox)."),
    M("l25", "How should undo handle **Convert to greyscale**?",
      ["Apply the inverse transformation", "Store the original pixels before converting and restore them on undo (Memento)", "Use baseline + forward undo only for this command", "It can't be undone and should be excluded"], 1,
      "Destructive actions have no inverse. A Memento snapshot restores the original."),
    M("l25", "Whether a mouse drag is recorded as one move or as hundreds of moves is a question of:",
      ["Pervasiveness", "Granularity", "Linearity", "Persistence"], 1,
      "Granularity is the size of one undoable unit."),
    M("l26", "Why does **paste** add deep copies of the clipboard contents, rather than the clipboard objects themselves?",
      ["Deep copies use less memory", "So repeated pastes produce independent objects and the clipboard stays reusable", "Because the system clipboard requires MIME types", "So undo is not needed"], 1,
      "Otherwise two pastes would insert the same object twice, and editing one would change both."),
    M("l26", "In copy-drag, where does the **ghost** object live while dragging?",
      ["In the model", "In the clipboard", "In the iModel", "In the view only, as a local variable"], 2,
      "The ghost is a temporary interaction object (iModel). Only the final copy is added to the model."),
    M("l12", "Which is a rule of the interaction model (iModel)?",
      ["The iModel notifies the model whenever the selection changes", "Only views may call the iModel", "The iModel and the model never communicate", "The iModel replaces the controller"], 2,
      "Controllers and views talk to the iModel, which notifies views via pub-sub. There is no Model–iModel link."),
    M("l09", "In JavaFX, **event filters** run:",
      ["Bottom-up, after handlers", "Top-down, during the capture phase", "Only on the target node", "Only if the event was consumed"], 1,
      "Capture (filters) goes Stage → target. Bubbling (handlers) goes target → Stage."),
    M("l22", "Stove knobs arranged in the same 2×2 layout as the burners are an example of:",
      ["A false affordance", "Natural (full) mapping", "Negative transfer", "A hidden affordance"], 1,
      "A full mapping leaves exactly 1 possible pairing, compared with 24 for an arbitrary layout."),
    M("l17", "Using ID = log2(2D/W), what is the index of difficulty for D = 200 px, W = 25 px?",
      ["3 bits", "4 bits", "8 bits", "16 bits"], 1,
      "2·200/25 = 16, and log2(16) = 4."),
    M("l16", "World width 4000, viewLeft 1000, zoom 2. An object at normX 0.5 appears at screen x =",
      ["1000", "1500", "2000", "3000"], 2,
      "(0.5·4000 − 1000)·2 = 2000."),
], written=[
    W("l23", "short", 5, r"""
For each problem, name the **most relevant heuristic** and give a **fix**:
a) A settings screen offers "Purge local index" with no explanation.
b) The Back button is top-left on some screens and bottom-right on others.
c) Password rules ("8+ characters, 1 digit") appear only after a failed attempt.
d) A 5-minute video export can't be stopped once started.
""", r"""
a) **H2** Match between system and the real world (jargon). Fix: "Clear downloaded search data (frees 120 MB)", with a short explanation.
b) **H4** Consistency and standards. Fix: one consistent location, following the platform convention.
c) **H5** Error prevention, or H6 Recognition rather than recall. Fix: show the rules up front, with a live checklist as the user types.
d) **H3** User control and freedom (interrupt). Fix: a Cancel button, with progress shown (H1).

*Marking: 1 mark per part, plus 1 for fixes that are concrete throughout.*
"""),
    W("l25", "short", 5, r"""
Explain the **reference-management** problem in undo/redo using a concrete sequence of actions, and show how to fix it.
""", r"""
**Sequence:** create box A, move A, undo the move, undo the create, redo the create, redo the move.

**Problem:**
- If `CreateCommand.doIt()` always calls `model.createBox()`, the redo creates a **new** object.
- `MoveCommand` still references the **old** A, which isn't in the model any more.
- So the redone move has no visible effect.

**Fix:** the command keeps its object. On the first `doIt` it creates the box. On redo it **re-adds the same object** (`if (box == null) box = create(); else model.addBox(box);`), and undo removes it without discarding the reference. The same rule applies to group, ungroup, paste and delete.

*Marks:*
- 2 for the sequence and its effect;
- 1 for why (a new object vs the stored reference);
- 2 for the fix.
"""),
    W("l27", "short", 5, r"""
List the **five reasons to animate** a UI given in lecture. Then say which two best justify animating a list that **re-sorts itself** when new data arrives from a server, and why.
""", r"""
**Reasons:**
1. understandable transitions;
2. drawing attention;
3. feedback;
4. teaching how the UI works;
5. branding.

**For the auto-sort**, the best two are:
- **understandable transitions**: rows that move to their new positions keep continuity, so users can follow where an item went;
- **drawing attention**: users notice that something changed.

This addresses the **causality problem** of autonomous changes, where the model changes with no user action.

*Marks: 2.5 for the list (0.5 each), 2.5 for the choice with justification.*
"""),
    W("l13", "short", 5, r"""
Why do GUI controllers need **state machines**? Explain the Event / Context / Side-effect labelling using one transition from the Blob demo.
""", r"""
- **Mouse verbs are overloaded.** The same press, drag or release means different things depending on what happened before and where it happens (select, create, move, cancel).
- A state machine makes that history explicit. The **current state** decides how each event is interpreted, which avoids tangled flags.

**Labelling:** each transition is *Event / Context / Side effect*. Example: Ready —MousePressed / on a blob / select blob→ Moving.
- **Event:** MousePressed.
- **Context:** the pointer is over a blob (as opposed to the background).
- **Side effect:** set the selection in the iModel and save prevX/prevY.

*Marks: 2 for the overloading argument, 3 for the labelled example.*
"""),
    W("l25", "code", 10, r"""
Write a `ColourCommand` that sets the fill colour of **all currently selected items** to one new colour. The items may each have had a **different** colour before. Include the constructor, `doIt()` and `undo()`. The model has `setColour(Groupable, Color)` and `getColour(Groupable)`.
""", r"""
```java
public class ColourCommand implements Command {
    private final BoxModel model;
    private final List<Groupable> items;
    private final Map<Groupable, Color> oldColours = new HashMap<>();
    private final Color newColour;

    public ColourCommand(BoxModel model, List<Groupable> selection, Color newColour) {
        this.model = model;
        this.items = new ArrayList<>(selection);        // snapshot: the selection may change later
        this.newColour = newColour;
        for (Groupable g : items) oldColours.put(g, model.getColour(g));  // capture BEFORE changing
    }
    public void doIt() { for (Groupable g : items) model.setColour(g, newColour); }
    public void undo() { for (Groupable g : items) model.setColour(g, oldColours.get(g)); }
}
// controller: undoManager.execute(new ColourCommand(model, iModel.getSelection(), Color.RED));
```
**Marks:**
- 2 for implementing Command;
- 2 for copying the selection list;
- 3 for storing a colour **per item** before the change;
- 2 for a correct doIt/undo;
- 1 for going through the model (notification).

For groups, `setColour` can recurse into the children. In that case store the leaf colours instead.
"""),
    W("l26", "code", 10, r"""
Write a `PasteCommand` for an app clipboard (`clipboard.getItems()` returns the stored items). It must:
- add deep copies of the clipboard items, offset by (20, 20);
- support **undo and redo** without breaking later commands (e.g. a move of a pasted item);
- update the iModel selection.
""", r"""
```java
public class PasteCommand implements Command {
    private final BoxModel model; private final InteractionModel iModel;
    private final List<Groupable> pasted = new ArrayList<>();

    public PasteCommand(BoxModel m, InteractionModel im, AppClipboard clip) {
        model = m; iModel = im;
        for (Groupable g : clip.getItems()) {            // copy ONCE, at construction
            Groupable c = g.duplicate();
            c.move(20, 20);
            pasted.add(c);
        }
    }
    public void doIt() {                                  // also used for redo: the same objects
        model.addAll(pasted);
        iModel.clearSelection();
        pasted.forEach(iModel::addSelected);
    }
    public void undo() {
        model.removeAll(pasted);
        iModel.clearSelection();
    }
}
```
**Marks:**
- 3 for deep copies via `duplicate()`;
- 3 for creating the copies **once** so redo reuses the same objects (reference management);
- 2 for a correct undo;
- 2 for the iModel selection updates.
"""),
    W("l19", "diagram", 10, r"""
In a drawing app, dragging a shape moves it freely. Holding **Shift** while dragging **constrains the move to the horizontal or vertical axis**, whichever the drag has moved further along. Shift may be pressed or released **mid-drag**, and the cursor should change as soon as Shift goes down.

Draw the state machine using **parallel states** for Shift.
""", r"""
**States:** Ready (start), ShiftReady, Dragging, ShiftDragging.

| From | Event / Context / Side effect | To |
|---|---|---|
| Ready | MousePressed / on shape / select, save start point | Dragging |
| Dragging | MouseDragged / – / move shape freely | Dragging |
| Dragging | MouseReleased / – / – | Ready |
| Ready | KeyPressed Shift / – / axis cursor | ShiftReady |
| ShiftReady | KeyReleased Shift / – / normal cursor | Ready |
| ShiftReady | MousePressed / on shape / select, save start point | ShiftDragging |
| ShiftDragging | MouseDragged / – / move along the dominant axis from the start point | ShiftDragging |
| ShiftDragging | MouseReleased / – / – | ShiftReady |
| Dragging | KeyPressed Shift / – / snap the shape to the dominant axis, axis cursor | ShiftDragging |
| ShiftDragging | KeyReleased Shift / – / move the shape to the free position, normal cursor | Dragging |

**Marks:**
- 2 for the 4 states;
- 4 for the mid-drag Shift transitions;
- 2 for E/C/S labels throughout;
- 2 for side effects that make sense (start point, cursor).
"""),
    W("l24", "diagram", 10, r"""
The model holds `[A, G1, E]`, where G1 → {B, G2} and G2 → {C, D}. The groups use the **pass-to-children** approach.

(a) Draw the tree.
(b) Write the **method-call trace** when the user rotates G1 by θ.
(c) Show the model list and the iModel selection after **ungrouping G1**.
""", r"""
**(a)**
```
model: A   G1    E
           ├ B
           └ G2
              ├ C
              └ D
```
**(b)** Rotate G1 by θ:
- `G1.rotate(θ)` computes `p = G1.getCentre()`;
- then calls `B.rotate(θ, p)` and `G2.rotate(θ, p)`;
- `G2.rotate(θ, p)` calls `C.rotate(θ, p)` and `D.rotate(θ, p)`.

**Every leaf rotates about G1's centre.** G2 forwards the pivot it was given, not its own centre.

**(c)**
- model = **[A, E, B, G2]** (G1 removed; its children appended);
- selection = **[B, G2]**;
- G2 still contains C and D (one level only).

**Marks:**
- 3 for the tree;
- 4 for the trace, including passing the same pivot down;
- 3 for the ungroup result.
"""),
    W("l23", "apply", 10, r"""
A **smart-home lighting app** has these features:
- a room list where each room shows only its name;
- tapping a room opens a slider with no on/off control;
- "Scenes" are created by typing exact device IDs ("LIV-03, LIV-04");
- changes take about 3 s to reach the bulbs, with no indication;
- the delete-scene icon (a trash can) sits right next to the edit icon, and there's no confirmation or undo.

Do a heuristic evaluation: identify **five** problems with heuristic, severity (with justification) and fix.
""", r"""
| Problem | Heuristic | Severity | Fix |
|---|---|---|---|
| The room list doesn't show which lights are on | **H1** | 3: every use; users must open each room | Show on/off state and brightness on each row |
| No on/off control; you must drag the slider to 0 | **H7** Efficiency, **H2** (light switches have on/off) | 2–3: the most frequent action is slow | A toggle beside the slider |
| Scenes need typed device IDs | **H6** Recognition rather than recall, **H2** jargon, **H5** | 3: error-prone; users don't know the IDs | Pick devices from a list with names and room photos |
| 3 s delay with no indication | **H1** | 3: users tap repeatedly, which toggles back | Show "Sending…" immediately on the control, then confirm |
| Delete next to edit, no confirm or undo | **H5** (description slip), **H3** | 3–4: rare, but it destroys work and persists | Move delete into the edit screen; confirm, or "Undo delete" in a snackbar |

*Marks: 2 per problem (heuristic, severity justified, fix).*
"""),
    W("l25", "apply", 10, r"""
You are adding undo to a **spreadsheet**. Its actions are:
- edit a cell;
- sort a range;
- delete a row (which also clears the formulas that referenced it);
- change the selected cell;
- save to disk.

Address the **five undo design issues** and say which actions need a **Memento** or a **compound command**.
""", r"""
- **Pervasiveness:**
  - undoable: cell edits, sorts, row deletes;
  - **selection changes**: usually not on the stack (they would annoy users), which is an accepted iModel inconsistency;
  - **save** is external, so not undoable, but it must not clear the stack.
- **Granularity:** one cell edit = one command, committed on Enter, not per keystroke. A paste into a range = one command.
- **Linearity:** linear; redo is cleared on a new action.
- **Persistence:** e.g. 100 steps within the session; cleared on close.
- **Presentation:** an Undo dropdown listing "Edit B4", "Sort A1:D20", ….

**Special techniques:**
- **Sort is destructive** in practice (the original order is lost), so use a **Memento** of the range, or store the permutation.
- **Delete row** has follow-on actions (formula references become #REF). Use a **compound command**: delete the row plus the changes to the dependent formulas. Undo it in reverse order and restore the same row data.

*Marks: 1 per issue (5), Memento for sort (2), compound for delete with reverse order (3).*
"""),
])

VARIANT_B = dict(name="B", mcq=[
    M("l23", "A user moves a file into the folder **Final_v2** instead of **Final_v3**, which is listed just below it. What kind of error is this?",
      ["Mistake", "Capture error", "Description error", "Mode error"], 2,
      "The intended and actual targets are similar and next to each other. Better differentiation, feedback and undo help."),
    M("l23", "A font menu that shows each font's name in that font best supports:",
      ["H4 Consistency and standards", "H6 Recognition rather than recall", "H8 Aesthetic and minimalist design", "H10 Help and documentation"], 1,
      "Users recognize the look instead of recalling what each font name looks like."),
    M("l23", "Which is a **disadvantage** of heuristic evaluation given in lecture?",
      ["It needs many end users", "It can't be used on sketches", "It doesn't predict overall user satisfaction", "It is expensive and slow"], 2,
      "It is cheap and fast and needs no users. But it can't simulate the real context, doesn't predict satisfaction, and is less credible than user tests."),
    M("l24", "In the Composite pattern used for grouping, `Box` plays which role?",
      ["Component interface", "Leaf", "Composite", "Client"], 1,
      "Groupable = component, Box = leaf, BoxGroup = composite."),
    M("l24", "With **hierarchical** group transforms, what must happen on ungroup?",
      ["Nothing; children already have absolute coordinates", "The children must absorb the group's transform so they stay where they appear", "The group's transform is reset to zero and the children jump back", "The children are deep-copied"], 1,
      "The children are stored relative to the group, so its translation and rotation must be baked into them."),
    M("l25", "**Baseline + forward undo** undoes the last action by:",
      ["Applying its inverse", "Restoring a Memento", "Resetting to the baseline and replaying every logged action except the last", "Popping the redo stack"], 2,
      "It replays actions 1..N−1 from the stored original."),
    M("l25", "A compound command (delete node plus its links) should be undone in:",
      ["The same order as doIt", "Reverse order", "Any order", "Parallel"], 1,
      "Restore the node before the links that reference it."),
    M("l25", "Colour changes (iModel) aren't recorded, but shape creations are. After undoing back past a colour change, a new shape gets the 'wrong' colour. This illustrates:",
      ["Reference management", "Destructive actions", "Not including iModel actions in undo", "Linearity"], 2,
      "The undo time-travel is inconsistent because iModel state wasn't rolled back."),
    M("l26", "Putting HTML, plain text and an image on the clipboard at once addresses which problem?",
      ["Where to store the data", "Data format", "What to do with the data", "Security"], 1,
      "Several formats give each destination the best chance of understanding one."),
    M("l26", "A **shallow** copy of a BoxGroup:",
      ["Duplicates every child recursively", "Shares the same child objects with the original", "Is identical to a reference copy", "Can't be pasted"], 1,
      "Only the top object is new. Its references (children) are shared."),
    M("l27", "JavaFX `AnimationTimer.handle(long now)` is called:",
      ["Once, after a delay", "Every frame, on the JavaFX application thread", "On a background thread, so it needs Platform.runLater", "Only when the mouse moves"], 1,
      "That's why it's preferred over Timer/TimerTask for animation loops."),
    M("l19", "In a long-press state machine, the timer finishing is best described as:",
      ["A device event", "A pseudo-event created by a side effect", "A context condition", "A window event"], 1,
      "A side effect starts the timer, and its completion drives a transition."),
    M("l10", "An HBox holds three children with min widths 100, 150 and 200, and min heights 40, 60 and 30. What is the HBox's min size?",
      ["450 × 130", "450 × 60", "200 × 130", "200 × 60"], 1,
      "HBox: widths sum (450), height = max (60)."),
    M("l11", "Which violates the CMPT 381 MVC rules?",
      ["The controller calls model.addBox()", "The model calls notifySubscribers()", "A mouse handler in the view calls model.addBox() directly", "The view reads model.getBoxes() in draw()"], 2,
      "Events must go to the controller. The view never changes the model."),
    M("l06", "Elements enclosed by a shared border are perceived as a group. Which Gestalt principle is this?",
      ["Proximity", "Similarity", "Common region", "Closure"], 2,
      "The closed contour is perceived as the group boundary."),
], written=[
    W("l23", "short", 5, r"""
Describe the three kinds of **slips** from lecture. For each, give an example in a **messaging app** and a design fix.
""", r"""
- **Capture error:** a frequent action takes over a rare one with the same start.
  - Example: you usually tap the top chat and press Send, but today meant to forward, and sent to the wrong chat.
  - Fix: an "Unsend" option within a few seconds (undo).
- **Description error:** similar, adjacent targets.
  - Example: "Delete for me" vs "Delete for everyone" look alike, or the contacts Sam K. and Sam R.
  - Fix: differentiate the labels and icons, show the recipient's photo, and confirm destructive actions.
- **Loss of activation:** forgetting the goal partway.
  - Example: you open a chat to send an address, read new messages, and forget.
  - Fix: keep a draft visible with a reminder, or show recent context or the path.

*Marks: 1 for each definition (3), 2 for the examples and fixes overall.*
"""),
    W("l26", "short", 5, r"""
Describe the **three possible relationships** between pasted data and its source, with an example of each.
""", r"""
1. **No lasting relationship:** the data is simply copied. Example: pasting plain text from a web page into Notepad.
2. **A link to the source app**, for later editing. Example: a chart embedded in a Word document that opens in Excel when double-clicked.
3. **A live link** that updates when the source changes. Example: a linked spreadsheet range in a slide deck that updates when the spreadsheet is edited.

*Marks: 1 per relationship, plus 2 for good examples.*
"""),
    W("l24", "short", 5, r"""
Why does adding grouping require **polymorphism** in the model? Name the design pattern, its three roles, and the class that plays each role in BoxDemo.
""", r"""
- The model stored `List<Box>`, and a `BoxGroup` isn't a Box. Groups can also contain groups.
- To keep boxes and groups (and nested groups) in one collection and treat them uniformly (move, contains, draw), both must share a type.
- So the model stores `List<Groupable>`.

**Composite pattern:**
- component = **Groupable** (an interface);
- leaf = **Box**;
- composite = **BoxGroup**, which holds a `List<Groupable>` of children and forwards operations to them.

*Marks: 2 for the reason, 1 for naming Composite, 2 for the roles.*
"""),
    W("l20", "short", 5, r"""
Contrast **manual publish-subscribe** with **reactive** notification. Give a JavaFX example of something reactive, and one advantage of each approach.
""", r"""
**Manual:**
- the programmer keeps the subscriber list in the model and calls `notifySubscribers()` after each change (the course's MVC);
- **advantage:** explicit control over when and how often notification happens, and it's portable.

**Reactive:**
- the system provides observable variables, tracks subscribers, detects changes and notifies automatically;
- **advantage:** you can't forget to notify, and there's less boilerplate.

**JavaFX example:** an `ObservableList` given to a `ListView` (adding an item updates the list), or `label.textProperty().bind(...)`.

*Marks: 1.5 each for the descriptions, 1 for the example, 1 for the advantages.*
"""),
    W("l24", "code", 10, r"""
Groups use the **pass-to-children** approach. A `Box` stores its centre `(cx, cy)`, `w`, `h` and `angle` (radians).
- Write `Box.rotate(double rad, double px, double py)`, which rotates the box about the pivot `(px, py)`.
- Write `BoxGroup.rotate(double rad)`.
- Write `BoxGroup.rotate(double rad, double px, double py)`, so that nested groups work.
""", r"""
```java
// Box
public void rotate(double rad, double px, double py) {
    double dx = cx - px, dy = cy - py;
    cx = px + dx * Math.cos(rad) - dy * Math.sin(rad);   // rotate the centre about the pivot
    cy = py + dx * Math.sin(rad) + dy * Math.cos(rad);
    angle += rad;                                        // and turn the box itself
}

// BoxGroup
public void rotate(double rad) {                         // user rotates this group
    double px = (getLeft() + getRight()) / 2, py = (getTop() + getBottom()) / 2;
    rotate(rad, px, py);
}
public void rotate(double rad, double px, double py) {   // called by a parent group
    for (Groupable c : children) c.rotate(rad, px, py); // pass the SAME pivot down
}
```
**Marks:**
- 3 for translate → rotate → translate back on the centre;
- 2 for updating the box's own angle;
- 2 for computing the group centre once;
- 3 for forwarding the same pivot recursively, so nested groups rotate as a unit.
"""),
    W("l25", "code", 10, r"""
Moving the selection must be **one undoable command per drag**. Write the controller's `handlePressed`, `handleDragged` and `handleReleased` for the MOVING behaviour, creating the `MoveCommand` correctly. `undoManager` has `execute(Command)` and `push(Command)` (push records without running). Explain why you use `push` instead of `execute`.
""", r"""
```java
private double startX, startY, prevX, prevY;

public void handlePressed(MouseEvent e) {
    Groupable hit = model.whichItem(e.getX(), e.getY());
    if (hit != null) {
        iModel.select(hit);
        startX = prevX = e.getX(); startY = prevY = e.getY();
        state = State.MOVING;
    }
}
public void handleDragged(MouseEvent e) {
    if (state != State.MOVING) return;
    model.move(iModel.getSelected(), e.getX() - prevX, e.getY() - prevY);  // live feedback
    prevX = e.getX(); prevY = e.getY();
}
public void handleReleased(MouseEvent e) {
    if (state != State.MOVING) return;
    double dx = e.getX() - startX, dy = e.getY() - startY;
    if (dx != 0 || dy != 0)
        undoManager.push(new MoveCommand(model, iModel.getSelected(), dx, dy)); // also clears redo
    state = State.READY;
}
```
**Why `push`:** the model was **already moved** during the drag, for live feedback. Calling `execute` would run `doIt()` again and move it twice. The command only records the total (dx, dy) for undo and redo.

*Marks: 3 for saving the start point, 2 for the live moves, 3 for one command with the total, 2 for the push/execute reasoning.*
"""),
    W("l26", "diagram", 10, r"""
The model starts as **[A, B, C]** and the clipboard is empty. Draw the **model**, **clipboard** and **iModel selection** after each step:
1. select A and B;
2. Copy;
3. move A by (50, 0);
4. Paste;
5. Paste;
6. select C;
7. Cut.

Use A′, A″ and so on for copies. Where is each copy's position?
""", r"""
| Step | Model | Clipboard | Selection |
|---|---|---|---|
| 1 select A, B | [A, B, C] | [] | [A, B] |
| 2 Copy | [A, B, C] | [A′, B′] (deep copies at the original positions) | [A, B] |
| 3 move A | [A (moved), B, C] | [A′, B′] (unchanged: deep copies) | [A, B] |
| 4 Paste | [A, B, C, A″, B″] (copies of A′, B′) | [A′, B′] | [A″, B″] |
| 5 Paste | [A, B, C, A″, B″, A‴, B‴] | [A′, B′] | [A‴, B‴] |
| 6 select C | same | [A′, B′] | [C] |
| 7 Cut | [A, B, A″, B″, A‴, B‴] | [C] | [] |

**Key points:**
- The pasted copies are at A's **original** position (plus any paste offset), **not** the moved one, because Copy took a snapshot.
- Each paste creates **new** objects.
- Cut **moves** C to the clipboard and replaces its contents.

*Marks: about 1.5 per correct step.*
"""),
    W("l13", "diagram", 10, r"""
Draw the state machine for an **edge-creation tool** in a graph editor:
- pressing on a node starts a **temporary edge** that follows the mouse;
- releasing on a **different** node creates the edge;
- releasing anywhere else (the background, or the same node) discards it;
- pressing on the background does nothing.

Say where the temporary edge is stored.
""", r"""
**States:** Ready (start), Linking.

| From | Event / Context / Side effect | To |
|---|---|---|
| Ready | MousePressed / on node N / iModel.startTempEdge(N, x, y) | Linking |
| Ready | MousePressed / on background / – | Ready |
| Linking | MouseDragged / – / update the temp edge's end point to (x, y) | Linking |
| Linking | MouseReleased / on node M ≠ N / model.addEdge(N, M); clear the temp edge | Ready |
| Linking | MouseReleased / on background or on N / clear the temp edge | Ready |

The **temporary edge lives in the iModel** (start node and current end point). It's a **dependent creation**: it is validated on mouse-up before anything enters the model (L15).

*Marks: 2 for the states, 5 for the transitions with E/C/S, 3 for the iModel storage and validation.*
"""),
    W("l26", "apply", 10, r"""
Users can **drag photos from their desktop** into a web photo-album app, and drag photos **between albums** inside the app. Design the drag-and-drop interaction:
- how a drop is recognized;
- feedback during the drag (inside and outside the app);
- drop targets;
- the semantics of drop for each case;
- what happens on an invalid drop.

Relate your design to the clipboard concepts from lecture.
""", r"""
**Recognizing a drag:**
- from the desktop: the OS drag enters the browser window boundary;
- inside the app: press on a photo plus movement past a small threshold, so a click isn't mistaken for a drag.

**Feedback:**
- the cursor changes to "copy" (+) for desktop files, and "move" between albums;
- a translucent thumbnail (ghost) follows the cursor;
- outside the app the OS shows its own drag image.

**Drop targets:**
- **highlight valid albums** on hover (an outline plus "Drop to add 3 photos");
- show invalid areas with a "not allowed" cursor.

**Semantics** (drop = paste + the target's meaning):
- from the desktop = **copy/upload** (the original file stays on disk);
- between albums = **move** by default, or a **copy/link** with a modifier key (Alt), since a photo may belong to several albums.

**Data format:** accept the image MIME types (`image/jpeg`, `image/png`) and reject others with a clear message (H9).

**Invalid drop:** the ghost **animates back** to its origin (feedback and causality), with nothing changed.

**Undo:** "Undo move" or "Undo upload" in a snackbar (H3).

*Marks: 2 for each of the five design areas.*
"""),
    W("l23", "apply", 10, r"""
A university **course-registration page** has these features:
- a single search box that requires exact course codes ("CMPT381");
- the results table shows full sections without marking them as full;
- clicking "Register" on a full section shows "Operation failed (code 17)";
- your registered courses are only visible on a separate page;
- the "Drop" and "Swap" buttons are identical.

Identify **five** problems with heuristic, severity and fix, then name the **one** you'd fix first and why.
""", r"""
| Problem | Heuristic | Severity | Fix |
|---|---|---|---|
| Exact codes required | **H6** Recognition rather than recall, **H7** | 3 | Search by name or keyword, with autocomplete, accepting "CMPT 381" |
| Full sections not marked | **H1** Visibility of system status, **H5** | 3 | Show seats left and a "Full" badge; disable Register or offer the waitlist |
| "Operation failed (code 17)" | **H9** | 3 | "This section is full. Join the waitlist or choose section 02." |
| Registered courses on a separate page | **H6**, **H1** | 2 | A sidebar with the current schedule and conflicts highlighted |
| Drop and Swap identical | **H5** (description slip), **H4** | 4 | Distinct styles; confirm Drop; Swap keeps the seat until the new one succeeds |

**Fix first: Drop vs Swap.** Its severity is highest: it is irreversible, can lose a seat in a full course, and persists. Severity is what sets priority.

*Marks: 1.5 per problem, plus 2.5 for the prioritization reasoning.*
"""),
])

VARIANT_C = dict(name="C", mcq=[
    M("l23", "The error message \"Error 0x80070057\" mainly violates:",
      ["H1 Visibility of system status", "H4 Consistency and standards", "H9 Help users recognize, diagnose and recover from errors", "H10 Help and documentation"], 2,
      "Error messages should use plain language, state the problem precisely and suggest a solution."),
    M("l23", "An email app shows **\"Undo send\"** for 5 seconds after sending. This most directly supports:",
      ["H3 User control and freedom", "H6 Recognition rather than recall", "H8 Aesthetic and minimalist design", "H10 Help and documentation"], 0,
      "A clearly marked exit from an unwanted action. It also helps recover from capture slips."),
    M("l23", "About what proportion of usability problems do **five** evaluators find in a heuristic evaluation?",
      ["35%", "50%", "75%", "100%"], 2,
      "One evaluator finds about 35%; five find about 75%."),
    M("l23", "The two passes in the evaluation period are:",
      ["Novice and expert", "Task-based and element-based", "Paper and digital", "Severity and frequency"], 1,
      "Walk the interaction flow, then inspect specific elements in context."),
    M("l24", "In BoxDemo, clicking on a box that belongs to a group selects:",
      ["Only that box", "The group", "All boxes in the model", "Nothing until you double-click"], 1,
      "Hit testing checks top-level items, so the group is returned."),
    M("l25", "A command object in backward undo must store:",
      ["Only a reference to the model", "Everything needed to perform the action and to reverse it", "A copy of the entire model", "The redo stack"], 1,
      "Each command class is responsible for the information both directions need."),
    M("l25", "Why does `DeleteTextCommand` capture the deleted string in its constructor?",
      ["To print it in the history list", "So undo can re-insert exactly what was removed", "Because Java requires final fields", "To support linear undo"], 1,
      "Once deleted, the text is gone from the model, so the command must save it first."),
    M("l25", "Which is the best way to treat **Send email** with respect to undo?",
      ["Undo it by sending a second email", "Treat it as an external action that can't truly be undone; consider a short send delay instead", "Put it on the redo stack", "Make every other action non-undoable"], 1,
      "Pervasiveness: external actions are outside the model. A delayed send gives a window to cancel."),
    M("l26", "During a copy-drag, the user **releases Ctrl** before releasing the mouse. What happens?",
      ["A copy is pasted at the ghost", "The ghost is deleted and the original box moves to the cursor", "Nothing changes until mouse release", "The drag is cancelled"], 1,
      "Ctrl-Dragging → Dragging: delete the ghost, move the box (a normal move)."),
    M("l26", "Where should `duplicate()` be declared and implemented?",
      ["Only in BoxGroup", "Only in the controller", "Declared in Groupable; implemented in Box and BoxGroup", "In the clipboard class"], 2,
      "It's polymorphic. BoxGroup's version recurses into its children."),
    M("l27", "Which is **not** one of the lecture's reasons to animate a UI?",
      ["Draw attention", "Provide feedback", "Slow down expert users so they make fewer errors", "Make transitions understandable"], 2,
      "The five reasons are transitions, attention, feedback, teaching and branding."),
    M("l27", "\"Slow in, slow out\" means:",
      ["Animations should be long", "Movement accelerates at the start and decelerates at the end", "Objects deform on impact", "A small movement precedes the main action"], 1,
      "Easing. The other options describe squash and stretch, and anticipation."),
    M("l18", "Objects are drawn from the start of a list to its end. To select the visually top object under the mouse, hit-test:",
      ["From the start of the list and return the first hit", "From the end of the list and return the first hit", "Only the first item", "By sorting alphabetically"], 1,
      "Reverse drawing order: the last-drawn object is on top."),
    M("l14", "In JavaFX, using `Circle` and `Rectangle` nodes is an example of:",
      ["Immediate mode", "Retained mode", "The pixel model only", "Colour-mapped graphics"], 1,
      "Shape objects are kept and repainted by the toolkit, and get events and hit testing."),
    M("l05", "During a task walkthrough, after you find a problem you should:",
      ["Stop and redesign before continuing", "Record it, assume it is fixed, and continue", "Ask a real user to try it", "Rate its severity from 0 to 4"], 1,
      "Continue through the whole task so you find the later problems too."),
], written=[
    W("l23", "short", 5, r"""
In a to-do app, pressing **Delete** on a selected list item removes it at once, with **no confirmation and no undo**. Name the heuristic(s) violated and give a **severity rating justified with all three factors**. Suggest a fix.
""", r"""
**Heuristics:**
- **H3** User control and freedom (no exit or undo);
- **H5** Error prevention (an easy slip: Delete pressed while thinking focus was in a text field, a mode error or description slip).

**Severity 3** (major):
- **frequency:** any user can hit it, and Delete is a common key;
- **impact:** permanent loss of data the user cares about;
- **persistence:** it can happen repeatedly; users can't learn around it except by being careful.

A 4 is defensible if the list holds important data.

**Fix:** an "Item deleted · Undo" snackbar (preferred: it doesn't slow normal use), or a trash folder. Avoid a confirmation on every delete, which leads to capture errors.

*Marks: 1 for the heuristics, 3 for the severity with all three factors, 1 for the fix.*
"""),
    W("l25", "short", 5, r"""
Explain **baseline + forward undo**. Trace it on a text model, starting empty, with actions `insert(0,"cat")`, `insert(3,"s")`, `delete(0,1)`, showing the result of undoing the last action. Give two limitations.
""", r"""
**How it works:** store the original model (the baseline) plus a log of every action. To undo the last action, reset to the baseline and replay all logged actions except the last.

**Trace:**
1. "" → `insert(0,"cat")` → "cat"
2. `insert(3,"s")` → "cats"
3. `delete(0,1)` → "ats"

**Undo of #3:** reset to "" and replay #1 and #2, giving **"cats"**.

**Limitations (any two):**
- the whole model is rebuilt every time, which is slow with long logs;
- many logged actions may have no lasting effect;
- every model method must log itself.

Checkpoints help.

*Marks: 2 for the explanation, 2 for the trace, 1 for the limitations.*
"""),
    W("l26", "short", 5, r"""
Why does an app clipboard hold a **collection** even when it isn't a multi-clipboard? Compare **Cut** and **Copy** in terms of what changes in the model, the clipboard and the iModel.
""", r"""
**Why a collection:** a **multiple selection** is cut or copied as a unit, so the clipboard must hold several items at once.

| | Model | Clipboard | iModel |
|---|---|---|---|
| **Cut** | Selected items **removed** | Holds those items (moved in) | Selection cleared |
| **Copy** | Unchanged | Holds **deep copies** of the selection | Unchanged |

Both replace the previous clipboard contents.

*Marks: 1 for the reason, 4 for the comparison.*
"""),
    W("l22", "short", 5, r"""
Define **positive** and **negative transfer**, with a GUI example of each. Give one **population stereotype** that differs between cultures, and explain why it matters for design.
""", r"""
- **Positive transfer:** previous learning helps.
  - Example: Ctrl-C / Ctrl-V work the same in a new editor, or a pinch-to-zoom gesture learned in Photos works in Maps.
- **Negative transfer:** previous learning conflicts.
  - Example: a calculator app that looks like a real calculator but applies operator precedence differently, or a "Back" button that undoes instead of navigating.
- **Population stereotype:** a light switch **down = off in North America but on in the UK**. Taps: clockwise = on in North America, off in the UK.
  - **Why it matters:** a mapping that's "natural" for one culture causes errors for another. Designers must know the target population, or use unambiguous labels and feedback.

*Marks: 1.5 per transfer type, 2 for the stereotype and its implication.*
"""),
    W("l26", "code", 10, r"""
Write a `CutCommand` with `doIt()` and `undo()` for an app with a model, an iModel and an `AppClipboard` (`getItems()` / `setItems(List<Groupable>)`). Requirements:
- cut removes the selected items and places them on the clipboard;
- undo restores the items to the model **at their original Z positions**, reselects them, and **restores the previous clipboard contents**;
- redo works.
""", r"""
```java
public class CutCommand implements Command {
    private final BoxModel model; private final InteractionModel iModel; private final AppClipboard clip;
    private final List<Groupable> items;
    private final Map<Groupable, Integer> zIndex = new HashMap<>();
    private List<Groupable> oldClip;

    public CutCommand(BoxModel m, InteractionModel im, AppClipboard c) {
        model = m; iModel = im; clip = c;
        items = new ArrayList<>(im.getSelection());
    }
    public void doIt() {
        oldClip = new ArrayList<>(clip.getItems());        // so undo can restore the clipboard
        for (Groupable g : items) zIndex.put(g, model.indexOf(g));
        model.removeAll(items);
        clip.setItems(items);
        iModel.clearSelection();
    }
    public void undo() {
        items.stream()
             .sorted(Comparator.comparingInt(zIndex::get))  // re-insert in ascending index order
             .forEach(g -> model.insertItem(zIndex.get(g), g));
        clip.setItems(oldClip);
        iModel.clearSelection();
        items.forEach(iModel::addSelected);
    }
}
```
**Marks:**
- 2 for copying the selection;
- 2 for saving the Z indices before removal;
- 2 for re-inserting the **same** objects in ascending index order (so the indices stay valid);
- 2 for saving and restoring the old clipboard;
- 2 for the iModel updates.
"""),
    W("l18", "code", 10, r"""
`Disc` has an `int z` field, and the model keeps a `List<Disc> discs` and an `int nextZ`. Write the model methods:
- `whichDisc(x, y)`, which returns the **visually top** disc under the point;
- `bringToFront(Disc d)`;
- `getDrawOrder()`, which the view uses to draw back to front.

Explain why a forward loop that returns the first hit is wrong.
""", r"""
```java
public Disc whichDisc(double x, double y) {
    List<Disc> order = getDrawOrder();
    for (int i = order.size() - 1; i >= 0; i--)            // front to back
        if (order.get(i).contains(x, y)) return order.get(i);
    return null;
}
public void bringToFront(Disc d) {
    d.z = nextZ++;                                          // highest z = front
    notifySubscribers();
}
public List<Disc> getDrawOrder() {
    List<Disc> copy = new ArrayList<>(discs);
    copy.sort(Comparator.comparingInt(d -> d.z));          // back (low z) to front (high z)
    return copy;
}
```
**Why the forward loop is wrong:** objects drawn later appear **on top**. Looping from the start returns the first, **bottom-most** match, so the user selects a disc hidden underneath the visible one.

*Marks: 3 for the reverse hit test, 2 for bringToFront with nextZ, 2 for the draw order, 3 for the explanation.*
"""),
    W("l25", "diagram", 10, r"""
Draw the undo and redo stacks after each action, and the model after the final step:
**create A, create B, group A+B → G, move G (+10, 0), undo, undo, redo, ungroup G, undo**.

State which command objects are reused, and why that matters.
""", r"""
| Step | Undo stack | Redo stack | Model |
|---|---|---|---|
| create A | [cA] | [] | [A] |
| create B | [cA, cB] | [] | [A, B] |
| group | [cA, cB, gG] | [] | [G{A, B}] |
| move G | [cA, cB, gG, mG] | [] | [G moved] |
| undo | [cA, cB, gG] | [mG] | [G at its original position] |
| undo | [cA, cB] | [mG, gG] | [A, B] |
| redo | [cA, cB, gG] | [mG] | [G{A, B}] (the **same** G object) |
| ungroup G | [cA, cB, gG, uG] | **[]** (mG discarded) | [A, B] |
| undo | [cA, cB, gG] | [uG] | [G{A, B}] (the same G again) |

**Reuse:** the redo of `gG` must re-add the **same G object**, not a new group. Otherwise `mG` (if it were redone) or `uG` would refer to a G that isn't in the model, and nothing would happen. This is reference management.

*Marks: 6 for the stack trace (including the redo cleared at ungroup), 2 for the model states, 2 for the reuse explanation.*
"""),
    W("l12", "diagram", 10, r"""
A **calendar app** has a **month view** and a **day view** side by side. Selecting an event in either view highlights it in both. Dragging an event in the day view changes its time. Draw the MVC + iModel architecture. Label every arrow, and list the fields in the model and the iModel.
""", r"""
**Classes:** CalendarModel, CalendarIModel, MonthView, DayView, Controller (or one controller per view).

- **CalendarModel:** a list of events (title, start, end, colour). Public API: `addEvent`, `moveEvent(e, newStart)`, `deleteEvent`.
- **CalendarIModel:**
  - `selectedEvent`;
  - `visibleMonth` and `visibleDay` (the viewport-like state);
  - `dragPreview` (a temporary time shown while dragging);
  - the current tool or mode.

**Arrows:**
- User → views' handlers → **Controller**.
- Controller → Model: `moveEvent` (on release).
- Controller → iModel: `setSelected`, `setDragPreview`, `setVisibleDay`.
- Model → MonthView and DayView: **notify (publish-subscribe)**.
- iModel → MonthView and DayView: **notify (publish-subscribe)**.
- Views → Model and iModel: **read** (dashed).
- Views → User: present.

**There is no Model ↔ iModel arrow.** Selecting in either view sets `iModel.selectedEvent`, and both views redraw with the highlight.

*Marks: 3 for the correct fields per class, 5 for the arrows and labels, 2 for no Model–iModel link and both views subscribing to both.*
"""),
    W("l27", "apply", 10, r"""
A shared **Kanban board** updates live: when teammates move cards, cards on your screen **jump** between columns, and you sometimes lose track of what changed. Propose an animation and feedback design, and explain how you'd implement it within MVC.
""", r"""
**Problem:** **autonomous changes** (from other users) break **causality**. The display jumps without your action, so you miss the change (a gulf of evaluation, H1).

**Design:**
- **Animate moves:** the card slides from its old column to its new one over about 300 ms with **slow in, slow out**. Continuity shows where it went.
- **Draw attention:** a brief highlight or glow on changed cards that fades out, plus the teammate's avatar ("Sam moved this").
- **Insertions and removals:** fade or expand in, and collapse out, so other cards shift smoothly instead of jumping.
- **Don't disrupt the user:** if the card is the one *you* are dragging or editing, defer or merge the remote change and show a notice.

**MVC implementation:**
- network updates change the **model**;
- the controller (or an animator) records each card's **old and new positions in the iModel** and starts an **AnimationTimer**;
- every tick (a pseudo-event) updates the interpolated display positions in the iModel;
- the views redraw on notification, and the timer stops at t = 1.

*Marks: 3 for causality reasoning, 4 for design choices tied to the animation reasons and principles, 3 for an MVC implementation using timer ticks.*
"""),
    W("l24", "apply", 10, r"""
You are designing **grouping and copy/paste** for a slide editor. Users group shapes, nest groups, copy and paste them, and undo everything. Specify:
a) the data structure;
b) what group and ungroup do to the model and iModel;
c) how copy and paste handle nested groups;
d) which commands are needed for undo, and the reference rule they must follow.
""", r"""
a) **Composite:** `Groupable` (interface: contains, move, rotate, bounds, `duplicate`, draw), `Shape` (leaf) and `Group` (composite with `List<Groupable>` children). The model stores `List<Groupable>` in Z-order.

b) **Group:**
- the model creates a Group, moves the selected items into it (by reference), removes them from the list, and appends the group;
- the iModel selects the group.

**Ungroup** (exactly one selected item with children):
- the model removes the group and adds its children;
- the iModel selects the children;
- it releases one level only.

c) **Copy** puts `duplicate()` copies on the clipboard. `Group.duplicate()` **recursively** duplicates its children, so nested groups are fully deep-copied. **Paste** duplicates again (with an offset) so each paste is independent, and selects the pasted items.

d) **Commands:** GroupCommand, UngroupCommand, PasteCommand, CutCommand, MoveCommand (one per drag), DeleteCommand.
- **Rule: reuse the same objects** on redo and undo. The group object made on the first group, and the copies made on the first paste, are kept in the command and re-added, so later commands' references stay valid.
- New actions clear the redo stack.

*Marks: 2.5 per part.*
"""),
])

MOCKS = [VARIANT_A, VARIANT_B, VARIANT_C]
