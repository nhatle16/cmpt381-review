"""Extra practice questions modelled on the course's practice sheet (practice-questions-2026-v1.docx), with new scenarios."""

SHORT_C = [
    dict(t="l08", type="short", q=r"""
Define each widget type and give one JavaFX example of each:

a) virtual input device
b) basic control with a minimal model
c) container widget
d) abstract model widget

Then explain why abstract model widgets are useful compared with widgets that have a simple built-in model.
""", a=r"""
a) **Virtual input device:** has no application model, only interaction state (pressed, armed); it just generates events. Example: `Button`.
b) **Basic control, minimal model:** the value lives inside the widget. Examples: `CheckBox`, `Slider`, `TextField`, `Spinner`.
c) **Container:** holds and lays out other widgets; it gives structure, not input. Examples: `HBox`, `VBox`, `BorderPane`, `GridPane`.
d) **Abstract model widget:** the data model is separate from the widget and connected by an observer. Examples: `ListView` with an `ObservableList`, `TableView`, `TreeView`.

**Why abstract models are useful:**
- the data can be filled and changed elsewhere (by the program, a file, another view), and the widget redraws itself when it is notified;
- one model can feed several widgets, and the model can be wrapped (`FilteredList`, `SortedList`) without changing the widget;
- the interaction (scrolling, selecting) is still provided by the widget, so you don't write it.

**Marking points:** a correct definition and example for each type; separation of model and widget, plus one benefit.
"""),
    dict(t="l06", type="short", q=r"""
a) State and define the **two types of visual consistency** in screen design. Give an example of breaking each one.
b) What is **information architecture**? Name the four ways to organize information.
c) Name three principles you can use to **visually organize** the elements on a screen.
""", a=r"""
a) There are two types:
- **Internal consistency:** the same conventions throughout your own app. Example of breaking it: "OK" on one dialog and "Done" on another, or the Save button moving between screens.
- **External consistency:** following the platform's conventions. Example of breaking it: putting the window-close button bottom-left, or using Ctrl-Q for "copy". Deviate only when it clearly benefits the user.

b) **Information architecture** is how the information in a UI is organized: what is most important, the workflow, how people navigate, and how they find things. The four ways to organize are by **task**, **time**, **name** (alphabetical) and **category**.

c) Any three of these:
- Gestalt **proximity**, **similarity** and **common region**, and **closure**;
- **alignment to a grid**;
- **negative (white) space**;
- **visual hierarchy** through size, contrast and position.
"""),
    dict(t="l04", type="short", q=r"""
a) Why is it important that early designs are **cheap** to produce?
b) Describe the **10 + 10 method** and say what it is useful for.
c) In the 10 + 10 method, what is the difference between a **detail** and a **variation**?
""", a=r"""
a) Early designs are meant to be **explored and thrown away**. When they are cheap (fast, inexpensive, disposable, plentiful sketches):
- you can afford **many alternatives** instead of committing to the first idea;
- people critique them freely, because nobody is attached to them;
- finding problems early costs very little compared with changing working code.

b) The 10 + 10 method has these steps:
1. State the design challenge.
2. Sketch **10+ distinct concepts** without judging them.
3. Reduce (or generate more).
4. Pick the most promising concept.
5. Sketch **10 details or variations** of it.
6. Present them to a group for feedback.
7. Keep sketching and repeat, deeper into the funnel.

It is useful for avoiding early fixation: it makes you **widen the options, then narrow them** (the design funnel), and it ends with a concept that has been worked out in detail.

c) A **detail** works out one part of the chosen concept (for example, its start-up screen). A **variation** is a different way to realize the same concept.
"""),
    dict(t="l09", type="short", q=r"""
a) What is the difference between a **convenience method** for attaching an event handler in JavaFX (e.g. `setOnMousePressed`) and the **general** method (`addEventHandler`)?
b) Give two situations where you would need the general method.
c) In what order are these processed for one click on a `Button` inside an `HBox` inside the `Scene`? There is a scene filter, an HBox filter, a button handler and a scene handler.
""", a=r"""
a) The two methods differ in how many handlers they allow and what they can listen for:
- **Convenience method:** a **property** that holds **one** handler for one specific event type. Calling it again **replaces** the earlier handler. It runs in the bubbling phase.
- **General method:** `addEventHandler(EventType, handler)` **adds** a handler to a list, so **several** handlers can coexist. You can pass any event type, including a parent type such as `MouseEvent.ANY`.

b) You need the general method when:
- **two independent parts** of the code must both react to the same event, such as a controller handler and a logging or analytics handler;
- you listen for a **general event type** (`MouseEvent.ANY`, `KeyEvent.ANY`) or a custom event type;
- you need `addEventFilter`, for the **capture** phase.

c) The order is: **scene filter → HBox filter** (capture, top-down) → **button handler → scene handler** (bubbling, bottom-up). A `consume()` at any step stops the rest.
"""),
    dict(t="l10", type="short", q=r"""
a) What is a **parcel** in GUI layout?
b) What is **variable intrinsic size**, and how is it calculated for an `HBox` and a `VBox`?
c) What three things decide where a child is placed **inside** its parcel?
""", a=r"""
a) A **parcel** is the region a container allocates to one child in **stage 1** of layout. The child is then placed inside it in **stage 2**.

b) **Variable intrinsic size** means each node reports a **range** (min, pref, max), not one fixed size, and containers compute their own range from their children's, recursively from the leaves up.
- **HBox:** width = **sum** of the children's widths; height = **max** of their heights.
- **VBox:** height = **sum** of the children's heights; width = **max** of their widths.
- Apply each rule separately to min, pref and max, and add padding and spacing if they are given.

c) **Alignment** (top, bottom, left, right, centre), **padding** and **fill** (whether the child stretches horizontally, vertically or both).
"""),
    dict(t="l11", type="short", q=r"""
a) What are the responsibilities of the **controller** in MVC? What should it never do?
b) State the main advantage of **publish-subscribe** between the model and the views, compared with the model calling the views directly.
c) Name two design patterns that increase separation in MVC, and say what each does.
""", a=r"""
a) **Controller:**
- receives every input event from the views or widgets;
- interprets each event in context, usually with a **state machine**;
- calls the **model's public API** (and the iModel's) to make the changes.

It never draws, never stores the model's data, and doesn't need a view reference.

b) With publish-subscribe the model **doesn't know which views exist**. It only notifies a list of subscribers through a common interface.
- You can add, remove or change views **without editing the model**.
- Every view stays in sync automatically.
- The model can be tested without any UI.

With direct calls the model depends on every view class.

c) Two patterns:
- **Publish-subscribe (Observer):** decouples the model from the views by sending notifications through an interface.
- **Gatekeeper / Facade:** the model's public API is the only way in, so the controller can't reach into internal data.

**Command** also helps: it wraps each change in an object the controller creates and the model executes, which allows undo.
"""),
    dict(t="l13", type="short", q=r"""
a) Why are mouse and touch actions **overloaded** in direct-manipulation interfaces?
b) What problem does this cause for the programmer, and how does a controller state machine solve it?
""", a=r"""
a) There are only a few input verbs (press, drag, release, move), but many operations to support: select, create, move, resize, rubber-band, pan, and more. Direct manipulation puts the **noun** (the object) first, so the same verb must mean different things depending on **what is under the pointer**, which **modifier keys** are held, and **what happened just before**.

b) A raw event like "mouse pressed" is **ambiguous**. Handling it in a single handler leads to tangled `if` flags.
- A **state machine** makes the context explicit. The current **state** records what has happened so far.
- Each transition is an **event + context check + side effect**, so the same event can lead to different actions in different states.
- The code is easier to reason about, draw and test.
"""),
    dict(t="l07", type="short", q=r"""
a) What are the main components of a **UI toolkit**?
b) Why are widgets included in a toolkit, rather than each application drawing its own controls?
""", a=r"""
a) A UI toolkit has four main components:
- a library of **widgets** (controls and containers);
- **event handling**: getting events from the window system and dispatching them to widgets and handlers;
- **layout management**: containers that size and place their children;
- **graphics**: a drawing API (Canvas/GraphicsContext, Shapes) and painting or redraw management.

b) Widgets are included in a toolkit because:
- **Standard look and feel:** users learn a control once and recognize it everywhere (consistency, transfer).
- **Reliability:** complex behaviour (focus, keyboard access, text editing, scrolling) is written and tested once.
- **Faster, easier development:** programmers compose existing widgets instead of re-implementing them.
- Accessibility and platform integration come built in.
"""),
    dict(t="l14", type="short", q=r"""
a) What are **retained-mode** and **immediate-mode** graphics, and what are the major differences?
b) Which would you choose for each app, and why?
- (i) a seating-chart editor where users drag about 40 desk shapes;
- (ii) a live audio waveform with 20,000 samples redrawn 30 times a second.
""", a=r"""
a) The two modes differ in who keeps the shapes:
- **Retained mode:** you create **shape objects** (JavaFX `Rectangle`, `Circle`). The toolkit keeps them in the scene graph and repaints them itself. Each shape gets **hit testing, events and layout** for free.
- **Immediate mode:** you issue **draw commands** to a surface (`Canvas` + `GraphicsContext`). Only pixels remain, so **you** must redraw everything when anything changes and do your own hit testing.
- **Trade-off:** retained mode is easier for interactive objects but costs memory and overhead per object. Immediate mode is fast and light for many simple marks, but you do more work yourself.

b) The choices:
- (i) **Retained mode, or a Canvas with model-based hit testing.** With few objects, per-shape events make dragging simple. The course's MVC approach of a Canvas plus model hit testing is also acceptable if justified.
- (ii) **Immediate mode.** 20,000 node objects would be slow. Redrawing a polyline onto a Canvas every frame is cheap, and there is no per-sample interaction.
"""),
    dict(t="l15", type="short", q=r"""
A 40 × 20 rectangle is stored in **home coordinates** centred on the origin.
- **After:** it is 80 wide and 20 tall, it is turned 90° (so it now appears 20 wide and 80 tall), and its centre is at (300, 150).

a) State the sequence of transformations (translate, scale, rotate) applied to the **points**, in order.
b) Write the `GraphicsContext` calls to draw it, and explain why the call order differs from (a).
c) What goes wrong if you translate **before** scaling, when transforming the points?
""", a=r"""
a) The points are transformed in this order:
1. **Scale (2, 1):** 40×20 becomes 80×20, about the origin, so the shape stays centred.
2. **Rotate 90°** about the origin.
3. **Translate (300, 150).**

b) The calls are written in the **reverse** order:
```java
gc.save();
gc.translate(300, 150);
gc.rotate(90);
gc.scale(2, 1);
gc.fillRect(-20, -10, 40, 20);
gc.restore();
```
`GraphicsContext` calls transform the **coordinate system**. The call made last applies to the points first, so the calls are written in the reverse of the point order.

c) Scaling and rotation happen **about the origin**. If the rectangle is first moved to (300, 150):
- scaling by 2 also doubles its distance from the origin, moving its centre to (600, 150);
- the rotation then swings it around the origin to a different place.

Always scale and rotate at home (centred on the origin), then translate.
"""),
    dict(t="l02", type="short", q=r"""
Critique this task description against the course's rules for good task descriptions, then rewrite it.

> "The user opens the Budget app, clicks the **Add expense** button, selects a category from the dropdown menu and saves an expense."
""", a=r"""
**Problems:**
- It describes **how**, not what: "clicks", "button", "dropdown" are interface steps.
- It **assumes the interface**: it names the app's screens and controls, so it can't be used to judge other designs.
- It is **not specific**: there is no persona, amount, category or date.
- There is **no constraint or goal**: no time pressure, accuracy need or context.
- It is **not a complete job**: where does the information come from, and what happens to it next?

**Rewrite:**

Priya, a second-year student, gets back from the grocery store with a $47.80 receipt and three bags in her hands. Before she forgets, she wants to record the expense as "groceries" for this week, so she can check whether she is still under her $120 weekly food budget. She has about 30 seconds before her bus arrives, and she usually throws the receipt away.

**Marking points:**
- names each rule that is broken;
- the rewrite is interface-free and specific;
- the rewrite has a constraint and a complete job tied to a persona.
"""),
]

