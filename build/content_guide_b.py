"""Study-guide cards for L10–L22."""

CARDS_B = [
    # ---------------- L10 ----------------
    dict(t="l10", title="Five layout approaches", body=r"""
**Layout** is where widgets sit in their window, plus what happens when the window is resized.

1. **Fixed:** store a rectangle per widget (`Pane` + `relocate(x,y)`, Tk `place`).
   - Simple, and fine for non-resizable dialogs.
   - Widgets clip, or space is wasted, when the window is resized.
2. **Stacked (linear):** children in a row or column (`HBox`, `VBox`). No coordinates needed.
3. **Edge-anchored:** pin edges to the container (`AnchorPane.setRightAnchor(n, 10.0)`, struts and springs).
   - Handles resizing.
   - Constraints get complicated, the programmer must track geometry, and widgets can overlap when the window shrinks.
4. **Variable intrinsic size:** each widget reports min/pref/max sizes (recursively).
   - This alone does no layout; a layout algorithm must use it.
5. **Automated:** a layout manager positions and sizes children from their intrinsic sizes plus programmer constraints. Three families:
   - **linear:** HBox, VBox, FlowPane;
   - **region:** BorderPane;
   - **grid:** GridPane, TilePane.
""", exam=r"""
- "Which approach suits a title bar with a centred title and a close button fixed on the right?" Edge-anchored: springs on both sides of the title, a strut on the right.
"""),
    dict(t="l10", title="Intrinsic size and size aggregation", body=r"""
In JavaFX each node reports three sizes:
- **Min:** it never shrinks below this (`setMinWidth`).
- **Pref:** used for the initial layout (`setPrefWidth`).
- **Max:** it never grows beyond this (`setMaxWidth`). `Double.MAX_VALUE` means unbounded.

**Aggregation rules:**
- **HBox:** width = **sum** of the children's widths; height = **max** of their heights.
- **VBox:** height = **sum**; width = **max**.

**Worked example:** every button is min 200×100, pref 300×200, max 400×300.

| Container | Min | Pref | Max |
|---|---|---|---|
| VBox2 (3 buttons) | 200×300 | 300×600 | 400×900 |
| HBox1 (Btn1, Btn2, VBox2, Btn6) | 800×300 | 1200×600 | 1600×900 |
| VBox1 (HBox1, Btn7, Btn8) | 800×500 | 1200×1000 | 1600×1500 |
""", exam=r"""
- Compute the min/pref/max of a nested container. Work leaves first, then up the tree.
"""),
    dict(t="l10", title="Two-stage layout", body=r"""
**Stage 1: allocate a parcel to each child.**
- Get each child's intrinsic size (recursively).
- Divide the space using the layout algorithm and any container constraints.

**Stage 2: place each child inside its parcel.**
- **Alignment:** top, bottom, left, right, middle.
- **Padding:** space at the edges.
- **Fill:** horizontal, vertical or both.

```
doLayout(myBounds):
    for each child C: get C's min/pref/max
    update my own min/pref/max
    for each child C:
        bounds = algorithm(C's sizes, myBounds)
        C.doLayout(bounds)        // recursion down the tree
```
"""),
    dict(t="l10", title="Allocating extra width", body=r"""
When a linear container gets more space than its children's current widths, it shares the extra **equally among children that can still grow**, capping any child that would pass its max.

```
allocateExtraWidth(available):
    canGrow = all children
    while canGrow not empty:
        share = available / canGrow.size
        willMax = children in canGrow where width + share > max
        if willMax is empty:
            each child in canGrow gets +share; done
        else:
            for e in willMax:
                available -= (e.max - e.width)   // the capped child takes only what it can
                e.width = e.max
                remove e from canGrow
```
**Worked example:**
- Setup: W1 has min 100, pref 200, max ∞. W2 has min 100, pref 200, max 200. Their container grows from 500 to 900, so +400 is available. Current widths: W1 = 300, W2 = 200.
- Round 1: share = 200. W2 would reach 400, past its max of 200, so W2 is capped. It takes 0, leaving 400.
- Round 2: share = 400 for W1 alone, so **W1 = 700, W2 = 200**.
""", traps=r"""
- Subtract `max - width` **before** setting width = max. Doing it after subtracts 0 (the slide's ordering bug).
"""),
    dict(t="l10", title="Tk packer and the cavity", body=r"""
The packer places widgets around the edges of the remaining space, called the **cavity**. For each widget:
1. determine its size;
2. take a rectangular **parcel** from the indicated side of the cavity, keeping the cavity rectangular;
3. subtract the parcel from the cavity;
4. position the widget in its parcel.

**Classic pitfall:** `pack .e -side left`, then `pack .b -side right`, then `pack .t -side bottom -fill both`.
- Left and right parcels take the **full height**, so the text ends up squeezed into a middle column.
- **Fix:** put the entry and button in a **frame**, pack the frame `-side top`, then pack the text to fill.

**Grid trick:** to put 2 boxes on top and 3 underneath, use **6 columns**. The top boxes span 3 each; the bottom boxes span 2 each.
"""),
    dict(t="l10", title="BorderPane and GridPane", body=r"""
**BorderPane (region-based):**
- Top and bottom get their **preferred height** and the **full width**.
- Left and right get their **preferred width** and the height **between** top and bottom.
- **Center gets all the remaining space.**

**GridPane (grid-based):** cells in rows and columns. Constraints:
- start cell: `setRowIndex`, `setColumnIndex`;
- spans: `setRowSpan`, `setColumnSpan`;
- alignment in the cell: `setHalignment`, `setValignment`;
- growth: `setHgrow`, `setVgrow`.

**In practice, combine them.** Use BorderPane or GridPane for the main regions, and HBox/VBox for tool groups. Composite widgets extend `Region` so they can be placed in any layout.
"""),
    # ---------------- L11 ----------------
    dict(t="l11", title="MVC roles and why we separate", body=r"""
**MVC** comes from the Smalltalk group at Xerox PARC. It partitions an interactive app so it **scales and stays maintainable**.

- **Model:** the data the app manipulates, e.g. circuit gates and wires, or drawing shapes with location and colour.
- **View:** a visual display of the model. There can be **several**, and each is redrawn when the model changes.
- **Controller:** receives input events, **interprets** them, and calls **model methods**.

**Why separate:** storing data in widgets breaks under new requirements. The temperature listbox couldn't support sort by name, sort by temperature, a map view, or a map-only mode. Bad alternatives:
- data in the UI;
- one class doing all of MVC;
- global variables.
""", exam=r"""
- "Which component should hold X?" for a list of items (shape list → model; drag handler → controller; redraw code → view).
"""),
    dict(t="l11", title="The CMPT 381 MVC rules", body=r"""
**Strict separation:**
- explicit M, V and C classes;
- no mixing of concerns;
- internals private, with no default getters.

**Strict information flow:**
1. Events from widgets or the main app **always go to the controller**.
2. The controller calls the **model's public API**.
3. The model **notifies the view(s)** (publish-subscribe).
4. Views **read** the model to redraw.

The controller never draws, and the view never changes the model.
""", traps=r"""
- A view handler that changes the model directly breaks the rules. The view attaches handlers that **call the controller**.
"""),
    dict(t="l11", title="MVC event flow (8 steps)", body=r"""
Adding a circle with the circle tool:

1. The user clicks.
2. The toolkit forwards the event to the **controller's handler**.
3. The controller checks the mode ("circle") and calls `model.addCircle(x, y)`.
4. The model adds the shape and **notifies its subscribers** (the drawing view and the count view).
5. Each view **queries the model**. The drawing view calls the graphics API; the text view sets its widget state.
6. The calls return: view → model → controller → toolkit.
7. The toolkit notices changed widgets and draw calls, checks visibility, and **merges the redraw regions**.
8. The toolkit copies the drawing buffer to the screen ("Blue circles: 1").
"""),
    dict(t="l11", title="How the MVC parts communicate", body=r"""
- **View → Controller:** a temporary connection made at setup. The view attaches handlers that call controller methods. **The controller doesn't need a view reference.**
- **Controller → Model:** direct calls, or through a **Gatekeeper**: the model's public API is the only door the controller sees.
- **Model → View:** three options:
  - direct calls (bad: the model would depend on every view);
  - **publish-subscribe** (the course's choice);
  - the toolkit's event system.

```java
public interface Subscriber { void modelChanged(); }

public class BoxModel {
    private final List<Subscriber> subs = new ArrayList<>();
    private final List<Box> boxes = new ArrayList<>();
    public void addSubscriber(Subscriber s) { subs.add(s); }
    private void notifySubscribers() { subs.forEach(Subscriber::modelChanged); }
    public void addBox(double x, double y) { boxes.add(new Box(x, y)); notifySubscribers(); }
}
public class BoxView extends StackPane implements Subscriber {
    public void modelChanged() { draw(); }
}
// setup: model.addSubscriber(view); view.setupEvents(controller);
```
"""),
    # ---------------- L12 ----------------
    dict(t="l12", title="Why an interaction model (iModel)", body=r"""
Some actions are **independent** ("Clear all" → `model.clearAll()`). Others **depend on earlier actions**: does this drag draw or erase? That depends on the selected tool.

This **view state** persists, changes how the view draws, and changes how the controller interprets events.

| View state | The view needs it to… | The controller needs it to… |
|---|---|---|
| Selection | draw the selected object differently | know which object Delete acts on |
| Tool / mode | show the cursor and toolbar highlight | decide what a drag means |
| Viewport | know which region to draw | turn mouse points into model coordinates |
| Temporary objects | draw the rubber band or the in-progress link | test what's inside; know the start node |
| Interaction history | visualize history | record interactions |

With one or two variables you might keep them in the view. Real view state is complex, and **several views must agree on it**, so it gets its own class: the **iModel**.
"""),
    dict(t="l12", title="iModel rules", svg="mvcimodel", body=r"""
1. It is an **extra class** created along with the model, view and controller.
2. **Controllers and views can both call it.** Controllers set state; views read it (and can set non-event state).
3. It uses **publish-subscribe** to notify views.
4. **The iModel and the model never communicate.**

```java
public void handlePressed(MouseEvent e) {                 // controller
    if (model.contains(e.getX(), e.getY()))
        iModel.setSelected(model.whichBox(e.getX(), e.getY()));
    else
        iModel.clearSelection();
}
```
**What goes where (exam favourite):**
- **Model:** domain data (boxes, nodes, text).
- **iModel:** selection set, current tool, viewport and zoom, rubber band, ghost objects, clipboard-free UI state.
""", traps=r"""
- When an item is deleted from the model, the controller clears it from the iModel selection. The model must not reach into the iModel.
"""),
    dict(t="l12", title="Coordinating multiple views", body=r"""
Examples:
- a minimap and a main view;
- PowerPoint thumbnails and the slide editor;
- Excel split panes sharing one selection;
- groupware showing other users' cursors.

A view **can't store shared state**, because it would have to tell the other views. Putting it in the **iModel** means:
- every view subscribes;
- one change (e.g. selecting in the minimap) notifies all views;
- they all redraw consistently.
"""),
    # ---------------- L20 ----------------
    dict(t="l20", title="Imperative vs declarative UI", body=r"""
| | Imperative | Declarative |
|---|---|---|
| **Creation** | Variables for each widget; assembled step by step in code | The view **declares** its structure; no variables |
| **Updating** | Call methods on the widget: `label.setText("Count: " + n)` | No references. **Rebuild the view from state**: `Text('Count: $count')`; the toolkit redraws |
| **Examples** | JavaFX/Swing in code | Flutter, React, SwiftUI |

- **FXML is a hybrid:** creation is declarative (XML), but updating is imperative. You get the widget through `@FXML` and its `fx:id`, then call `setText`.
- **Key question for declarative toolkits:** how does the toolkit notice that state changed? The answer is **reactivity**.

**Trade-offs** (the slides ask "which is better?"):
- Imperative gives fine control and targeted updates, but you must keep the view and the model in sync yourself.
- Declarative makes the view a **function of state**: fewer sync bugs, more concise code, but it relies on toolkit rebuilds.
"""),
    dict(t="l20", title="Manual publish-subscribe vs reactive", body=r"""
- **Manual publish-subscribe** (the course's MVC):
  - the programmer keeps the subscriber list in the model;
  - the programmer decides when to call `notifySubscribers()`.
- **Reactive:** the system provides **observable variables**, registers subscribers, **watches for changes** and notifies automatically. Examples:
  - React's `useState`;
  - JavaFX `ObservableList` with ListView, and properties with bindings.
- **Hybrid:** Flutter's `ChangeNotifier` provides the mechanism, but you still call `notifyListeners()`.

```jsx
const [count, setCount] = useState(0);         // React: setCount triggers the re-render
return <button onClick={() => setCount(count + 1)}>Count: {count}</button>;
```
**Trade-off:**
- Manual is explicit and portable, but it is boilerplate and easy to forget a notify.
- Reactive notifies automatically but gives less control over timing and granularity.
"""),
    # ---------------- L13 ----------------
    dict(t="l13", title="Direct manipulation and mouse verbs", body=r"""
**Direct manipulation** (Shneiderman, 1982; Xerox Star):
- a **continuous representation** of the objects of interest;
- **rapid, incremental, reversible** actions with immediate feedback.

Command languages are **verbs**; direct manipulation is **nouns** (select the object, then act).

**Mouse model:** Tracking (moves) → button down → Dragging (moves) → button up → Tracking.

**Touch model:** Out of range → touch down → Touching (moves) → touch up. There is no tracking state.

The few mouse verbs are **heavily overloaded**: a press can mean select, start create, or start drag. So the controller must interpret each event **in context**, which is what a state machine does.
"""),
    dict(t="l13", title="State machine notation: the Blob demo", svg="blob", body=r"""
Each transition is labelled **Event / Context / Side effect**:
- **Event:** what happened (MousePressed).
- **Context:** an extra condition (on a blob / on the background).
- **Side effect:** what the controller does (create blob, select it).

**Blob demo spec:**
- Press and release on the background creates a blob.
- Moving between the press and the release cancels the create.
- Press on a blob selects it, drag moves it, and release unselects it.

| From | Event / Context / Side effect | To |
|---|---|---|
| Ready | MousePressed / on background / – | Pending Create |
| Pending Create | MouseReleased / – / create blob | Ready |
| Pending Create | MouseDragged / – / – | Ready |
| Ready | MousePressed / on blob / select blob | Moving |
| Moving | MouseDragged / – / move selected by dX, dY | Moving |
| Moving | MouseReleased / – / unselect | Ready |
""", exam=r"""
- "Draw the state machine for this spec." Mark the start state, and label **every** arrow E / C / S.
""", traps=r"""
- Don't forget **self-loops** (dragging stays in Moving) or the **cancel** transitions.
- An unlabelled context loses marks when two arrows share the same event.
"""),
    dict(t="l13", title="Coding a state machine: enum + switch", body=r"""
```java
private enum State { READY, PENDING_CREATE, MOVING }
private State state = State.READY;
private double prevX, prevY;

public void handlePressed(MouseEvent e) {
    switch (state) {
        case READY -> {
            if (model.onBlob(e.getX(), e.getY())) {
                iModel.setSelected(model.whichBlob(e.getX(), e.getY()));
                prevX = e.getX(); prevY = e.getY();
                state = State.MOVING;
            } else state = State.PENDING_CREATE;
        }
        default -> {}
    }
}
public void handleDragged(MouseEvent e) {
    switch (state) {
        case PENDING_CREATE -> state = State.READY;                 // cancel
        case MOVING -> {
            double dX = e.getX() - prevX, dY = e.getY() - prevY;
            prevX = e.getX(); prevY = e.getY();
            model.moveBlob(iModel.getSelected(), dX, dY);
        }
        default -> {}
    }
}
public void handleReleased(MouseEvent e) {
    switch (state) {
        case PENDING_CREATE -> { model.addBlob(e.getX(), e.getY()); state = State.READY; }
        case MOVING -> { iModel.unselect(); state = State.READY; }
        default -> {}
    }
}
```
**Pattern:** one handler per **event**, a switch on the **state** inside it, an `if` for the **context**, then the **side effect** and the **new state**.
"""),
    dict(t="l13", title="Coding a state machine: State pattern", body=r"""
The course's version of the State pattern:
- the controller contains an **abstract inner class `ControllerState`** with empty default handlers;
- each state is an **anonymous instance** that overrides only the events it cares about;
- changing state means reassigning `currentState`.

```java
private abstract class ControllerState {
    void handlePressed(MouseEvent e) {}
    void handleDragged(MouseEvent e) {}
    void handleReleased(MouseEvent e) {}
    void handleKeyPressed(KeyEvent e) {}
}
private ControllerState currentState;
private final ControllerState ready = new ControllerState() {
    @Override void handlePressed(MouseEvent e) {
        if (model.onBlob(e.getX(), e.getY())) { /* select */ currentState = moving; }
        else currentState = pendingCreate;
    }
};
// ... pendingCreate, moving defined the same way
public Controller() { currentState = ready; }
public void handlePressed(MouseEvent e) { currentState.handlePressed(e); }  // delegate
```
**Compared with switch:**
- Each state's logic sits together.
- Adding a state doesn't touch every handler.
- Unhandled events are ignored by default.
"""),
    # ---------------- L19 ----------------
    dict(t="l19", title="Augmenting input: buttons and modifiers", body=r"""
You can get more verbs from extra input channels:
- **more buttons** (right-click);
- **modifier keys** (Shift-click);
- **time** (long press, double-click);
- other channels (pressure, tilt).

**Other mouse buttons:** JavaFX still sends `MOUSE_PRESSED`. Use `e.getButton() == MouseButton.SECONDARY` as **context**.

**Two ways to model modifiers:**
1. **As context:** check `e.isShiftDown()` or `e.isControlDown()` on the mouse event.
   - Example: Ready → Preparing Create on MousePressed / background + Shift / –.
   - Simple, but there is **no feedback until the click**.
2. **As parallel states:** key events change the state.
   - Ready ⇄ ShiftReady on Shift pressed/released, and ShiftReady has its own mouse transitions.
   - This lets you **change the cursor or feedback as soon as the key goes down**, and handle Shift pressed or released **mid-drag**.
   - Copy-drag (L26) uses this approach.
"""),
    dict(t="l19", title="Time: timers as pseudo-events (long press)", svg="longpress", verify=True, body=r"""
Two kinds of timing:
- an action **within** a threshold (double-click);
- an action **held beyond** a threshold (long press).

The OS sends only raw events, and there is **no built-in "500 ms elapsed" event**. So a **side effect starts a timer**, and the timer finishing becomes a **pseudo-event** that drives a transition.

**Create on long press:**

| From | Event / Context / Side effect | To |
|---|---|---|
| Ready | MousePressed / background / save x,y; start 500 ms timer | Prepare Create |
| Prepare Create | MouseReleased / – / stop timer | Ready |
| Prepare Create | Timer finished / – / create blob, select it | Moving |
| Ready | MousePressed / on blob / select | Moving |
| Moving | MouseDragged / – / move selected | Moving |
| Moving | MouseReleased / – / unselect | Ready |

```java
PauseTransition timer = new PauseTransition(Duration.millis(500));   // my choice of timer
timer.setOnFinished(ev -> {
    if (state == State.PREPARE) {
        iModel.setSelected(model.addBlob(px, py));
        state = State.MOVING;
    }
});
// READY + press on background: px = e.getX(); py = e.getY(); timer.playFromStart(); state = State.PREPARE;
// PREPARE + release:           timer.stop(); state = State.READY;
```
""", traps=r"""
- A version that only checks context ("was I in Prepare for 500 ms when released?") can't create the blob *while the button is still held*. You need the timer event.
"""),
    dict(t="l19", title="Double-click state machine", body=r"""
| From | Event / Context / Side effect | To |
|---|---|---|
| Ready | MousePressed / background / start timeout timer | Prepare 1 |
| Prepare 1 | MouseReleased / – / – | Prepare 1 |
| Prepare 1 | MousePressed / – / – | Prepare 2 |
| Prepare 1 | MouseDragged or timeout / – / – | Ready |
| Prepare 2 | MouseReleased / – / stop timer, create blob | Ready |
| Prepare 2 | timeout / – / – | Ready |

JavaFX also synthesizes `MOUSE_CLICKED` with `getClickCount()`. The slides build it as a state machine to show how timing works.
"""),
    # ---------------- L14 ----------------
    dict(t="l14", title="Drawing models: pixel, stroke, region", body=r"""
- **Pixel model:** a frame buffer holds a colour per spot.
  - Quality depends on **spatial resolution** (e.g. 1920×1080) and **colour depth** (bits per pixel: 1, 8, 24, 32).
  - A **colour-mapped (indexed)** buffer stores an index into a colour table, e.g. GIF's 256 colours.
  - Good for images; bad for lines, which look jagged (aliasing). **Anti-aliasing** uses grey edge pixels.
- **Stroke model:** the image is described as strokes with position, width and colour, e.g. `Line((10,4),(17,4), 2, red)`. Used by vector displays and plotters.
- **Stroke + region (vector graphics):** strokes outline regions, which can be filled. Used by PostScript, PDF, SVG and TrueType.
  - Advantages: little memory, and it scales to any resolution.
  - Disadvantages: it must still be rasterized for the screen, and it is poor for photos.
"""),
    dict(t="l14", title="Colour models and alpha", body=r"""
- **RGB:**
  - 8 bits per channel gives 24-bit colour; 32-bit adds 8 bits of **alpha**.
  - Written as `(155,155,46)`, `#FFDD99`, or 0.0–1.0.
- **HSV / HSB / HSL:**
  - **Hue** is the colour itself (0–360°).
  - **Saturation** is purity (100% pure, low means mixed with grey or white).
  - **Value / brightness** is light vs dark.
  - Easier for people to pick colours with (Photoshop's picker). Converts directly to RGB.
- **Transparency vs alpha:** the A in RGBA is **opacity**, the opposite of transparency. Alpha 1.0 means fully opaque.
- "Colour is a construct": the checker-shadow illusion shows that perception isn't the pixel value.
"""),
    dict(t="l14", title="Coordinate systems; retained vs immediate mode", body=r"""
**Coordinate systems:**
- **device** (the screen; origin at top-left);
- **window** (pixels inside the frame);
- **physical** (cm or points);
- **model** (scale-independent, e.g. 0.0–1.0);
- **view** (model × view extents).

**Graphics object / abstract canvas:**
- one API that draws to windows, images and printers;
- it keeps **current settings** (line width, colour), so draw calls need fewer parameters.

| Retained mode | Immediate mode |
|---|---|
| You create shape objects; the toolkit keeps and repaints them | You issue draw commands onto a surface; shapes are just pixels |
| JavaFX `Shape` nodes (Circle, Rectangle) | JavaFX `Canvas` + `GraphicsContext` |
| Free hit testing, events and layout per shape | You redraw everything and do your own hit testing |

```java
GraphicsContext gc = canvas.getGraphicsContext2D();
gc.clearRect(0, 0, canvas.getWidth(), canvas.getHeight());
gc.setFill(Color.RED);
gc.fillOval(x - r, y - r, 2 * r, 2 * r);   // fillOval takes the bounding box, not the centre
```
"""),
    # ---------------- L15 ----------------
    dict(t="l15", title="Control points and bounding boxes", body=r"""
**Control points** are the points stored to define a shape:
- line: its two endpoints;
- rectangle: two corners;
- circle: centre and radius;
- ellipse: its bounding box;
- polygon: its vertex list.

**Bounding box:** an axis-aligned rectangle around the shape. A point-in-rectangle test is cheap.
- If the **convex hull property** holds, the box is just the min/max of the control points:
  - `left = min(x1,x2)`, `right = max(x1,x2)`;
  - `top = min(y1,y2)`, `bottom = max(y1,y2)`.
- A circle doesn't satisfy it through its control points. Use **centre ± radius** instead.

Use bounding boxes as a **cheap first test** before the exact test.
"""),
    dict(t="l15", title="Hit testing: distance and inside/outside", body=r"""
**Distance from a point to a line**, using the implicit form `Ax + By + C`:
- the result is 0 on the line, and its sign says which side;
- `A = (y1−y2)/len`, `B = (x2−x1)/len`, `C = −(A·x1 + B·y1)`.

**Circle:** distance to the rim = `sqrt((x−cx)² + (y−cy)²) − r`.

**Is a click close enough?** Test `|distance| ≤ tolerance`, e.g. 5 px.

**Nearest point** (for drawing arrows between objects):
- circle: `(cx + r·(x−cx)/d, cy + r·(y−cy)/d)`;
- line: `(x − A·dist, y − B·dist)`.

**Intersection:**
- lines have an algebraic solution: `x = (b2−b1)/(m1−m2)`;
- circles and ellipses (quadratics) also do;
- rotated ellipses and splines need numerical methods.

**Inside/outside:**
- circle: `d ≤ r`;
- complex shapes: bounding box first, then a detailed test.

```java
boolean contains(double x, double y) { return Math.hypot(x - cx, y - cy) <= r; }
boolean nearLine(double x, double y) { return Math.abs(distanceFromLine(x, y)) <= 5; }
```
"""),
    dict(t="l15", title="Transformations and their order", body=r"""
- **Translate:** `x' = x + dx`.
- **Scale:** `x' = x·sx`. Scaling is relative to the **origin**, so off-origin shapes also move. A negative factor mirrors.
- **Rotate** (about the origin):
  - `x' = x·cos a − y·sin a`
  - `y' = x·sin a + y·cos a`

**Scaling or rotating in place:**
1. translate the shape's centre to the origin;
2. scale or rotate;
3. translate back.

Homogeneous coordinates give every transform a matrix, so a sequence of transforms is one matrix product.

**In MVC:** the model stores "home" coordinates centred on the origin, plus the translation, rotation and scale. The view applies them when drawing.

**GraphicsContext transforms move the coordinate system, they add up, and order matters:**
```java
gc.save();
gc.translate(obj.x, obj.y);      // applied to points last
gc.rotate(obj.angleDeg);
gc.scale(obj.sx, obj.sy);        // applied to points first
gc.fillRect(-w/2, -h/2, w, h);   // draw at home coordinates
gc.restore();                    // undo the transforms for the next object
```
- Translate then rotate turns the shape about its new position.
- Rotate then translate moves it along the rotated axis.
""", traps=r"""
- Forgetting `save()`/`restore()` makes every later object inherit the transforms.
"""),
    dict(t="l15", title="Interaction techniques: handles, creation, snapping", body=r"""
An **interaction technique** is a "fusion of input and output that provides a way for a user to accomplish a task".

- **Handles** (select, then manipulate):
  - the model stores the control points, and the view draws handles on them;
  - PowerPoint shows four kinds: corner, edge midpoint, rotation, and adjust.
- **Interactive creation** (give feedback during creation):
  - **No dependencies** (a rectangle): create it on mouse-down, then treat the drag as a resize.
  - **Dependencies** (an edge between two nodes): show a **temporary** object stored in the **iModel**, and check validity on mouse-up before adding it to the model.
- **User-controlled transformation:**
  - translate by dragging the body;
  - scale with a handle or a typed %;
  - for rotation, decide how it differs from a drag (a rotation handle) and what it pivots around.
- **Snapping** rounds the mouse position to a better place: **snap to grid**, or **snap to object** (nearest point or intersection).
- **Grouping:** see L24.
"""),
    # ---------------- L16 ----------------
    dict(t="l16", title="Viewport conversion formulas", body=r"""
A **viewport** is a window onto a larger **world**. The model stores normalized coordinates (0–1), and the **iModel stores the viewport** (viewLeft, viewTop, zoom).

**Model → screen:**
- `screenX = (normX · worldW − viewLeft) · zoom`
- `screenY = (normY · worldH − viewTop) · zoom`

**Screen → model** (mouse input; the inverse):
- `normX = (mouseX / zoom + viewLeft) / worldW`
- `normY = (mouseY / zoom + viewTop) / worldH`

**Worked example:** world 2000×1500, viewport 800×500 at (900, 600).
- Object at (0.55, 0.5333) is world (1100, 800), so screen **(200, 200)**.
- Object at (0.1, 0.5333): `200 − 900` gives x = **−700**, which is off-screen.
- At **zoom 2×**, the first object is at (400, 400). The visible world shrinks to 400×250.
""", exam=r"""
- Numeric conversion either way, with and without zoom. Say whether the object is visible: 0 ≤ x < viewport width.
""", traps=r"""
- Subtract viewLeft **before** multiplying by zoom.
- Controllers must convert mouse coordinates back to model coordinates before hit testing.
"""),
    dict(t="l16", title="Why not ScrollPane; the minimap", body=r"""
JavaFX `ScrollPane` (`setContent`, `setPannable`) handles basic scrolling, but:
- **event conflicts:** panning the background and dragging objects compete for the same drags;
- **scale problems:** zooming is awkward.

So the course stores the viewport in the **iModel** and transforms coordinates by hand.

**Minimap overlay:**
- draws the whole world small (at `norm · minimapSize`);
- shows a rectangle for the current viewport;
- dragging that rectangle sets viewLeft/viewTop in the iModel, and every view updates.

Assignment 3 had overview and detail views built this way.
"""),
    # ---------------- L17 ----------------
    dict(t="l17", title="Selection: types, mechanisms and design decisions", body=r"""
- **Single selection:**
  - list traversal (Tab, arrows);
  - a selection panel (e.g. PowerPoint's Selection Pane);
  - pointing (click).
- **Multiple selection:**
  - Shift/Ctrl-click to add or subtract;
  - rubber band or lasso;
  - Ctrl-A;
  - search or filter;
  - Shift + arrows.

**Pointer-based hit test:** loop over the items and return the first that `contains` the point. Lines and curves need a distance threshold.

**Design decisions to make:**
- select on mouse-down or mouse-up?
- does the selection persist?
- does selecting bring the object to the top?
- what clears it: clicking the background, clicking another object, or an explicit command?

**Storage (iModel):**
- single: `Box selected`;
- multiple: `List<Box> selection`.

**Showing selection (view):**
- colour (careful: colour may already carry meaning);
- border width;
- glow or shadow;
- handles;
- bring to the front.
"""),
    dict(t="l17", title="Add/subtract and rubber-band algorithms", body=r"""
```java
// Click with a modifier toggles; a plain click replaces the selection
Box b = model.whichBox(x, y);
if (b == null) { if (!e.isShiftDown()) iModel.clearSelection(); }
else if (e.isShiftDown()) {
    if (iModel.isSelected(b)) iModel.removeSelected(b); else iModel.addSelected(b);
} else {
    iModel.clearSelection(); iModel.addSelected(b);
}

// Rubber band, checked on mouse-up (or live, on each drag)
for (Box b : model.getBoxes())
    if (rubberBand.contains(b)) iModel.addSelected(b);
```
**Rubber band with add/subtract:**
- keep the **current set** and an **adjustment set** (the items inside the band);
- **toggle** each adjustment item in or out of the current set;
- one gesture can add some items and remove others.

**Design choices:**
- full vs partial containment (bounding box intersection, or all control points inside);
- check on mouse-up or live.
"""),
    dict(t="l17", title="Lasso, combined lasso/rectangle, transformed input", body=r"""
**Lasso:**
1. make an **off-screen bitmap** the size of the view;
2. draw the lasso path, close it, and **fill it red**;
3. an item is inside if the pixel at **each of its principal points** is red.

**Combined rectangle/lasso** (Saund and Lank):
- up within a few pixels of down → a **click**;
- ending far from the start → a **rectangle**;
- moving away and coming back near the start → a **lasso**;
- show feedback for both until it's clear which.

**Transformed shapes:** instead of transforming the shape for the hit test, **inverse-transform the click** into the shape's home coordinates, then use the simple `contains`.
- Rotated shape: rotate the click by −angle.
- Oval: scale the click so the oval becomes a circle.
"""),
    dict(t="l17", title="Fitts' law and faster selection", body=r"""
**Fitts' law:** `MT = a + b · log2(2D / W)`, with index of difficulty `ID = log2(2D / W)`.
- D = distance to the target; W = target width.
- **Farther or smaller targets take longer.** Time grows with the **logarithm** of D/W, not linearly.
- Class regression: `MT = 94.7·ID + 12.8 ms` (R² ≈ 0.97).

**What affects selection time:**
- size, distance, crowding, movement;
- the pointing device;
- the user's vision and motor control;
- the environment.

**Making selection faster:**
- **bring targets closer** (drag-and-pop);
- **enlarge the cursor's hotspot** (area cursors);
- **enlarge targets in motor space** (bubble cursor, sticky targets, target gravity);
- **avoid finger occlusion** (offset cursor, LucidTouch);
- **reduce clutter** (Splatter).
""", exam=r"""
- Compute ID for D = 300, W = 20: log2(600/20) = log2(30) ≈ 4.91 bits.
- Explain why screen-edge menus are fast: the edge stops the cursor, so the effective width is infinite.
"""),
    # ---------------- L18 ----------------
    dict(t="l18", title="Z-ordering: draw order and hit order", body=r"""
Two questions: which object is **drawn on top**, and which one does a click **select**?

Objects drawn later appear on top. A forward loop that returns the **first** hit picks the **bottom** object, which is wrong.

**Simple fixes:**
- hit-test in **reverse drawing order**;
- **move the selected object to the end** of the list.

**General solution:** store `z` in the model.
- On selection, the model assigns `nextZ++`.
- The view draws in increasing z.
- Hit testing goes in decreasing z.

```java
discs.sort(Comparator.comparingInt(Disc::getZ));          // after any z change
for (Disc d : discs) d.draw(gc);                          // back to front
for (int i = discs.size() - 1; i >= 0; i--)               // front to back
    if (discs.get(i).contains(x, y)) return discs.get(i);
return null;
```
"""),
    # ---------------- L21 ----------------
    dict(t="l21", title="Interaction paradigms", body=r"""
**Interface design vs interaction design:** interaction design creates a **technique** for a specific task, e.g. selection, zoom, pan, drag-and-drop, grouping, resizing, rotating.

**High-level paradigms:**
- **Direct manipulation** (noun-focused, WIMP): a continuous representation of objects, physical actions, incremental and reversible.
- **Command languages** (verb-focused): CLIs, speech.
- **Hybrids:** e.g. "Blur", a CLI for the GUI.
- **Post-WIMP:** multi-touch, gesture and ink, 3D/VR/AR, tangible interfaces.

**Low-level paradigms:**
- For direct manipulation:
  - selection then action ("noun-verb");
  - action mode then location;
  - in-situ commands;
  - modes vs modeless.
- For commands:
  - verb-noun;
  - operators and chaining (pipes);
  - contextual memory ("put it there").

**Capability analysis** looks at the **human**, the **input device** and the **output device**. New devices bring new interactions.

**Integrality vs separability:** should translation and rotation be controlled together (integral, e.g. a two-finger drag) or separately?
"""),
    dict(t="l21", title="How to assess an interaction technique", body=r"""
Eight criteria (repeated twice on the slides):

1. **Effectiveness:** can the user complete the task? (The gulf of execution.)
2. **Efficiency:** time, or number of actions.
3. **Errors:** number, rate and type; error recovery (undo); constraints.
4. **Discoverability:** affordances, exploration.
5. **Memorability:** interference, consistency, transfer effects.
6. **Natural mappings.**
7. **Predictability:** matches the mental model.
8. **Satisfaction:** aesthetic design.
""", exam=r"""
- "Compare two interaction techniques for X using these criteria." For example, long press vs right-click menu for delete: discoverability is low for long press; efficiency is similar.
"""),
    # ---------------- L22 ----------------
    dict(t="l22", title="Affordances", body=r"""
**Affordance:** the perceived and actual properties of an object that determine how it could be used (Gibson; Norman).
- Buttons afford pressing; chairs afford sitting; handles afford grasping; holes afford insertion.

**Hidden affordance:** the action is possible but **not perceivable**.
- iOS Force Touch, swipe-to-delete, right-click menus.

**False affordance:** something **looks** like it supports an action it doesn't.
- A handle you can't pull; underlined text that isn't a link.

**In GUIs** affordances can only be perceived **visually**, so they are created with familiar idioms and metaphors (3D-looking buttons, drag grips).

**Principle:** complex things may need explaining; simple things shouldn't. If a door needs a "PUSH" sign, the design has failed.
"""),
    dict(t="l22", title="Signifiers", body=r"""
A **signifier** is "advertising about the affordance": it tells people where and how to act.

- **Implicit signifiers:**
  - the appearance ("it looks graspable");
  - prior knowledge ("it looks light enough to throw").
- **Explicit signifiers:** deliberate instructions ("Pull the rope to open").

**Norman doors** lack signifiers for push vs pull, or for which side.

Affordance is what the object **allows**. A signifier is the **cue** that communicates it. A hidden affordance is one that lacks a signifier; a false affordance is a signifier with no affordance behind it.
"""),
    dict(t="l22", title="Constraints", body=r"""
**Visible constraints** are perceivable limits on the actions possible. They narrow the options.

- A door that can only be pushed, with the push side obvious.
- **More constraints mean fewer chances for error.** This matters most for user input.

**GUI examples:**
- a date picker instead of free text;
- greyed-out (disabled) menu items;
- a slider with a min and max;
- resize handles that only move along one axis.

This links to **H5 Error prevention**: make errors impossible by allowing only legal input.
"""),
    dict(t="l22", title="Mappings", body=r"""
**Mapping:** the relationship between controls and their effects.

**Stove example** (4 knobs, 4 burners in a 2×2 grid):
- **Arbitrary** (knobs in a row, no cue): 4! = **24** possible pairings.
- **Partial** (knobs split into left and right pairs): **8** possibilities.
- **Full / natural** (knobs laid out like the burners): **1** possibility.

**Other mapping problems:**
- which port takes the mouse?
- shower controls: does this one set flow or temperature?
- which blank on a form belongs to which label?

A **natural mapping** uses spatial analogy or cultural standards so no labels are needed (scrolling down moves content up, volume up = clockwise).
"""),
    dict(t="l22", title="Feedback and the gulfs", svg="gulfs", body=r"""
Good **feedback** tells users:
- the system's state;
- that the system has understood or responded to their action;
- the result of the action.

It answers: What did I select? What mode am I in? How is the system interpreting my actions?

**Norman's gulfs:**
- **Gulf of execution:** the gap between the user's goal and the actions the system offers (intention → action specification → execution). Affordances, signifiers, constraints and mappings bridge it.
- **Gulf of evaluation:** the gap between the system's state and the user's understanding of it (perception → interpretation → evaluation). **Feedback** and **visibility of system status (H1)** bridge it.

**Response time matters:** cursor lag, or a fridge that takes a day to show the effect of a setting.
"""),
    dict(t="l22", title="Transfer effects and population stereotypes", body=r"""
**Transfer:** people apply what they learned on similar objects.
- **Positive transfer:** old learning helps (Ctrl-X/C/V, pull-down menus, scrollbars, double-click).
- **Negative transfer:** old learning conflicts. Example: "the Windows calculator is just like a real calculator", until its operator precedence differs.

**Idioms and population stereotypes** vary by culture:
- light switch down = off in North America, but on in Britain;
- tap clockwise = on in North America, but off in Britain;
- trash-can icons don't look the same everywhere;
- a rural mailbox email icon puzzled urban users.

Sometimes **intentional inconsistency** is justified, when the benefit outweighs the transfer cost.
"""),
    dict(t="l22", title="Conceptual models and the analysis template", body=r"""
People build **mental models** of how things work from:
- affordances, constraints and mappings;
- positive transfer and cultural standards;
- instructions and interactions.

These models let them **simulate** what an action will do. A wrong model comes from misleading cues.

The designer communicates the model through the **system image**: visible affordances, mappings and constraints, feedback, idioms, and instructions, all working together.

**Analysis template:**

| Concept | Scissors (good) | Digital watch (bad) |
|---|---|---|
| Affordances | Holes afford inserting fingers | 4 buttons afford pushing, but do what? |
| Constraints | Big hole for fingers, small for thumb | Physical only; no hint of function |
| Mapping | Hole↔finger; squeeze↔cut | No indication of button function |
| Transfer / idioms | Learned when young | Somewhat standard, highly variable |
| Feedback | Immediate and visible | Weak |
| Conceptual model | Obvious | Must be learned |
""", exam=r"""
- "Analyse device X using Norman's concepts." Use this table structure with one row per concept.
"""),
]
