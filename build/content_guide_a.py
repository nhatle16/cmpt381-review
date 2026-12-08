"""Study-guide cards for L02–L09."""

CARDS_A = [
    # ---------------- L02 ----------------
    dict(t="l02", title="Design cycle and design lifecycle", body=r"""
The course treats design as a **loop**, not a straight line.

- **Design cycle:** Design → Prototype → Evaluate → back to Design.
- **Design lifecycle (expanded):** Empathize → Define → Ideate → Design → Prototype → Evaluate → repeat.

| Stage | Question it answers | Course method |
|---|---|---|
| Empathize | Who are the users? What do they do? What do they need? | Observation, interviews, surveys, empathy maps |
| Define | Exactly which users and which tasks? | Personas, task descriptions |
| Ideate | What are many different ways to solve it? | Sketching, 10 plus 10 |
| Prototype | How can we make the idea testable? | Sketches, low-fidelity prototypes |
| Evaluate | What is wrong with the design? | Task walkthroughs (L05), heuristic evaluation (L23) |
""", exam=r"""
- MCQ: "Which stage does a task walkthrough belong to?" (Evaluate.)
- Short answer: why is design iterative? Early evaluation finds problems while they are still cheap to fix.
""", traps=r"""
- Evaluation is not the end of the process. Its results feed the next Design round.
"""),
    dict(t="l02", title="Personas", body=r"""
A **persona** is a specific, concrete description of an (imagined) user. It captures a specific set of **design requirements**.

- Ask exactly who would use your system. Include **typical and atypical** users.
- Record the relevant characteristics: **needs, interests, constraints, abilities, goals, motivations**.
- The class template ("Lilian", 25, third-year Art History student) has five parts:
  - Name
  - Demographics and background
  - Goals and needs
  - Motivations
  - Experience with technology

**Why bother:** "the user" means everyone, so it constrains nothing. A persona's details become requirements. For example:
- "impatient when slowed down" → the common tasks must be fast;
- "sketches with a stylus" → the app needs pen input;
- "81 years old" → it needs large targets and simple wording.
""", exam=r"""
- Write a persona for a given scenario, then explain how two of its details change the design.
- Explain what an *atypical* persona adds. It stress-tests the design with edge cases, like Ellen and June in L05.
""", traps=r"""
- A persona is not a demographic summary ("students aged 18–25"). It has to be specific enough to rule designs in or out.
"""),
    dict(t="l02", title="Writing good task descriptions", body=r"""
Pick **3–5 core tasks**, chosen by importance and frequency, and **connect each to a persona**. Then follow five rules:

1. Say **what** the user wants to do, **not how** they would do it.
2. Make **no assumptions about the interface**: no buttons, screens or menus.
3. Be **very specific**. Name the actual items, values and people.
   - Julie checks speeds from 30 to 50 kph in steps of 5.
   - Eisha's feeder gives 10 g of flakes at 9 am and 15 g of pellets at 9 pm, for two weeks.
4. **State constraints or goals**:
   - time: "as fast as possible", "under 15 seconds";
   - quality: how much room for error;
   - anything the persona adds.
5. Describe a **complete job**, not a list of features.
   - Follow the information over time: where does it come from, and where does it go next?
   - Temporal and spatial breaks mark where a job ends.
""", exam=r"""
- "Critique this task description and rewrite it." For example, "The user logs in, clicks Search and types a movie name" breaks rules 1, 2 and 3.
""", traps=r"""
- Mentioning any UI element ("selects from the dropdown") breaks rule 2, even if it seems harmless.
"""),
    dict(t="l02", title="Importance × frequency grid", body=r"""
A 2×2 grid for choosing which tasks matter most. Squash-court booking example:

| | Less frequent | More frequent |
|---|---|---|
| **More important** | Edit a booking, update profile | Book a court, cancel a booking, find your booking |
| **Less important** | Find out hours played | Record win/loss |

The grid is used twice:
- **L02:** choose the core tasks for walkthroughs (start top-right).
- **L06:** give important, frequent tasks prime screen space. Put rare tasks in menus or secondary screens.
""", exam=r"""
- Place 4–6 tasks for a new app into the grid, then say which ones get top-level buttons.
"""),
    # ---------------- L03 ----------------
    dict(t="l03", title="Ideation and the design diamond", body=r"""
**Ideate** means coming up with design ideas: exploring the **solution space** before committing.
- Ideas should be **cheap to produce and cheap to discard**.
- Aim for **divergence**, so you don't lock into your first idea and you can combine and compare ideas.
- The main tool is **sketching**.

**Design diamond:**
1. **Exploration** (diverge, many ideas).
2. **Elaboration**.
3. **Reduction** (converge, pick and refine).

**Where ideas come from:**
- other systems;
- task analysis;
- **similes and metaphors** ("a shopping site is like a catalog / a real store / a butler");
- **design constraints** ("a checkout UI with no words", "checkout in 30 seconds").

**Pottery study:** one class was graded on quantity and one on quality. The *quantity* group made the better pots, because they learned by doing.
""", exam=r"""
- MCQ on which phase of the diamond a step belongs to.
- Explain why early ideas should be cheap.
"""),
    dict(t="l03", title="Sketches and prototype fidelity", body=r"""
**Sketching** lets you think through ideas and show them to others very early. Sketches are:
- **fast**
- **inexpensive**
- **disposable**
- **plentiful**

A sketch is obviously not a real UI, and it has minimal detail (only what the task needs).

**From sketches to systems:** fidelity rises as the design matures.

| Design activity | Fidelity |
|---|---|
| Brainstorm ideas and representations | Many sketches |
| Choose a representation | Sketch variations and details |
| Rough out interface style | Sketches, low-fidelity prototypes |
| Task-centred walkthrough and redesign | Low- to medium-fidelity prototypes |
| Fine-tune screen design | High-fidelity prototypes |
| Heuristic evaluation and redesign | Limited field testing |
| Usability testing | Alpha/beta tests → working system |
""", traps=r"""
- High fidelity too early has two costs. Reviewers comment on colours and fonts instead of concepts, and designers become reluctant to throw work away.
"""),
    # ---------------- L04 ----------------
    dict(t="l04", title="The 10 plus 10 method", body=r"""
"**Design is choice.**" There are two places for creativity:
1. generating **meaningfully distinct options**;
2. defining the **criteria** you choose with.

**The seven steps:**
1. **State the design challenge.**
2. **Generate 10+ different designs.** Don't judge yet. Capture the essence, not the details.
3. **Reduce** (discard ideas without merit, get feedback) **or repeat** step 2.
4. **Choose the most promising concept.**
5. **Produce 10 details or variations** of that concept.
6. **Present to a group.** Ask for positives, improvements and redesign suggestions.
7. **Sketch ideas as they change**, then return to step 1, deeper in the funnel.

**Detail vs variation** (phone-pairing example, camera concept):
- A **detail** works out one part of the chosen concept: the startup dialog, image capture, the transfer menu.
- A **variation** is a different way to realize the same concept: flash-pattern pairing, fiducial-tag pairing, panorama pairing.
""", exam=r"""
- List the steps in order.
- Given a challenge (e.g. "unlock a bike-share bike without an app"), produce 5 distinct concepts, then 3 variations of one.
"""),
    # ---------------- L05 ----------------
    dict(t="l05", title="Task walkthrough: the five questions", body=r"""
A **task walkthrough** tests an early design (even a sketch) against a persona's task. Its goal is to **find problems with the design**.

**Procedure:** pick a sketch and a task description. For each step of the task, carry out the action on the sketch and ask:

1. **Is the action successful?**
2. **Would the user have done the action this way?**
3. **Would the user's knowledge be sufficient?** Would they know what to do, find the control, and know it would have the desired effect?
4. **Is the action possible given the user's situation?** (Hands full, gloves on, in a noisy lobby.)
5. **Is the feedback understandable and sufficient?**

Any "no" means you have **found a problem**. Record it, **assume it is fixed**, and continue.
""", exam=r"""
- Walk a given task through a described or sketched UI, step by step, naming which question fails at each problem.
- Compare with heuristic evaluation (L23). A walkthrough is **task- and persona-driven**. Heuristic evaluation is **principle-driven** and done by 3–5 evaluators.
""", traps=r"""
- Don't stop at the first problem. Assume it is fixed and carry on through the task.
- Question 4 is about the user's *situation*, not their knowledge.
"""),
    dict(t="l05", title="Running walkthroughs well", body=r"""
- **Make sketches runnable:** use paper screens and overlays for state changes, and have someone swap the papers as the "user" acts.
- **Use typical and atypical scenarios.**
  - Typical: Amin (34) buys 3 matinee tickets by debit.
  - Atypical: Ellen and June (both 81) want "that new movie with the nice young man from Forrest Gump" at the next show, paying with one coupon and one credit card.
  - Atypical cases expose vague goals, mixed payment and accessibility problems.
- **Where it sits:** the Evaluate stage, the *reduction* side of the design diamond. It is the method for **early-stage sketches**, before heuristic evaluation or usability testing.
"""),
    # ---------------- L06 ----------------
    dict(t="l06", title="Information architecture", body=r"""
**Information architecture** is the organization of information in a UI. It asks:
- What is most important?
- What is the workflow?
- How will people navigate?
- How will people find what they're looking for?

**Four ways to organize information:**
- by **task** (step by step);
- by **time** (chronological);
- by **name** (alphabetical);
- by **category** (like a table of contents).
""", exam=r"""
- Pick an organization for a new app (e.g. a recipe app: by category; a tax wizard: by task) and justify it.
"""),
    dict(t="l06", title="Visual design goals and their components", body=r"""
Graphic design carries the information architecture to the eye. Each goal has a matching component of the visual language. **Memorize the pairs:**

| Goal | Component |
|---|---|
| Clear visual organization | **Layout** |
| Visual consistency | **Internal and external identity** |
| Navigational clarity | **Structure and sequencing** |
| Legibility and readability | **Typography and imagery** |

The slides also list theme, mood, values and brand.

The four screen-design techniques are **clustering, grids, visual economy and idioms**.
""", exam=r"""
- "Which component addresses navigational clarity?" (Structure and sequencing.)
"""),
    dict(t="l06", title="Gestalt principles", body=r"""
Gestalt principles describe how people **perceive grouping**. Clustering in UIs relies on them.

- **Proximity:** things close together seem to belong together. Changing the spacing of a dot grid turns rows into columns. Use spacing to group related fields.
- **Similarity:** things that look alike (in **size, shape, colour or orientation**) seem grouped.
- **Common region:** things inside a shared boundary seem grouped. The closed contour is perceived as the boundary (cards, panels, group boxes).
- **Closure:** we perceive incomplete shapes as whole. (These slides were images; this is the standard definition.)

**Clustering** links related elements and separates unrelated ones using borders, **negative (white) space** and alignment.
""", exam=r"""
- Apply-your-knowledge: "This settings screen is confusing. Which Gestalt principle would you use to fix it, and how?"
""", traps=r"""
- Proximity often beats similarity: equally spaced items read as one group even when coloured differently.
"""),
    dict(t="l06", title="Internal and external consistency", body=r"""
- **Internal consistency:** the same conventions throughout *your* app.
  - Use the same icons, button labels and placement in every dialog.
  - The bad example was three dialogs with different icons and "Okay" vs "Dismiss" buttons.
  - Application-specific **grids** encourage internal consistency.
- **External consistency:** follow the **platform's** style and layout conventions.
  - **Deviate only when it gives the user a clear benefit.**

This links to **H4 Consistency and standards** (L23) and **transfer effects** (L22).
"""),
    dict(t="l06", title="Navigation: four questions and six structures", body=r"""
**The four navigation questions:**
- Where am I?
- Where can I go?
- Where have I been?
- Where should I look first?

**Guidelines:**
- Give an initial focus and a task path.
- Add shortcuts (global navigation) for frequent items.
- Follow the user's conceptual model of the task and culture.
- Avoid long paths and deep hierarchies.

**Navigation structures** (be ready to sketch them):

| Structure | Shape | Typical use |
|---|---|---|
| Hub and spoke | Central hub; each spoke returns to the hub | Phone home screen |
| Hierarchy | Tree | File system, settings |
| Linear / step-by-step | Chain | Wizard, checkout |
| Pyramid | Step-by-step, plus a link back to the hub at each step | Slideshow with an index |
| Fully connected | Every page links to every other | Small sites with top tabs |
| Pan and zoom | One big canvas at different scales | Maps |
"""),
    dict(t="l06", title="Typography and imagery", body=r"""
- **Typography:**
  - Use **1–2 typefaces** (normal, italic, bold) and **1–3 sizes**.
  - Typesetting matters: size, word and line spacing, line length, indentation. Break lines at sensible phrase boundaries.
- **Imagery:**
  - Signs, icons and symbols range from **concrete to abstract**.
  - **Icon design is hard. Except for the most familiar icons, always label them.**
  - Use a consistent **image family**, and relate image position to image type.
  - Ask whether each image actually helps the user.
"""),
    dict(t="l06", title="Grids", body=r"""
A **grid** organizes window components on horizontal and vertical lines, so related components align.

- **What it gives:**
  - Organization: contrast for dominant elements, grouping by proximity, visible structure, alignment.
  - Consistency: location, format, repetition.
- **An annotated dialog grid** specifies:
  - widget-to-widget and window-to-widget spacing;
  - a standard icon set;
  - the format of variable content;
  - the message font (e.g. Arial 14, left-aligned);
  - fixed components (No / OK buttons).

Every dialog built on that grid then looks the same, which gives internal consistency.
"""),
    dict(t="l06", title="Visual economy and idioms", body=r"""
**Visual economy** means minimizing the number of controls:
- include only the necessary ones;
- remove the others, or move them to secondary windows;
- reduce clutter so information isn't hidden.

A long form can be split into groups. **Tabs** encapsulate related items well but can be overdone.

**Idioms** are familiar ways of using GUI components. Examples:
- window manipulation, toolbars, tooltips;
- WYSIWYG displays;
- pull-down and cascading menus;
- dialog box items;
- standard typographic controls.

Idioms build on computer literacy and suit casual to expert users. **Apply them carefully in walk-up-and-use systems** (kiosks), where users may not know them.
"""),
    dict(t="l06", title="Graphical redesign procedure", body=r"""
The worked redesign of the "Document Preview Options" dialog followed five steps:

1. **Use a grid** for layout and consistency. Identify the standard components (title bar, labels, buttons) and lay out rows and columns.
2. **Decide visual qualities:**
   - typography (e.g. first-order labels in 10 pt bold, second-order in 10 pt normal);
   - white space between groups;
   - standard widgets.
3. **Map relationships and navigational structure** onto the grid. Group related options.
4. **Economize:**
   - merge windows (the Sound and Sort dialogs collapse into one);
   - replace extra dialogs with "None + Browse…" controls.
5. **Economize further:** ask whether anything else (the image) can go. Compare the versions.
""", exam=r"""
- Apply-your-knowledge: given a cluttered dialog, describe your redesign using these steps and name the principle behind each change.
"""),
    # ---------------- L07 ----------------
    dict(t="l07", title="The interaction cycle and MVC", body=r"""
The architecture of interactive systems maps the human's loop onto MVC:

1. The human **expresses** an action, which reaches the **controller**.
2. The controller **translates** it into a change on the **model**.
3. The model **notifies** the **view**.
4. The view **presents** the change. The human **perceives** it and updates their **mental model**.

**Thermostat example:**
- The user thinks "too cold" and drags the slider (express).
- The controller turns the mouse events into "set temp 20 → 22" (translate).
- The model changes and notifies (notify).
- The view redraws the slider (present).
""", exam=r"""
- Label the arrows of the loop. Map a new scenario (e.g. a volume knob) onto express, translate, notify and present.
"""),
    dict(t="l07", title="Layered architecture of a GUI", body=r"""
The layers, from top to bottom:

- **Application:**
  - decides what to do with user input;
  - manipulates widgets;
  - does custom repainting.
- **UI toolkit** (JavaFX, Swing, Qt, GTK, Flutter):
  - provides high-level widgets;
  - handles input events;
  - supports layout and graphics.
- **Windowing system:**
  - puts each application in its own window;
  - handles resize, close and iconify;
  - enforces a presentation style.
- **Operating system:**
  - turns device signals into events;
  - provides low-level drawing APIs.
- **Devices:** input and output hardware, through drivers.

**The programmer works only with the application and toolkit layers**, and can talk to the window manager. The layers are the same on desktop, mobile and wall displays; only the toolkit's capabilities differ.
"""),
    dict(t="l07", title="Window system vs window manager", body=r"""
| Window **system** | Window **manager** |
|---|---|
| Controls the mouse, keyboard and monitor, and gives applications their windows | Controls how windows **look and act** |
| Keeps a **map of which application is where** and uses it to **dispatch input** | Decoration, title bar, window switching, virtual desktops |
| Example: X Windows, Wayland | Example: Metisse (3D) |

- **The "desktop" is not the window manager.** It is an application.
- **Microsoft Windows combines** the OS, window system, window manager and desktop.
"""),
    dict(t="l07", title="JavaFX application skeleton", body=r"""
```java
public class HelloWorld extends Application {
    @Override
    public void start(Stage stage) {
        Button btn = new Button("Say Hello");
        btn.setOnAction(e -> System.out.println("Hello!"));
        StackPane root = new StackPane();
        root.getChildren().add(btn);
        Scene scene = new Scene(root, 300, 250);
        stage.setScene(scene);
        stage.show();
    }
    public static void main(String[] args) { launch(args); }
}
```
The pattern:
- `extends Application` and override `start(Stage)`;
- build the widgets and attach handlers;
- add them to a root pane with `getChildren().add`;
- create `new Scene(root, w, h)`, then call `stage.setScene()` and `stage.show()`;
- `main` calls `launch()`.

**Hierarchy:** Stage → Scene → root Pane → widgets.
"""),
    # ---------------- L08 ----------------
    dict(t="l08", title="What widgets are", body=r"""
**Widgets** are UI controls and components: buttons, menus, sliders, scrollbars.
- They are **packaged code**, with an API for creation and run-time control, and built-in run-time user interaction and behaviour.
- MIT's Project Athena coined "widgets" in 1984, and today's widgets are mostly the same.

**Benefits:**
- a standard look and feel;
- better usability (learned once, consistent);
- more reliable implementation;
- easier design and faster development.

**Categories:**
- basic controls (get input, show simple state);
- uneditable information displays;
- editable displays;
- **containers** (top-level and internal).
"""),
    dict(t="l08", title="Simple widget taxonomy", body=r"""
- **Virtual input devices: buttons.** They have **no application model**, only interaction state, and just generate events.
- **Widgets with a minimal model**, where the model is built into the widget:
  - state values: checkbox, radio button, toggle;
  - text widgets;
  - number widgets: slider, spinner.
- **Information widgets:** labels, and **Shapes** in JavaFX (Circle, Rectangle, Line, Path, Text).
  - Shapes are treated as widgets so they get **layout and event handling**.
- **Large but still simple:** file dialog, colour picker.

**Not simple in JavaFX:** list boxes. They are **abstract model widgets**.
"""),
    dict(t="l08", title="JavaFX class hierarchy", body=r"""
- **`Node`** is the parent class of everything in the scene graph.
- `Node` → `Parent` → `Region`:
  - → **`Control`**, the parent of all simple widgets: `Labeled` → `ButtonBase` → `Button`, `CheckBox`; also `TextInputControl`, `Slider`, `ListView`.
  - → `Pane` → `HBox`, `VBox`, `StackPane`, `BorderPane`, `GridPane`, ….
- `Node` → **`Shape`** → `Circle`, `Rectangle`, `Line`, ….

**Inheritance abstracts common functionality:** appearance, state, event handling, painting, layout of children (for containers), and size and position.

**Button API:**
- constructors: `Button()`, `Button(String)`, `Button(String, Node graphic)`;
- methods: `setOnAction(EventHandler<ActionEvent>)` (from `ButtonBase`), `getText()`, `setText()`, `setDisable(boolean)`.
""", traps=r"""
- Only `Node` descendants can be added to a layout. That is why composite widgets extend a container class.
- The slide writes `setDisabled`. The real method is `setDisable`.
"""),
    dict(t="l08", title="Reading widget values: getters vs properties", body=r"""
- **Convenience getters:** `textField.getText()` returns a `String`; `slider.getValue()` returns a `double`.
- **Properties** hold the value and can be observed:
  - `textField.textProperty()` returns a `StringProperty`;
  - `slider.valueProperty()` returns a `DoubleProperty`, and `.get()` returns the `double`.
- **Listeners attach to properties:**

```java
slider.valueProperty().addListener((obs, oldV, newV) ->
    System.out.println("now " + newV.intValue()));
```
Use a property when you need to **react whenever the value changes**. Use a getter to read it once.
"""),
    dict(t="l08", title="Containers and the scene graph", body=r"""
A **container's model is a list of other widgets**.
- Containers **generally do not generate events** themselves.
- They **control layout** of their children.
- They are used for top-level windows and for organizing content inside windows. HBox and VBox are the most useful; menus and tabs are also containers.

The **containment hierarchy** in JavaFX is the **scene graph**. It controls both **layout** (L10) and **event routing** (L09).
"""),
    dict(t="l08", title="Abstract model widgets", body=r"""
Complex widgets (lists, trees, tables, rich text) **separate their model** from the widget:
- the model can be populated and changed separately;
- the interaction is still defined in the widget;
- the model is connected to the widget by a **translator**, using the **Observer pattern**.

```java
ObservableList<String> names = FXCollections.observableArrayList("Julia", "Ian", "Sue");
ListView<String> list = new ListView<>(names);   // list redraws when names changes

FilteredList<String> filtered = new FilteredList<>(names, s -> true);
ListView<String> list2 = new ListView<>(filtered);
filterInput.textProperty().addListener(o ->
    filtered.setPredicate(s -> s.contains(filterInput.getText())));
```
""", exam=r"""
- Explain why `names.add("Bob")` updates the screen with no extra code: the ListView observes the ObservableList. (This is the reactive idea from L20.)
"""),
    dict(t="l08", title="Composite widgets", body=r"""
Creating widgets from scratch is hard. **Combining existing widgets into a composite** is easy and reusable (Assignment 2).

```java
public class GreySelector extends StackPane {        // must be a Node subclass
    private Circle circle = new Circle(40);
    private TextField entry = new TextField("100");
    public GreySelector(String text) {
        VBox root = new VBox(5);
        root.setAlignment(Pos.CENTER);
        circle.setFill(Color.gray(100 / 255.0));
        root.getChildren().addAll(new Label(text), circle, entry);
        getChildren().add(root);
    }
}
// app: new HBox(new GreySelector("One"), new GreySelector("Two"))
```
Two open questions follow:
1. How does the app hear about changes **without making the inner widgets public**? See the card *Exposing events from a composite widget* (L09).
2. How do you add it to a layout? Extend a container (`StackPane`, or `Region` in L10), because only `Node`s can be added.
"""),
    # ---------------- L09 ----------------
    dict(t="l09", title="Containment hierarchy", body=r"""
Containers hold widgets, including other containers, which forms a **tree**.
- **Containers control layout.**
- **The containment hierarchy controls event routing.**

The class example:
```
Stage
 └ Scene
    └ VBox1
       ├ HBox1
       │  ├ Button1
       │  ├ Button2
       │  ├ VBox2 ─ Button3, Button4, Button5
       │  └ Button6
       ├ Button7
       └ Button8
```
""", exam=r"""
- "Draw the containment hierarchy for this screenshot." Start at Stage → Scene → root pane. Every nested box in the picture is a container node, and every leaf is a widget.
"""),
    dict(t="l09", title="What an event is", body=r"""
An **input event** is something "interesting" happening on an input channel: mouse down, drag, key press, wheel turn.

- **Events are objects that hold data**, in a class hierarchy (`javafx.event.Event`).
  - Mouse events carry the button, pressed/released, and the location.
  - Key events carry the key, pressed/released, and modifiers.
  - Action events usually need no data.
- **Four types of event:**
  1. **Device events:** mouse button down, wheel turned.
  2. **Filtered or calculated events:** enter, leave, scroll.
  3. **Window events:** resize, close.
  4. **Programmer-defined events:** "message arrived", "calculation finished".
- Types 2–4 are **pseudo-events**: not direct device input. Timer ticks (L19, L27) are pseudo-events too.
- The application **registers interest**. When the event happens, the toolkit **calls an application method and passes in the event object**.
"""),
    dict(t="l09", title="Dispatch strategies", body=r"""
Dispatch happens in **two steps**:
1. the **window system decides which application** (using its map of screen regions);
2. the **application decides which widget** (using the containment hierarchy).

**Three strategies:**
- **Bottom-up:** deliver to the **lowest, front-most** widget under the cursor. If it doesn't need the event, **pass it up** to the parent.
- **Top-down:** start at the top-level window and **pass it down** until a widget can use it.
- **Focus-based:** the window system keeps a pointer to the right app, and the app keeps a pointer to the right widget. Used for **keyboard focus**, which can be handled three ways:
  1. use the mouse position;
  2. remember a focus window (click-to-type, Tab to cycle);
  3. let the application set focus explicitly.

JavaFX does **top-down, then bottom-up** (capture, then bubble).
"""),
    dict(t="l09", title="Event loop and event queue", body=r"""
```
initialize
while (not time to quit) {
    get next event E
    dispatch event E
}
```
- The **toolkit** implements the main loop (`launch()` starts it in JavaFX).
- The OS turns device interrupts into events on a **queue**, so events are **processed in order**. Each layer (OS, toolkit, app) can have its own queue.
  - Example queue: move (22,33), move (40,30), down (45,34), up (46,35).
- Consequence: a long-running handler **blocks the loop**, and the UI freezes. This is why animation uses timers (L27).
"""),
    dict(t="l09", title="Binding events to code: four generations", body=r"""
1. **Event tables:** indexed by event type (0–255), holding pointers to handler functions, one table per window.
2. **Callbacks:** named events bound to code, e.g. Tk `bind .canvas <Button-3> "showMenu %x %y"`, or `button .b -command myProc`.
3. **Object-oriented:** event code moves into objects. `dispatch(e)` calls `window.handleEvent(e)`, which handles the event or passes it to a child.
4. **Publish-subscribe:**
   - widgets **register interest**;
   - the **publisher** (usually the toolkit) **notifies all subscribers**;
   - in JavaFX these are **event handlers** and **listeners**.

Publish-subscribe comes back in MVC: the model is the publisher and the views are the subscribers (L11).
"""),
    dict(t="l09", title="Attaching handlers in JavaFX", body=r"""
**Three ways to attach:**
- convenience methods: `node.setOnMousePressed(h)`, `button.setOnAction(h)`;
- `node.addEventHandler(MouseEvent.MOUSE_CLICKED, h)`, which runs in the **bubbling** phase;
- `node.addEventFilter(MouseEvent.MOUSE_CLICKED, h)`, which runs in the **capturing** phase.

**Four coding idioms:**
```java
class ButtonHandler implements EventHandler<ActionEvent> {       // 1 named class
    public void handle(ActionEvent e) { System.out.println("Hi"); }
}
btn.setOnAction(new ButtonHandler());
btn.setOnAction(new EventHandler<ActionEvent>() {                // 2 anonymous class
    public void handle(ActionEvent e) { System.out.println("Hi"); }
});
btn.setOnAction(e -> System.out.println("Hi"));                  // 3 lambda
btn.setOnAction(this::handleClick);                              // 4 method reference
```
`EventHandler<T extends Event>` is a functional interface with one method, `void handle(T e)`. That is why a lambda works.

**Class-specific handlers:**
- `setOnAction`: Button, ComboBox, Menu, TextField;
- `setOnEditCommit`: ListView, TableColumn, TreeView;
- `setOnCloseRequest`: Window.
"""),
    dict(t="l09", title="Capture and bubble: filters vs handlers", svg="dispatch", body=r"""
JavaFX dispatch has **two phases** along the path from the Stage to the target:

1. **Capture (top-down):** **event filters** run, from the Stage down to the target.
2. **Bubble (bottom-up):** **event handlers** run, from the target back up to the Stage.

- Filters and handlers use the **same `EventHandler` interface**; they are just called at different times.
- Clicking Button3: the path is Stage → Scene → VBox1 → HBox1 → VBox2 → Button3, which is 6 nodes. Each can see the event twice, so it **could be handled up to 12 times**.
- **`event.consume()`** stops all further processing.
- Use a **filter on a parent** to intercept events before children see them (e.g. block clicks while a mode is active). Use **handlers** for normal reactions.
""", exam=r"""
- "In what order do these print?" given filters and handlers on several nodes. Write out every filter top-down, then every handler bottom-up, and stop at the first `consume()`.
""", traps=r"""
- JavaFX "bubbling" is not Olsen's "bubble-out". Use the JavaFX meaning.
- `setOnX(...)` registers a **handler** (bubble phase), not a filter.
"""),
    dict(t="l09", title="setOnAction vs a property listener", body=r"""
```java
textField.setOnAction(e -> ...);                           // fires when the user presses Enter
textField.textProperty().addListener((obs, o, n) -> ...);  // fires on every keystroke
slider.valueProperty().addListener((obs, o, n) -> ...);    // fires continuously while dragging
```
- **EventHandlers** are the main mechanism for input events.
- **Listeners** (`ChangeListener` with `(observable, oldValue, newValue)`) are for **property changes**.
""", exam=r"""
- "A live-search box should filter as the user types. Which do you use?" A text-property listener, not `setOnAction`.
"""),
    dict(t="l09", title="Exposing events from a composite widget", body=r"""
**The problem:** the app needs to know when GreySelector's private TextField changes, without making it public.

**Solution A: mimic `setOnAction` with a custom handler.**
```java
private EventHandler<ActionEvent> handler = null;
public void setOnAction(EventHandler<ActionEvent> h) { handler = h; }
// constructor: entry.setOnAction(this::setValue);
private void setValue(ActionEvent e) {
    circle.setFill(Color.gray(Integer.parseInt(entry.getText()) / 255.0)); // internal update
    if (handler != null) handler.handle(e);                               // then tell the app
}
// app: gs.setOnAction(this::handleGreyChange);
```

**Solution B: expose a property.**
```java
private final IntegerProperty grey = new SimpleIntegerProperty(100);
public IntegerProperty greyProperty() { return grey; }
private void setValue(ActionEvent e) { grey.set(Integer.parseInt(entry.getText())); }
// app: gs.greyProperty().addListener((obs, o, n) -> handleGreyChange());
```
""", traps=r"""
- The slide code has bugs worth spotting:
  - `setListener` should be `addListener`;
  - the property is never initialized;
  - the handler is called without a null check.
"""),
    dict(t="l09", title="Life of a mouse click", body=r"""
1. **User:** clicks the mouse button.
2. **OS:** button clicked at screen position X,Y.
3. **Window system:** mouse event in window Z, at window-relative X1,Y1.
4. **UI toolkit:**
   - dispatches the event (top-down, bottom-up or focus-based);
   - checks each widget for registered handlers;
   - invokes the code.
5. **Application:** your handler method carries out the action.
"""),
]