CODE_C = [
    dict(t="l09", type="code", q=r"""
Complete `start` to build a **parking-lot counter** window:
- Row 1: a "Car in" `Button` and a `Label` that starts as "Cars: 0".
- Row 2: a "Car out" `Button` and a `Label` that starts as "Status: open".

Behaviour:
- **Car in** adds 1 to the count. When the count reaches 50, status becomes "Status: FULL".
- **Car out** subtracts 1, but never goes below 0. Below 50, status is "Status: open".

```java
public void start(Stage primaryStage) {
```
""", a=r"""
```java
private int cars = 0;

public void start(Stage primaryStage) {
    Button in = new Button("Car in");
    Button out = new Button("Car out");
    Label count = new Label("Cars: 0");
    Label status = new Label("Status: open");

    Runnable refresh = () -> {
        count.setText("Cars: " + cars);
        status.setText(cars >= 50 ? "Status: FULL" : "Status: open");
    };
    in.setOnAction(e -> { cars++; refresh.run(); });
    out.setOnAction(e -> { if (cars > 0) cars--; refresh.run(); });

    HBox row1 = new HBox(10, in, count);
    HBox row2 = new HBox(10, out, status);
    VBox root = new VBox(10, row1, row2);
    root.setPadding(new Insets(10));

    primaryStage.setScene(new Scene(root, 260, 100));
    primaryStage.setTitle("Parking");
    primaryStage.show();
}
```
**Marking points:**
- widgets created;
- a container hierarchy (VBox of HBoxes) and a Scene set on the Stage, then `show()`;
- one `setOnAction` per button;
- the count is a **field**, because a lambda can't modify a local variable;
- the 0 floor and the FULL status work.

Strict MVC isn't required for a fragment this small, but saying the count belongs in a model earns credit.
"""),
    dict(t="l11", type="code", q=r"""
A music app has these classes: `TrackModel`, `TrackIModel`, `TrackController`, `TimelineView`, `MixerView`, and `PublishSubscribe`.
- `PublishSubscribe` has `void subscribe(String channel, Subscriber s)` and `void publish(String channel)`.
- `Subscriber` has `void receiveNotification(String channel)`.
- Both views implement `Subscriber` and have `setupEvents(TrackController c)`.
- The model and the iModel each publish on their own channel: `"tracks"` and `"selection"`.

Write the code inside the application's `start` method that creates every component and **connects only the parts that need to see each other**. Then show the two views side by side.
""", a=r"""
```java
public void start(Stage stage) {
    PublishSubscribe ps = new PublishSubscribe();
    TrackModel model = new TrackModel(ps);       // publishes "tracks"
    TrackIModel iModel = new TrackIModel(ps);    // publishes "selection"
    TrackController controller = new TrackController(model, iModel);

    TimelineView timeline = new TimelineView(model, iModel);   // views read model + iModel to draw
    MixerView mixer = new MixerView(model, iModel);

    ps.subscribe("tracks", timeline);
    ps.subscribe("selection", timeline);
    ps.subscribe("tracks", mixer);
    ps.subscribe("selection", mixer);

    timeline.setupEvents(controller);   // view → controller: handlers call controller methods
    mixer.setupEvents(controller);

    stage.setScene(new Scene(new HBox(timeline, mixer)));
    stage.show();
}
```
**Who sees whom:**
- **Model and iModel** see only the publisher. They never see a view.
- **Controller** sees the model and iModel, and no view.
- **Views** see the model and iModel (read-only use) and receive notifications.
- **View → controller** is a link made once at setup.

**Marking points:**
- correct creation order (publisher before model);
- each view subscribed to both channels;
- the controller given the model and iModel;
- events wired from the views to the controller;
- no view reference in the model or controller.
"""),
    dict(t="l11", type="code", q=r"""
Build the **model** for an MVC **recipe library**. A `Recipe` has:
- a title;
- a number of minutes;
- a flag for whether it is vegetarian;
- a set of text tags (e.g. "#quick", "#dessert").

The interactions are:
- create a recipe from a form;
- find all recipes whose title contains a search string;
- find all recipes with a given tag;
- find all vegetarian or all non-vegetarian recipes;
- change a recipe's minutes;
- add a tag to a recipe.

Write `Recipe` and `RecipeModel`, with a method for every interaction that the controller could call. Several views may use the model. Assume `boolean match(String text, String target)` exists, returning true if `target` is contained in `text`.
""", a=r"""
```java
public interface Subscriber { void modelChanged(); }

public class Recipe {
    private final String title;
    private int minutes;
    private final boolean vegetarian;
    private final Set<String> tags = new HashSet<>();

    Recipe(String title, int minutes, boolean veg) {
        this.title = title; this.minutes = minutes; this.vegetarian = veg;
    }
    public String getTitle() { return title; }
    public int getMinutes() { return minutes; }
    public boolean isVegetarian() { return vegetarian; }
    public Set<String> getTags() { return Collections.unmodifiableSet(tags); }
    void setMinutes(int m) { minutes = m; }   // package-private: only the model changes recipes
    void addTag(String t) { tags.add(t); }
}

public class RecipeModel {
    private final List<Recipe> recipes = new ArrayList<>();
    private final List<Subscriber> subscribers = new ArrayList<>();

    public void addSubscriber(Subscriber s) { subscribers.add(s); }
    private void notifySubscribers() { subscribers.forEach(Subscriber::modelChanged); }

    public Recipe createRecipe(String title, int minutes, boolean veg) {
        Recipe r = new Recipe(title, minutes, veg);
        recipes.add(r);
        notifySubscribers();
        return r;
    }
    public List<Recipe> findByTitle(String search) {
        return recipes.stream().filter(r -> match(r.getTitle(), search)).toList();
    }
    public List<Recipe> findByTag(String tag) {
        return recipes.stream().filter(r -> r.getTags().contains(tag)).toList();
    }
    public List<Recipe> findVegetarian(boolean veg) {
        return recipes.stream().filter(r -> r.isVegetarian() == veg).toList();
    }
    public void setMinutes(Recipe r, int minutes) {
        if (minutes <= 0) throw new IllegalArgumentException("minutes must be positive");
        r.setMinutes(minutes);
        notifySubscribers();
    }
    public void addTag(Recipe r, String tag) {
        r.addTag(tag);
        notifySubscribers();
    }
    public List<Recipe> getRecipes() { return Collections.unmodifiableList(recipes); }
}
```
**Marking points:**
- data is private, and views get read-only access (unmodifiable lists, no public setters on `Recipe`);
- every **change** notifies the subscribers, and **queries** don't;
- one method per interaction;
- no UI code in the model;
- uses `match` for the title search.
"""),
    dict(t="l13", type="code", q=r"""
A **sticky-note board** has these interactions:
- Pressing on a note **selects** it, and dragging then moves it.
- **Shift + press** on empty board space **creates** a note there, selects it, and lets the user drag it right away.
- Pressing on empty space without Shift **clears** the selection.
- When the user releases a dragged note over the **"Done" column**, the note is marked done and deselected. Otherwise it stays selected where it was dropped.

Available APIs:
```java
// NoteModel
Note whichNote(double x, double y)   // null if none
Note createNote(double x, double y)
void moveNote(Note n, double dx, double dy)
void markDone(Note n)
// NoteIModel
void setSelected(Note n);  Note getSelected();  void clearSelection();
boolean isOverDone(Note n)
```
Write `NoteController` using a **state machine** (enum + switch) with `handlePressed`, `handleDragged` and `handleReleased(double x, double y, MouseEvent e)`.
""", a=r"""
```java
public class NoteController {
    private NoteModel model;
    private NoteIModel iModel;
    private enum State { READY, DRAGGING }
    private State state = State.READY;
    private double prevX, prevY;

    public void setModel(NoteModel m) { model = m; }
    public void setIModel(NoteIModel im) { iModel = im; }

    public void handlePressed(double x, double y, MouseEvent e) {
        switch (state) {
            case READY -> {
                Note hit = model.whichNote(x, y);
                if (hit != null) {                       // context: on a note
                    iModel.setSelected(hit);
                    startDrag(x, y);
                } else if (e.isShiftDown()) {            // context: empty + Shift
                    iModel.setSelected(model.createNote(x, y));
                    startDrag(x, y);
                } else {                                 // context: empty, no Shift
                    iModel.clearSelection();
                }
            }
            default -> { }
        }
    }

    private void startDrag(double x, double y) {
        prevX = x; prevY = y;
        state = State.DRAGGING;
    }

    public void handleDragged(double x, double y, MouseEvent e) {
        switch (state) {
            case DRAGGING -> {
                model.moveNote(iModel.getSelected(), x - prevX, y - prevY);
                prevX = x; prevY = y;
            }
            default -> { }
        }
    }

    public void handleReleased(double x, double y, MouseEvent e) {
        switch (state) {
            case DRAGGING -> {
                Note n = iModel.getSelected();
                if (iModel.isOverDone(n)) {
                    model.markDone(n);
                    iModel.clearSelection();
                }
                state = State.READY;
            }
            default -> { }
        }
    }
}
```
**Marking points:**
- two states with a transition on each event;
- **context checks** (hit / Shift / empty, and over Done);
- the move uses the **delta** from the previous point;
- the selection lives in the iModel;
- the state always returns to READY on release;
- no drawing in the controller.
"""),
    dict(t="l19", type="code", q=r"""
In a **map app**, a **double-click on empty map space drops a pin**. The rules are:
- Both presses and both releases must happen within **300 ms** of the **first press**.
- Any mouse **movement** during the double-click cancels it.
- If 300 ms pass before the second release, the double-click is cancelled.

Write `handlePressed`, `handleReleased` and `handleMoved` for `MapController`, plus anything else you need. Use **states**, not a click counter. Assume `MapModel model` with `boolean checkHit(double x, double y)` (true if a pin is there) and `void addPin(double x, double y)`. Use a JavaFX `PauseTransition` as the timer.
""", a=r"""
```java
public class MapController {
    private enum State { READY, PRESSED1, RELEASED1, PRESSED2 }
    private State state = State.READY;
    private MapModel model;
    private double startX, startY;
    private final PauseTransition timer = new PauseTransition(Duration.millis(300));

    public MapController() {
        timer.setOnFinished(e -> state = State.READY);   // timeout pseudo-event: abandon
    }

    public void handlePressed(double x, double y, MouseEvent e) {
        switch (state) {
            case READY -> {
                if (!model.checkHit(x, y)) {            // context: empty map space
                    startX = x; startY = y;
                    timer.playFromStart();
                    state = State.PRESSED1;
                }
            }
            case RELEASED1 -> state = State.PRESSED2;
            default -> { }
        }
    }

    public void handleReleased(double x, double y, MouseEvent e) {
        switch (state) {
            case PRESSED1 -> state = State.RELEASED1;
            case PRESSED2 -> {
                timer.stop();
                model.addPin(startX, startY);           // side effect: double-click recognized
                state = State.READY;
            }
            default -> { }
        }
    }

    public void handleMoved(double x, double y, MouseEvent e) {
        // Moves arrive as mouse-moved between clicks, and mouse-dragged while the button is down.
        // Wire both events to this method.
        if (state != State.READY) {
            timer.stop();
            state = State.READY;                        // any movement abandons
        }
    }
}
```
**Marking points:**
- four states that encode the progress of the double-click (no counter);
- the timer starts on the **first press** and is stopped on success or cancel;
- the timeout goes back to READY;
- movement cancels;
- the hit-test context check happens in READY;
- the pin is created only on the second release.
"""),
    dict(t="l14", type="code", q=r"""
Write `draw()` for a view that extends `Pane` and holds a `Canvas`. It should draw a **target**, whatever the canvas size:
- a filled red circle centred in the canvas, with a radius of 40% of the **smaller** of the canvas's width and height;
- a filled white circle on top, at half that radius;
- a black 2-px crosshair through the centre, spanning the full red circle.

Also make the canvas **resize with the pane** and redraw when it does.
""", a=r"""
```java
public class TargetView extends Pane {
    private final Canvas canvas = new Canvas();
    private final GraphicsContext gc = canvas.getGraphicsContext2D();

    public TargetView() {
        getChildren().add(canvas);
        canvas.widthProperty().bind(widthProperty());
        canvas.heightProperty().bind(heightProperty());
        canvas.widthProperty().addListener((o, a, b) -> draw());
        canvas.heightProperty().addListener((o, a, b) -> draw());
    }

    public void draw() {
        double w = canvas.getWidth(), h = canvas.getHeight();
        double cx = w / 2, cy = h / 2;
        double r = 0.4 * Math.min(w, h);
        gc.clearRect(0, 0, w, h);

        gc.setFill(Color.RED);
        gc.fillOval(cx - r, cy - r, 2 * r, 2 * r);       // fillOval takes the bounding box
        gc.setFill(Color.WHITE);
        gc.fillOval(cx - r / 2, cy - r / 2, r, r);

        gc.setStroke(Color.BLACK);
        gc.setLineWidth(2);
        gc.strokeLine(cx - r, cy, cx + r, cy);
        gc.strokeLine(cx, cy - r, cx, cy + r);
    }
}
```
**Marking points:**
- `clearRect` first;
- the centre and radius are computed from the **current** canvas size;
- `fillOval` takes the **top-left corner + width/height**, not the centre;
- drawing order (red, then white, then the lines);
- resize via binding plus a redraw listener.
"""),
    dict(t="l15", type="code", q=r"""
Write a small JavaFX program that demonstrates **grid snapping**:
- As the mouse moves over a 600 × 400 canvas, draw a dot (radius 4) at the **nearest point on a 20-pixel grid**.
- While **Shift** is held, the dot follows the mouse exactly (no snapping).
- The grid doesn't need to be drawn, and the system cursor is not moved.
""", a=r"""
```java
public class SnapDemo extends Application {
    private static final double GRID = 20;

    public void start(Stage stage) {
        Canvas canvas = new Canvas(600, 400);
        GraphicsContext gc = canvas.getGraphicsContext2D();

        canvas.setOnMouseMoved(e -> {
            double x = e.getX(), y = e.getY();
            if (!e.isShiftDown()) {
                x = Math.round(x / GRID) * GRID;     // nearest multiple of 20
                y = Math.round(y / GRID) * GRID;
            }
            gc.clearRect(0, 0, canvas.getWidth(), canvas.getHeight());
            gc.setFill(Color.DODGERBLUE);
            gc.fillOval(x - 4, y - 4, 8, 8);
        });

        stage.setScene(new Scene(new StackPane(canvas)));
        stage.show();
    }
}
```
**Marking points:**
- snap with `round(v / grid) * grid` (not `floor`, which snaps only up-left);
- redraw: clear, then draw the dot centred on the snapped point;
- the modifier check works;
- the handler is attached to `MOUSE_MOVED`.

A full MVC version would store the snapped point in an iModel and have the view draw it. Mentioning this earns credit.
"""),
    dict(t="l17", type="code", q=r"""
An **area cursor** is a circle of **60-pixel diameter** that follows the mouse. Clicking selects every `Box` that has **at least one control point** inside the circle. A box's control points are its **four corners and its centre**.

a) Write `boolean contains(Box b, double cx, double cy)` for the area cursor centred at `(cx, cy)`. `Box` has `getLeft()`, `getTop()`, `getWidth()` and `getHeight()`.
b) Write the controller's `handlePressed` so it selects all such boxes, using `model.getBoxes()` and `iModel.setSelection(List<Box>)`.
c) Why does an area cursor make selection faster, in terms of Fitts' law?
""", a=r"""
a)
```java
private static final double R = 30;   // 60 px diameter

public boolean contains(Box b, double cx, double cy) {
    double l = b.getLeft(), t = b.getTop();
    double r = l + b.getWidth(), btm = t + b.getHeight();
    double[][] pts = { {l, t}, {r, t}, {l, btm}, {r, btm}, {(l + r) / 2, (t + btm) / 2} };
    for (double[] p : pts) {
        double dx = p[0] - cx, dy = p[1] - cy;
        if (dx * dx + dy * dy <= R * R) return true;   // compare squared distances, no sqrt
    }
    return false;
}
```
b)
```java
public void handlePressed(double x, double y, MouseEvent e) {
    List<Box> hits = model.getBoxes().stream()
                          .filter(b -> contains(b, x, y))
                          .toList();
    iModel.setSelection(hits);
}
```
c) Fitts' law says `MT = a + b·log2(2D/W)`. An area cursor **enlarges the effective target width W** to the size of the cursor's hotspot, so the **index of difficulty** falls and pointing is faster. This matters most for small targets. The cost is ambiguity when several targets fall under the cursor.
"""),
    dict(t="l25", type="code", q=r"""
The drawing app supports **grouping**. `Groupable` has `void move(double dx, double dy)`: a `Box` moves itself, and a `BoxGroup` moves all its children recursively.

a) Write a complete `MoveCommand implements Command { void doIt(); void undo(); }` that can move **several selected items** at once.
b) The user drags a selection for 2 seconds, which produces 120 drag events. When and how should the controller create and push the `MoveCommand`, so that **one undo** returns everything to where the drag began? Show the relevant controller code.
""", a=r"""
a)
```java
public class MoveCommand implements Command {
    private final List<Groupable> items;
    private final double dx, dy;

    public MoveCommand(List<Groupable> items, double dx, double dy) {
        this.items = new ArrayList<>(items);   // copy: the selection list will change later
        this.dx = dx; this.dy = dy;
    }
    public void doIt() { items.forEach(g -> g.move(dx, dy)); }
    public void undo() { items.forEach(g -> g.move(-dx, -dy)); }
}
```
Moving a group moves all its children (Composite), so the command doesn't need to know whether an item is a group.

b) Do the live moves directly during the drag. Then create **one** command on **release**, with the **total** offset, and push it **without running it again**:
```java
// on press: record the start
startX = x; startY = y; prevX = x; prevY = y;
// on drag: live feedback, not undoable step by step
model.moveItems(iModel.getSelection(), x - prevX, y - prevY);
prevX = x; prevY = y;
// on release:
double totalDx = x - startX, totalDy = y - startY;
if (totalDx != 0 || totalDy != 0) {
    undoManager.pushDone(new MoveCommand(iModel.getSelection(), totalDx, totalDy));   // already applied
}
```
**Marking points:**
- the command copies its item list;
- `undo` is the exact inverse of `doIt`;
- **granularity**: one command per drag, created on release;
- the move isn't applied twice (push only, don't execute);
- an empty move is skipped.
"""),
    dict(t="l26", type="code", q=r"""
Write a **multi-clipboard**:

a) `MultiClipboard` keeps the **5 most recent** copies. Each entry is a list of `Groupable` deep copies. It needs:
- `void add(List<Groupable> sel)`;
- `List<Groupable> getForPaste(int index)`, which returns **fresh** copies;
- `int size()`, `String describe(int index)`, and `void setChosen(int index)` / `int getChosen()`.

It notifies its subscribers when anything changes.

b) Write `ClipboardView`, which shows the entries in a `ListView<String>` (newest first). When the user selects a row, it tells the controller which entry to paste next.
""", a=r"""
a)
```java
public class MultiClipboard {
    private static final int MAX = 5;
    private final LinkedList<List<Groupable>> entries = new LinkedList<>();
    private final List<Subscriber> subs = new ArrayList<>();
    private int chosen = 0;

    public void addSubscriber(Subscriber s) { subs.add(s); }
    private void notifySubs() { subs.forEach(Subscriber::modelChanged); }

    public void add(List<Groupable> sel) {
        List<Groupable> copies = sel.stream().map(Groupable::duplicate).toList();
        entries.addFirst(copies);                  // newest first
        if (entries.size() > MAX) entries.removeLast();
        chosen = 0;
        notifySubs();
    }
    public List<Groupable> getForPaste(int i) {
        return entries.get(i).stream().map(Groupable::duplicate).toList();   // paste again safely
    }
    public int size() { return entries.size(); }
    public String describe(int i) { return entries.get(i).size() + " item(s)"; }
    public void setChosen(int i) { chosen = i; notifySubs(); }
    public int getChosen() { return chosen; }
}
```
b)
```java
public class ClipboardView extends StackPane implements Subscriber {
    private final MultiClipboard clip;
    private final ListView<String> list = new ListView<>();

    public ClipboardView(MultiClipboard clip) {
        this.clip = clip;
        getChildren().add(list);
    }
    public void setupEvents(AppController c) {
        list.getSelectionModel().selectedIndexProperty().addListener((o, oldV, newV) -> {
            if (newV.intValue() >= 0) c.chooseClipboardEntry(newV.intValue());
        });
    }
    public void modelChanged() {
        List<String> rows = new ArrayList<>();
        for (int i = 0; i < clip.size(); i++) rows.add(clip.describe(i));
        list.getItems().setAll(rows);
        list.getSelectionModel().select(clip.getChosen());
    }
}
```
The controller calls `clip.setChosen(i)`, and Ctrl-V pastes `clip.getForPaste(clip.getChosen())`.

**Marking points:**
- deep copies on add **and** on paste;
- the size cap is enforced;
- the clipboard is a publisher and the view a subscriber;
- the view sends the selection to the **controller**; it doesn't change the clipboard directly.
"""),
]

