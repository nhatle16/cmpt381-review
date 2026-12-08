"""Practice questions: diagramming and apply-your-knowledge."""

DIAGRAM = [
    dict(t="l26", type="diagram", q=r"""
Draw a state machine for **copy-drag with cancel**:
- dragging a box moves it;
- holding **Ctrl** during a drag drags a ghost copy instead;
- pressing **Escape** at any point during either kind of drag cancels it. The original returns to where it started and any ghost is removed.

Label every transition Event / Context / Side effect.
""", a=r"""
**States:** Ready (start), Dragging, Ctrl-Ready, Ctrl-Dragging.

| From | Event / Context / Side effect | To |
|---|---|---|
| Ready | MousePressed / on box / select box, save origin | Dragging |
| Dragging | MouseDragged / – / move box | Dragging |
| Dragging | MouseReleased / – / unselect | Ready |
| Dragging | KeyPressed Esc / – / move box back to origin, unselect | Ready |
| Ready | KeyPressed Ctrl / – / change cursor | Ctrl-Ready |
| Ctrl-Ready | KeyReleased Ctrl / – / change cursor | Ready |
| Ctrl-Ready | MousePressed / on box / save origin, create ghost | Ctrl-Dragging |
| Ctrl-Dragging | MouseDragged / – / move ghost | Ctrl-Dragging |
| Ctrl-Dragging | MouseReleased / – / add copy at ghost, delete ghost | Ctrl-Ready (or Ready, as on the slides) |
| Ctrl-Dragging | KeyPressed Esc / – / delete ghost | Ctrl-Ready |
| Dragging | KeyPressed Ctrl / – / box back to origin, create ghost | Ctrl-Dragging |
| Ctrl-Dragging | KeyReleased Ctrl / – / delete ghost, move box to cursor | Dragging |

**Marking points:**
- 4 states;
- Esc edges from **both** drag states;
- the side effects restore the origin or delete the ghost;
- E/C/S on every arrow;
- the start state marked.

After Esc the mouse button is still down, so a later MouseReleased in Ready / Ctrl-Ready is simply ignored.
"""),
    dict(t="l19", type="diagram", q=r"""
On a touchscreen list:
- a **tap** opens an item;
- a **drag** scrolls the list;
- a **long press (600 ms)** opens a context menu. Lifting the finger on a menu option runs it; lifting it elsewhere closes the menu.

A press that moves more than 10 px before the timer finishes becomes a scroll. Draw the state machine.
""", a=r"""
**States:** Idle (start), Pressing, Scrolling, MenuOpen.

| From | Event / Context / Side effect | To |
|---|---|---|
| Idle | TouchDown / on item / save point, start 600 ms timer | Pressing |
| Idle | TouchDown / on background / save point | Scrolling |
| Pressing | TouchMove / moved ≤ 10 px / – | Pressing |
| Pressing | TouchMove / moved > 10 px / stop timer | Scrolling |
| Pressing | TouchUp / – / stop timer, open item | Idle |
| Pressing | Timer finished / – / show context menu (haptic buzz) | MenuOpen |
| Scrolling | TouchMove / – / scroll by dy | Scrolling |
| Scrolling | TouchUp / – / – | Idle |
| MenuOpen | TouchMove / – / highlight option under finger | MenuOpen |
| MenuOpen | TouchUp / on option / run option, close menu | Idle |
| MenuOpen | TouchUp / not on option / close menu | Idle |

Key ideas:
- the **timer is a pseudo-event** started by a side effect;
- the **movement threshold is context**;
- touch has **no tracking state**, so everything starts from TouchDown.
"""),
    dict(t="l19", type="diagram", q=r"""
Draw a state machine that **creates a node on double-click on the background** (second press within 300 ms). A single click on the background clears the selection. Pressing on a node selects it and starts a move.
""", a=r"""
**States:** Ready (start), Wait1 (after the first click), Wait2 (second press down), Moving.

| From | Event / Context / Side effect | To |
|---|---|---|
| Ready | MousePressed / on node / select node | Moving |
| Moving | MouseDragged / – / move selected | Moving |
| Moving | MouseReleased / – / – | Ready |
| Ready | MousePressed / on background / start 300 ms timer | Wait1 |
| Wait1 | MouseReleased / – / – | Wait1 |
| Wait1 | MouseDragged / – / stop timer, clear selection | Ready |
| Wait1 | Timer finished / – / clear selection (it was a single click) | Ready |
| Wait1 | MousePressed / – / – | Wait2 |
| Wait2 | MouseReleased / – / stop timer, create node at point | Ready |
| Wait2 | Timer finished / – / – | Ready |

A design point worth saying: the single-click action (clear selection) is **delayed until the timeout**, because you can't know yet whether it's a double-click.
"""),
    dict(t="l13", type="diagram", q=r"""
Draw the controller state machine for an editor where:
- pressing on an item selects it (Shift-press adds it to the selection) and dragging moves **all** selected items;
- pressing on the background starts a **rubber band**, and releasing selects the items inside it.
""", a=r"""
**States:** Ready (start), Dragging, RubberBanding.

| From | Event / Context / Side effect | To |
|---|---|---|
| Ready | MousePressed / on unselected item, no Shift / clear selection, select item, save prev | Dragging |
| Ready | MousePressed / on unselected item, Shift / add item to selection, save prev | Dragging |
| Ready | MousePressed / on selected item / save prev | Dragging |
| Dragging | MouseDragged / – / move all selected by dX, dY | Dragging |
| Dragging | MouseReleased / – / – | Ready |
| Ready | MousePressed / on background / (no Shift: clear selection), create band in iModel | RubberBanding |
| RubberBanding | MouseDragged / – / resize band | RubberBanding |
| RubberBanding | MouseReleased / – / select items inside band, remove band | Ready |

The selection and the band live in the **iModel**. The view draws the band as a dashed rectangle.
"""),
    dict(t="l24", type="diagram", q=r"""
The model's items are `[A, B, C, D, E]`.
1. The user selects B and C and groups them (group G1).
2. Then selects G1 and D and groups them (group G2).
3. Then ungroups G2.

Draw the **model list**, the **group trees** and the **iModel selection** after each step.
""", a=r"""
| After | model.items | Trees | iModel.selection |
|---|---|---|---|
| start | [A, B, C, D, E] | – | [B, C] (before grouping) |
| group → G1 | [A, D, E, G1] | G1 → {B, C} | [G1] |
| group → G2 | [A, E, G2] | G2 → {G1 → {B, C}, D} | [G2] |
| ungroup G2 | [A, E, G1, D] | G1 → {B, C} | [G1, D] |

**Points:**
- groups are **appended**, so they go on top of the Z-order;
- children are the **same objects** (references);
- ungroup removes **one level** only, so G1 survives;
- the selection becomes the children.
"""),
    dict(t="l25", type="diagram", q=r"""
Draw the undo and redo stacks after each action:
**create A, create B, group A+B (G), move G, undo, undo, create C, undo, redo**.

What happens to "move G" and to "group" in this sequence?
""", a=r"""
| Step | Undo stack (top right) | Redo stack (top right) |
|---|---|---|
| create A | [cA] | [] |
| create B | [cA, cB] | [] |
| group A+B | [cA, cB, gAB] | [] |
| move G | [cA, cB, gAB, mG] | [] |
| undo | [cA, cB, gAB] | [mG] |
| undo | [cA, cB] | [mG, gAB] |
| create C | [cA, cB, cC] | **[]** |
| undo | [cA, cB] | [cC] |
| redo | [cA, cB, cC] | [] |

"group" and "move G" were on the redo stack when "create C" happened, so they were **discarded**. They can't be redone, because history is linear. A and B are back as separate items.
"""),
    dict(t="l09", type="diagram", q=r"""
A window has a toolbar row across the top with three buttons (New, Open, Save). Below it, a left sidebar holds a list and a "Filter" text field stacked vertically. To the right of the sidebar is a canvas. A status label runs along the bottom.

Draw a plausible **containment hierarchy** using JavaFX containers, and the **event path** for a click on Save.
""", a=r"""
```
Stage
 └ Scene
    └ BorderPane (root)
       ├ top:    HBox (toolbar) ─ Button New, Button Open, Button Save
       ├ left:   VBox (sidebar) ─ ListView, TextField "Filter"
       ├ center: Pane ─ Canvas
       └ bottom: Label (status)
```
**Event path for a click on Save:** Stage → Scene → BorderPane → HBox → Button Save.
- **Capture (filters)** runs down that path.
- **Bubble (handlers)** runs back up: Save → HBox → BorderPane → Scene → Stage.
- Siblings (New, Open, the VBox, the Canvas) are **not** on the path.
"""),
    dict(t="l12", type="diagram", q=r"""
Draw the MVC + iModel architecture for a diagram editor with **two views** (main canvas and minimap) and **one controller**. Label every arrow with what flows along it. Include the **user**.
""", a=r"""
**Boxes:** User, Controller, Model, iModel, MainView, MiniView.

**Arrows:**
- User → (input events via the views' handlers) → **Controller**.
- Controller → **Model**: calls its public API (addNode, moveNode).
- Controller → **iModel**: setSelection, setViewport, setGhost.
- Model → MainView and MiniView: **notify (publish-subscribe)**.
- iModel → MainView and MiniView: **notify (publish-subscribe)**.
- Views → Model and iModel: **read** (dashed arrows: getNodes, getSelection, getViewport).
- Views → User: present (draw).

**Must show:**
- **no arrow between the Model and the iModel**;
- the controller has **no reference to the views**;
- **both** views subscribe to **both** models.

The minimap reads the viewport from the iModel, so dragging in the minimap goes Controller → iModel.setViewport → both views.
"""),
    dict(t="l22", type="diagram", q=r"""
Draw Norman's **gulfs of execution and evaluation** for this scenario: a user wants to turn on "dark mode" in an unfamiliar app. Put one concrete design feature on each gulf that would narrow it.
""", a=r"""
**Diagram:** User (goal: "dark mode on") on the left, System on the right.
- **Top arrow, user → system: gulf of execution.** Goal → intention ("find a setting") → action specification ("Settings → Appearance → Dark") → execution (click).
  - Narrow it with a **visible moon icon in the toolbar** (a signifier and affordance), or a setting labelled "Dark mode" in user language (H2) with a natural toggle mapping.
- **Bottom arrow, system → user: gulf of evaluation.** Perception → interpretation → evaluation ("did it work?").
  - Narrow it with **immediate visible feedback**: the theme changes at once with a short fade, and the toggle shows ON (H1).
"""),
    dict(t="l10", type="diagram", q=r"""
An HBox is 1000 px wide and contains three children:
- X: pref 200, max 250;
- Y: pref 200, max ∞;
- Z: pref 200, max 300.

They start at their preferred widths. Show each round of the extra-width allocation, and the final widths.
""", a=r"""
**Extra = 1000 − 600 = 400.**

- **Round 1:** canGrow = {X, Y, Z}, share = 400/3 ≈ 133.3.
  - X would reach 333 > 250, so cap X at 250. It uses 50, leaving 350.
  - Z would reach 333 > 300, so cap Z at 300. It uses 100, leaving 250.
- **Round 2:** canGrow = {Y}, share = 250. Y = 200 + 250 = 450. Nothing exceeds its max, so we're done.

**Final: X = 250, Y = 450, Z = 300** (total 1000).
"""),
]

APPLY = [
    dict(t="l23", type="apply", q=r"""
A city launches a **parking-meter app**:
1. The first screen asks for the licence plate in a single text field labelled "VRN".
2. After "Pay" is tapped, the screen stays the same for about 12 seconds before showing "Success".
3. The time selector is a free-text field ("enter minutes").
4. There is no way to extend a session from the confirmation screen; users must start over.
5. Error message on card decline: "ERR_402_TXN".
6. The "End session" and "Extend session" buttons are identical and adjacent.

Do a **heuristic evaluation**. For each problem, give the heuristic(s), a severity (0–4) with justification, and a fix.
""", a=r"""
| # | Heuristic(s) | Severity | Fix |
|---|---|---|---|
| 1 "VRN" | **H2** Match the real world (jargon) | 2: everyone sees it, but they can work it out; minor | Label it "Licence plate", with an example like "ABC 123" |
| 2 12-second silence | **H1** Visibility of system status (over 10 s with no feedback) | 3: every payment; users may tap again or leave (double charges) | Show "Processing payment…" with a progress indicator immediately; disable the button |
| 3 free-text minutes | **H5** Error prevention; **H6** Recognition rather than recall | 3: frequent; invalid or huge values cause errors or overcharges | A stepper or preset choices (15/30/60 min) with min/max constraints, showing the cost |
| 4 no extend from confirmation | **H3** User control and freedom; **H7** Efficiency | 3: frequent for regular users; a costly redo of every step | Add "Extend" on the confirmation and the active-session screen |
| 5 "ERR_402_TXN" | **H9** Recognize, diagnose and recover from errors | 3: blocks payment; the user doesn't know what to do | "Your card was declined. Try another card or check your bank." with a retry |
| 6 identical adjacent buttons | **H5** (description slips); **H4** | 4: ending a session by mistake can lead to a ticket; persistent | Separate them, use distinct colours and icons, and confirm "End session" (or allow undo) |

**Marking:**
- correct heuristic numbers and names;
- severity justified using frequency, impact and persistence;
- concrete fixes tied to the heuristic.
"""),
    dict(t="l23", type="apply", q=r"""
An online exam system's **submit page** has these features:
- a large "Submit" button at the bottom of a long page;
- a small "Save draft" link at the top;
- **no confirmation** on Submit;
- a countdown timer that only appears on the first question's page;
- answered and unanswered questions look the same in the question list.

Identify **four** usability problems. Name the heuristic and give a severity for each, and suggest a redesign that addresses all four.
""", a=r"""
1. **No confirmation on an irreversible Submit.**
   - **H5** Error prevention and **H3** User control and freedom.
   - Severity **4**: irreversible, it can happen to anyone, and the cost is an exam.
   - Fix: a confirmation dialog listing unanswered questions, or a short "undo submit" window.
2. **Timer visible only on page 1.**
   - **H1** Visibility of system status.
   - Severity **3**: affects everyone, all the time, and causes time-outs.
   - Fix: a persistent timer in the header, with a warning at 5 minutes.
3. **Answered and unanswered look identical.**
   - **H6** Recognition rather than recall, and H1.
   - Severity **3**: students must remember what they've done and may miss questions.
   - Fix: status markers (✓ answered, ○ blank, ⚑ flagged) in the question list.
4. **Save draft is a tiny link far from Submit.**
   - **H4** Consistency (inconsistent action styling), **H7**; Fitts' law (small and distant).
   - Severity **2**.
   - Fix: give both actions consistent button styles in a sticky footer, with autosave and its status shown (H1).

**Redesign summary:**
- a sticky header with the timer and question navigator (with status);
- autosave with a "Saved 10 s ago" indicator;
- a sticky footer with Save and Submit;
- Submit opens a review-and-confirm screen.
"""),
    dict(t="l25", type="apply", q=r"""
You are adding undo to a **photo-editing app**. Its actions are:
- crop;
- apply a filter (sepia, blur);
- adjust brightness with a slider;
- select a region;
- rename the file;
- export to disk.

Address each of the **five undo design issues** for this app, and say which actions need special techniques.
""", a=r"""
- **Pervasiveness:**
  - Undoable: crop, filters, brightness, **and region selection**. Selections can be complex and costly to recreate (the H3 example from lecture).
  - Rename: undoable or reversible by hand.
  - **Export** is external and can't be "unsent". Exclude it, but don't let it block undo of the edits.
- **Granularity:**
  - A brightness **slider drag = one command** (record the start value on press and the end value on release), not hundreds.
  - Each filter application = one command.
- **Linearity:** linear (a stack). Redo is cleared after a new action. Optionally, a non-destructive layer stack lets users toggle individual filters later.
- **Persistence:** e.g. the last 50 steps in a session, since snapshots are memory-heavy. Optionally save history with the project file.
- **Presentation:** a **History panel** listing actions ("Crop", "Sepia", "Brightness +12"). Click an entry to jump there. The Edit menu shows "Undo Sepia".

**Special techniques:**
- **crop, blur and sepia are destructive.** Use **Memento** (snapshot the affected pixels before the action).
- **Brightness** may have an approximate inverse, but clipping loses data, so a snapshot is safer.
- Selection is **iModel state**. Put it on the stack deliberately, or explain the inconsistency.
"""),
    dict(t="l25", type="apply", q=r"""
In a **graph editor**, deleting a node also deletes every edge attached to it. After deleting node N (which had edges e1 and e2), the user presses **undo** and then **redo**. Design the command(s) so that both work correctly, and explain the order of operations.
""", a=r"""
Use a **compound command** for the **follow-on actions**:

```java
CompoundCommand del = new CompoundCommand();
for (Edge e : model.edgesOf(n)) del.add(new DeleteEdgeCommand(model, e));  // edges first
del.add(new DeleteNodeCommand(model, n));
undoManager.execute(del);
```
- **doIt order:** delete e1, delete e2, then delete N. The edges go first so there are never dangling edges.
- **undo order: reverse**. Restore N, then e2, then e1. The edges reference N, so N must exist first.
- **References:**
  - each sub-command keeps the **same** Edge and Node objects, so redo re-adds them rather than creating new ones;
  - other commands (e.g. a later "move N") stay valid.
- Each `DeleteEdgeCommand` stores the edge, including its endpoints. Restoring the same object brings them back.
"""),
    dict(t="l26", type="apply", q=r"""
A **music-notation app** lets users copy a selection of notes. Users want to paste into:
- (a) the same app;
- (b) an email;
- (c) a separate audio workstation (DAW) that understands MIDI.

Design the copy operation: what formats go on the clipboard, and which clipboard is used?
""", a=r"""
**Copy places several formats at once**, so each destination picks the richest one it understands:
1. **The app's own format** (serialized notes with pitch, duration, voice, articulations) under a custom type such as `application/x-notation`. This gives a lossless paste within the app (a). It could also go on an **app clipboard** holding deep copies of the note objects, which avoids conversion.
2. **`audio/midi` (MIDI data)**, which the DAW (c) understands. It loses notation-only details (slurs, layout).
3. **An image (PNG/SVG of the rendered staff)** and/or **plain text** (e.g. "C4 q, E4 q, G4 h") for email (b).

The **system clipboard** is needed for (b) and (c), since they are other applications.

**Relationship to the source (problem 3):** a plain paste has no relationship. A "paste as link" in the DAW could keep a live link that updates when the score changes.
"""),
    dict(t="l24", type="apply", q=r"""
A student implements copy/paste for groups with this `duplicate()`:

```java
public Groupable duplicate() {          // in BoxGroup
    BoxGroup twin = new BoxGroup();
    twin.children = this.children;
    return twin;
}
```
The user copies group G (children B and C), pastes twice, moves the second pasted group, and then ungroups the first pasted group. Describe what the user sees, explain why, and fix it.
""", a=r"""
**What happens:**
- Both pasted groups (and the original G) **share the same children list**, holding the same B and C objects.
- Moving the second pasted group moves B and C, so **all three groups appear to move**. They are drawn on top of each other.
- Ungrouping the first pasted group adds the **same** B and C to the model list. They now appear several times (the original group, the other copy, and as top-level items), so selection and dragging behave strangely.

**Why:** it's a **shallow copy**. Only the group object is new.

**Fix (deep copy):**
```java
public Groupable duplicate() {
    BoxGroup twin = new BoxGroup();
    for (Groupable c : children) twin.addChild(c.duplicate());   // recursive
    return twin;
}
```
And `Box.duplicate()` returns `new Box(x, y, w, h, colour)`.
"""),
    dict(t="l27", type="apply", q=r"""
A **file-sync app** shows a list of files. Files are added, removed and re-sorted by a **background sync process**. Users complain that "things jump around and I don't know what changed". Propose where animation would help, and justify it with lecture concepts.
""", a=r"""
**Problem:** **autonomous changes** break **causality**. The model changes without user input, so the display jumps and users miss it or are confused (a gulf of evaluation).

**Animations:**
- **New files:** fade or slide in, with a brief highlight that fades out. This draws attention and gives feedback.
- **Removed files:** collapse or fade out instead of vanishing, so the user sees what left.
- **Re-sorting:** animate rows **moving** from old to new positions, with **slow in, slow out** easing. Continuity links the before and after states.
- **Sync status:** a subtle spinner or progress indicator (H1).

**Implementation in MVC:**
- the sync process updates the model;
- an **AnimationTimer** (timer-tick pseudo-events) interpolates display positions held in the iModel;
- the views redraw through normal notification.

**Keep durations short** (about 200–400 ms) so the animations don't slow down frequent use.
"""),
    dict(t="l23", type="apply", q=r"""
A **microwave** has a numeric keypad and four unlabelled buttons in a row: Start, Stop/Clear, +30 s and Power level. All four look identical. Analyse it using **Norman's concepts** (L22) and **two heuristics** (L23), and propose a redesign.
""", a=r"""
**Norman:**
- **Affordances:** the buttons afford pressing, but not *what* they do (like the digital watch).
- **Signifiers:** none. Unlabelled, identical buttons give no cue.
- **Mapping:** arbitrary. There is no spatial or visual link between a button and its function.
- **Constraints:** nothing stops a wrong sequence.
- **Feedback:** weak, unless the display explains the state.
- **Conceptual model:** must be learned. Poor transfer from other microwaves.

**Heuristics:**
- **H6** Recognition rather than recall: users must memorize button positions.
- **H5** Error prevention: Start and Stop/Clear are identical and adjacent, which invites **description slips**.

**Redesign:**
- label every button;
- make **Start** large and green, and **Stop/Clear** red and separated (differentiation);
- group +30 s with Start (a frequent pair);
- put Power level beside the display, which shows the level as text (feedback, H1).
"""),
    dict(t="l22", type="apply", q=r"""
Analyse a **smart thermostat** with a large rotating ring and a small screen using Norman's concepts:
- affordances;
- signifiers;
- mapping;
- constraints;
- feedback;
- transfer;
- conceptual model.

Name one strength and one weakness overall.
""", a=r"""
- **Affordances:** the ring affords turning. The screen may afford pressing (to open the menu), but that is a hidden affordance.
- **Signifiers:** ridges on the ring; the target temperature shown in large digits; colour (orange = heating, blue = cooling).
- **Mapping:** natural. Clockwise = warmer, which matches the volume-knob stereotype.
- **Constraints:** the ring stops at min and max temperatures, and the display limits the range.
- **Feedback:** the number updates instantly with a tick sound; a colour shows heating. But the house's actual temperature responds **slowly** (the fridge example), so show "Heating · 20 min to 21°".
- **Transfer:** positive transfer from old dial thermostats.
- **Conceptual model:** set a target and it heats toward it. But "learning schedules" are invisible, so the model breaks when it changes the temperature by itself. That is an autonomous change, so it needs visibility.

**Strength:** the natural mapping of the ring.

**Weakness:** hidden affordances and autonomous behaviour without enough feedback.
"""),
    dict(t="l05", type="apply", q=r"""
A **grocery self-checkout** sketch has four screens: Welcome ("Touch to start"), Scan items (list + total + "Pay" button), Payment method (Card / Cash), and Done.

The persona is **Ravi, 70**. He has a basket of 6 items, including **3 loose apples with no barcode**, and wants to pay cash. Walk through the task. Identify at least three problems, each tied to one of the five walkthrough questions.
""", a=r"""
1. **Touch to start:** OK.
2. **Scan items.** The barcoded items work, but for the **apples** there's no "item without barcode" or "look up produce" control.
   - **Q1 Is the action successful?** No. **Q3 Would his knowledge be sufficient?** No: he wouldn't know how to enter loose produce.
   - Fix: a large "Fruit and veg / no barcode" button with picture lookup. **Assume fixed** and continue.
3. **Weighing apples.** The sketch shows no scale prompt or confirmation.
   - **Q5 Is the feedback understandable and sufficient?** No: did it register 3 apples, and at what price?
   - Fix: show "Apples 0.62 kg · $2.17" in the list, highlighted.
4. **Pay → Cash.** The cash slot isn't indicated, and a 70-year-old may hold bills and coins in his hands.
   - **Q4 Is it possible given his situation?** Partly. **Q3:** where does cash go?
   - Fix: an animated arrow to the slot, plus the amount inserted and the remaining balance.
5. **Done.** Change and receipt: OK if the screen says "Take your change below".

**Method points:**
- step through the task;
- ask the 5 questions at each step;
- record a problem, assume it fixed, continue;
- consider the persona's situation.
"""),
    dict(t="l16", type="apply", q=r"""
You add a **minimap** to an existing MVC diagram editor (Model, iModel, MainView, Controller). Describe every change needed:
- new classes;
- iModel fields;
- subscriptions;
- controller handling for dragging the minimap's viewport rectangle.
""", a=r"""
- **New class `MiniView`:**
  - draws all nodes at `norm × miniSize`, plus a rectangle for the viewport (`viewLeft/worldW × miniW`, …);
  - implements the subscriber interface;
  - **subscribes to both the Model and the iModel**.
- **iModel:**
  - make sure `viewLeft`, `viewTop`, `zoom` (and the selection) are stored there, **not in MainView**;
  - add `setViewport(...)`, which notifies subscribers.
- **Controller (or a MiniController):**
  - on press inside the viewport rectangle, save the offset;
  - on drag, convert the minimap point to world coordinates (`miniX / miniW × worldW − offset`), **clamp it to the world bounds**, and call `iModel.setViewport(...)`;
  - on release, finish.
- **MainView:** already reads the viewport from the iModel. It redraws on the iModel notification, so the two views stay coordinated.
- **No Model ↔ iModel link** is added.
"""),
    dict(t="l21", type="apply", q=r"""
Compare two techniques for **rotating a shape** in a drawing app:
- (A) a dedicated rotation handle above the selected shape;
- (B) a two-finger twist gesture on a touchscreen.

Use at least **five** of the eight assessment criteria from L21.
""", a=r"""
| Criterion | (A) Rotation handle | (B) Two-finger twist |
|---|---|---|
| Discoverability | High: a visible handle with a rotate cursor (signifier) | Low: a hidden affordance; must be learned |
| Efficiency | One drag, but you must first select and acquire a small target (Fitts) | Fast; can rotate and translate together (**integral**) |
| Errors | Precise; little accidental rotation | Accidental rotation while scaling or panning; hand jitter |
| Natural mapping | Good: angle follows the cursor around the centre | Very good: direct physical analogy |
| Predictability | High: the pivot is clearly the centre | Pivot is ambiguous: between the fingers or the shape centre? |
| Memorability | Easy: it's visible | Easy once learned (positive transfer from maps and photos) |
| Effectiveness | Works with a mouse or pen | Needs a multi-touch device |

**Recommendation:** offer both. Use the handle as the discoverable default and the gesture as an accelerator (H7). Add **snapping** to 15° increments for precision.
"""),
    dict(t="l02", type="apply", q=r"""
A campus wants an app for **booking study rooms**. Write one **persona** and two **task descriptions** that follow all five task-description rules. Then place three tasks in the importance × frequency grid.
""", a=r"""
**Persona: Mei, 21, 3rd-year nursing student.**
- **Background:** works 2 hospital shifts a week; studies in a group of 4.
- **Goals:** book a quiet room near the library for group review before exams; avoid wasted trips.
- **Motivations:** saving time between shifts; reliability.
- **Tech:** heavy phone user, usually with one hand while walking. Impatient with slow forms.

**Task 1:**
> Mei wants a room for 4 people tomorrow (Thursday) from 6:00 to 8:00 pm in or near the Murray Library, with a whiteboard. She has 2 minutes between classes and needs to send the booking to her three group members.

**Task 2:**
> Mei's shift is extended. She needs to move tonight's 7–9 pm booking to Saturday 2–4 pm, keeping the same room if possible, and make sure her group knows. She is on the bus.

Both tasks say **what, not how**; mention no UI; are **specific**; state **constraints** (2 minutes, one hand, on the bus); and describe a **complete job**, including notifying the group.

**Grid:**
- important + frequent: *book a room*;
- important + less frequent: *change a booking*;
- less important + less frequent: *view booking history*.
"""),
    dict(t="l17", type="apply", q=r"""
A **diagram app on a phone** has small nodes (about 4 mm), and users often select the wrong one. Propose **three** improvements to selection, justified with **Fitts' law** and the selection techniques from lecture.
""", a=r"""
**Fitts' law:** MT = a + b·log2(2D/W). Small W raises the index of difficulty, and on touch the finger hides the target (occlusion).

1. **Bigger targets in motor space:** expand each node's hit area to about 9–10 mm, or use a **bubble cursor**-style rule: choose the **nearest** node within a radius, not only exact hits. The effective W rises and errors fall.
2. **Avoid occlusion:** use an **offset cursor** or loupe that appears above the finger on press-and-hold, and select on lift (Shift-style technique), so users can see and adjust.
3. **Reduce crowding and ambiguity:**
   - when several nodes are within the touch area, show a small **disambiguation menu**, or spread them out (Splatter-like);
   - let users **zoom** (the viewport is in the iModel) for dense regions.

**Also:**
- selection on **touch-up**, so users can slide to correct;
- clear visual feedback (a highlight and handles);
- undo for accidental moves.
"""),
]