DIAGRAM_C = [
    dict(t="l07", type="diagram", q=r"""
a) Draw the **interaction cycle** that underlies most interactive systems, mapped onto **MVC**. Label every arrow and box.
b) Draw the **layered approach** to GUI development, from devices up to the application. For each layer, state its main responsibility for **input** and for **output**.
""", a=r"""
a) **Interaction cycle:**
```
 Human ──express──▶ Controller ──translate──▶ Model
   ▲                                              │
   │ perceive                                     │ notify
   │                                              ▼
 (mental model) ◀──────present────────────────── View
```
The human expresses an intention as input. The controller translates it into model operations. The model notifies the views. The view presents the new state. The human perceives it, updates their mental model, and the cycle repeats.

b) **Layers, from top to bottom:**

| Layer | Input | Output |
|---|---|---|
| **Application** | decides what each input event means | decides what to show; custom repainting |
| **UI toolkit** | dispatches events to widgets and handlers | widgets, layout, graphics API |
| **Window system** | routes events to the right window or focus | gives each app a window; clipping, resizing |
| **Operating system** | turns device signals into events | low-level drawing APIs and drivers |
| **Devices** | mouse, keyboard, touch hardware | display hardware |

The programmer mostly works in the top two layers.
"""),
    dict(t="l02", type="diagram", q=r"""
Draw the **iterative design cycle** (the expanded lifecycle). Next to each stage, write one course method or artifact used in it. Then mark where **task walkthroughs** and **heuristic evaluation** fit, and say which kind of prototype each one needs.
""", a=r"""
```
  Empathize ──▶ Define ──▶ Ideate ──▶ Design ──▶ Prototype ──▶ Evaluate
      ▲                                                            │
      └────────────────────────── repeat ◀─────────────────────────┘
```
| Stage | Method or artifact |
|---|---|
| Empathize | observation, interviews, empathy map |
| Define | personas, task descriptions, importance × frequency grid |
| Ideate | sketching, 10 + 10 |
| Design | screen design, information architecture |
| Prototype | sketches → low-fi → high-fi |
| Evaluate | task walkthrough, heuristic evaluation, usability testing |

- **Task walkthroughs** come early. They need only **sketches or low-fidelity** prototypes, plus a persona and a task.
- **Heuristic evaluation** works on **medium- or high-fidelity** prototypes, or the working system. It needs no users, only 3–5 evaluators.

The core idea to show is the **loop**: evaluation feeds back into design.
"""),
    dict(t="l10", type="diagram", q=r"""
A `VBox` (root) contains, top to bottom:
- an `HBox` holding **Button A** (min 50×30, pref 100×40, max 200×60) and **Button B** (min 80×30, pref 120×40, max ∞×60);
- a **TextArea C** (min 100×50, pref 300×150, max ∞×∞).

Draw the containment hierarchy. Then calculate the **min, pref and max** size (width × height) of the HBox and of the root VBox. Assume no padding or spacing.
""", a=r"""
**Hierarchy:**
```
VBox (root)
├── HBox
│   ├── Button A
│   └── Button B
└── TextArea C
```
**HBox:** widths are **summed**; heights take the **max**.

| | Width | Height |
|---|---|---|
| min | 50 + 80 = **130** | max(30, 30) = **30** |
| pref | 100 + 120 = **220** | max(40, 40) = **40** |
| max | 200 + ∞ = **∞** | max(60, 60) = **60** |

**VBox (root):** widths take the **max**; heights are **summed**. Its children are the HBox and C.

| | Width | Height |
|---|---|---|
| min | max(130, 100) = **130** | 30 + 50 = **80** |
| pref | max(220, 300) = **300** | 40 + 150 = **190** |
| max | max(∞, ∞) = **∞** | 60 + ∞ = **∞** |

**Marking points:**
- the correct tree;
- the right rule for each axis and container;
- the calculation done bottom-up;
- ∞ handled correctly.
"""),
    dict(t="l09", type="diagram", q=r"""
A **music player** window has this layout:
- **Top:** a search `TextField` with a "Go" `Button` beside it.
- **Centre:** a `ListView` of songs.
- **Right:** an `ImageView` of the album art, with a `Label` (song title) below it.
- **Bottom:** three buttons (Prev, Play, Next) centred in a row, and a volume `Slider` below them.

Draw a JavaFX **containment hierarchy** that produces this layout. Name every container and say why you chose it.
""", a=r"""
```
Stage
└── Scene
    └── BorderPane                      (five regions match top/centre/right/bottom)
        ├── top:    HBox                (a horizontal row)
        │           ├── TextField       (HBox.setHgrow ALWAYS so it stretches)
        │           └── Button "Go"
        ├── center: ListView<Song>      (takes all leftover space)
        ├── right:  VBox                (image above label)
        │           ├── ImageView
        │           └── Label
        └── bottom: VBox                (two rows stacked)
                    ├── HBox (alignment CENTER)
                    │   ├── Button Prev
                    │   ├── Button Play
                    │   └── Button Next
                    └── Slider
```
**Marking points:**
- Stage → Scene → root;
- the containers match each region's direction;
- the leaf widgets are correct;
- growth and alignment are mentioned.

A `GridPane` root is also acceptable if it is justified.
"""),
    dict(t="l13", type="diagram", q=r"""
Draw the state diagram for this controller. Label every transition as **event / context / side effect**.
```java
enum State { READY, PANNING, SELECTING }
State state = State.READY;

void handlePressed(double x, double y, MouseEvent e) {
    if (state == State.READY) {
        if (e.isSecondaryButtonDown()) { lastX = x; lastY = y; state = State.PANNING; }
        else if (model.whichItem(x, y) == null) { iModel.startRubberBand(x, y); state = State.SELECTING; }
        else { iModel.select(model.whichItem(x, y)); }
    }
}
void handleDragged(double x, double y, MouseEvent e) {
    switch (state) {
        case PANNING -> { iModel.pan(x - lastX, y - lastY); lastX = x; lastY = y; }
        case SELECTING -> iModel.updateRubberBand(x, y);
    }
}
void handleReleased(double x, double y, MouseEvent e) {
    switch (state) {
        case PANNING -> state = State.READY;
        case SELECTING -> { iModel.selectInRubberBand(model); iModel.clearRubberBand(); state = State.READY; }
    }
}
```
""", a=r"""
**States:** READY (the start state), PANNING, SELECTING.

| From | Event | Context | Side effect | To |
|---|---|---|---|---|
| READY | press | secondary (right) button | save lastX, lastY | PANNING |
| READY | press | primary button, nothing hit | start rubber band at (x, y) | SELECTING |
| READY | press | primary button, item hit | select that item | READY (self-loop) |
| PANNING | drag | — | pan by the delta; update lastX, lastY | PANNING (self-loop) |
| PANNING | release | — | — | READY |
| SELECTING | drag | — | update the rubber band | SELECTING (self-loop) |
| SELECTING | release | — | select the items in the band; clear the band | READY |

Draw the states as circles with labelled arrows, and mark the start state with an arrow from nowhere.

The hit case has **no drag state**, so a drag after selecting an item does nothing. Noting this as a missing "move" feature earns credit.
"""),
]

APPLY_C = [
    dict(t="l23", type="apply", q=r"""
**Campus Print Station.** Students print from a touch kiosk with a keyboard in the library.
- **Screen 1:** enter a student number, a 6-character file code and the number of copies, then press **"Next Document"** to add another file (this opens Screen 2, which looks the same without the student number). Users move between fields with Tab or by touching.
- **"Execute Job"** sends everything to the printer and charges the student's account. There is **no summary** of pages or cost first, and afterwards the kiosk returns to a blank Screen 1.
- After **20 seconds** with no input, the kiosk **clears every field** and returns to Screen 1. Nothing tells the user this will happen.
- All fields are checked only when a button is pressed. Invalid fields **flash red for 2 seconds and are then erased**, with no message.
- The buttons are labelled only with icons: a right arrow for Next Document, and a lightning bolt for Execute Job.

Do a heuristic evaluation. Find **five** problems. For each one, name the heuristic, justify why it is the best fit, give a severity rating (0–4) and justify the rating.
""", a=r"""
1. **The silent 20-second timeout wipes the order.**
   - **H1 Visibility of system status**, plus **H3 User control and freedom**.
   - Nothing shows that a timer is running, and the work can't be recovered.
   - **Severity 4.** It's frequent (students stop to find a file code), and all the input is lost.
   - Fix: show a countdown with "Still there?", and allow more time.
2. **Invalid fields flash, then are erased, with no message.**
   - **H9 Help users recognize, diagnose and recover from errors.** The user isn't told what is wrong or how to fix it, and their input is destroyed.
   - **Severity 3.** It's common (file codes are easy to mistype), and they keep failing.
   - Fix: keep the value, highlight it, and say "File code must be 6 letters or digits".
3. **Execute Job charges money with no confirmation or summary.**
   - **H5 Error prevention.** An irreversible, costly action has no check step. (H1 also applies.)
   - **Severity 3.**
   - Fix: a summary of pages × copies = cost before confirming.
4. **Icon-only buttons** (arrow, lightning bolt).
   - **H6 Recognition rather than recall** and **H2 Match between system and the real world**. The lightning bolt doesn't mean "print and pay" to students.
   - **Severity 2.** It's mostly a first-use problem that users learn, but every new user hits it.
   - Fix: text labels ("Add another file", "Print and pay").
5. **Validation only on button press.**
   - **H5 Error prevention.** Errors could be stopped at the field: limit the file code to 6 characters and copies to 1–99, and check as the user types.
   - **Severity 2.**

Other valid answers:
- **H4**: Screen 2 looks the same as Screen 1, so users can't tell where they are.
- **H3**: there is no way to remove a document or go back.
- **H7**: no shortcut for re-printing the last job.
- **H10**: no help for "where do I find my file code?".

**Marking points per problem:**
- the problem is concrete;
- the **best-fit** heuristic is named and justified;
- severity is justified with **frequency, impact and persistence**.
"""),
    dict(t="l22", type="apply", q=r"""
Analyse an **elevator control panel** using the course's design concepts. The panel has:
- two columns of round floor buttons (B, 1–12), numbered bottom-left to top-right in column order;
- door buttons with the symbols ◀|▶ and ▶|◀;
- a red alarm button next to the door buttons;
- a floor display above the doors, which updates while moving;
- floor buttons that light up when pressed. Pressing a lit button does nothing.

For **affordances, signifiers, mappings, constraints, feedback, and transfer/population stereotypes**, describe how a feature relates to the concept, and name one **strength** or **problem** for each.
""", a=r"""
- **Affordances:** round, raised buttons afford pushing. Strength: there is no doubt about the operation.
- **Signifiers:** numbers and symbols signify each button's purpose.
  - Problem: the ◀|▶ and ▶|◀ symbols are **easily confused**, especially under time pressure.
  - Improvement: add text ("Open" / "Close") and a distinctive shape or colour.
- **Mappings:** a button layout that follows the building's floors gives a **natural spatial mapping**: higher floor, higher button.
  - Problem: column-order numbering (B–6 in the left column, 7–12 in the right) breaks this, so users must **search** instead of map.
- **Constraints:** the alarm is placed next to the door buttons, but nothing (no cover, no hold-to-activate) stops an accidental press.
  - Problem: a **description slip** risk (similar controls side by side). Add a physical constraint or move it away.
  - Strength: the panel only accepts valid floors.
- **Feedback:** lit buttons give immediate feedback that the press was registered, and the floor display shows progress, which narrows the **gulf of evaluation**.
  - Problem: pressing a lit button gives **no response**. Users who want to cancel a floor get nothing, and some keep pressing.
- **Transfer / population stereotypes:** people expect "1" or "G" to be the ground floor and "B" to be below it.
  - Problem: a building that labels its ground floor "L" or "0" breaks this expectation.
  - Strength: the arrow-based door symbols follow the common convention, even though they are hard to tell apart.

**Marking points:**
- each concept is defined correctly through the example;
- the strength or problem is specific to this panel;
- at least one improvement is suggested.
"""),
]
