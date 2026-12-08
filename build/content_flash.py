"""Flashcards: one 'front :: back' per line, grouped by topic id."""

FLASH = {
"l02": """
Design cycle (3 stages) :: Design → Prototype → Evaluate, repeated
Design lifecycle (6 stages) :: Empathize → Define → Ideate → Design → Prototype → Evaluate
Empathize methods :: Observation, interviews, surveys, empathy maps
Persona :: A specific, concrete description of a (fictional) user that captures a set of design requirements: needs, interests, constraints, abilities, goals, motivations
Why include atypical personas? :: They stress-test the design with edge cases (e.g. two 81-year-olds with vague goals and mixed payment)
How many core tasks should you describe? :: 3–5, chosen by importance and frequency, each connected to a persona
Task description rule 1 :: Say WHAT the user wants to do, not HOW
Task description rule 2 :: Make no assumptions about the interface (no buttons, menus or screens)
Task description rule 3 :: Be very specific: actual items, values and names
Task description rule 4 :: State constraints or goals: time, quality, persona constraints
Task description rule 5 :: Describe a complete job; follow the information over time; temporal and spatial breaks end a job
Importance × frequency grid: what goes top-right? :: Important AND frequent tasks: give them prime screen space and walk them through first
""",
"l03": """
Ideate :: Come up with many design ideas to explore the solution space; cheap to produce, cheap to discard
Design diamond phases :: Exploration (diverge) → Elaboration → Reduction (converge)
Four properties of sketches :: Fast, inexpensive, disposable, plentiful
Sources of design ideas :: Other systems, task analysis, similes and metaphors, design constraints
Lesson of the pottery study :: The class graded on quantity produced higher-quality work than the class graded on quality
Fidelity for a task-centred walkthrough :: Low- to medium-fidelity prototypes
""",
"l04": """
"Design is choice": the two places for creativity :: Generating meaningfully distinct options, and defining the criteria for choosing between them
10 plus 10, step 2 :: Generate 10+ different designs without judging; capture the essence, not the details
10 plus 10, step 3 :: Reduce (discard ideas without merit, get feedback) OR repeat step 2
10 plus 10, step 5 :: Produce 10 details or variations of the most promising concept
Detail vs variation :: A detail works out one part of the chosen concept; a variation is a different way to realize the same concept
10 plus 10, steps 6–7 :: Present to a group for feedback; sketch the ideas as they change and return to step 1, deeper in the funnel
""",
"l05": """
Goal of a task walkthrough :: To find problems with the design by attempting persona tasks step by step on it
Walkthrough Q1 :: Is the action successful?
Walkthrough Q2 :: Would the user have done the action in this way?
Walkthrough Q3 :: Would the user's knowledge be sufficient (know what to do, find the control, know it has the desired effect)?
Walkthrough Q4 :: Is the action possible given the user's situation?
Walkthrough Q5 :: Is the feedback understandable and sufficient?
What to do after finding a problem in a walkthrough :: Record it, assume it is fixed, and continue with the task
Walkthrough vs heuristic evaluation :: Walkthrough: driven by persona and task. HE: driven by principles, done by 3–5 independent evaluators
""",
"l06": """
Information architecture :: The organization of information in a UI: importance, workflow, navigation, findability
Four ways to organize information :: By task, by time, by name (alphabetical), by category
Visual goal: clear visual organization → component :: Layout
Visual goal: visual consistency → component :: Internal and external identity
Visual goal: navigational clarity → component :: Structure and sequencing
Visual goal: legibility and readability → component :: Typography and imagery
Four screen-design techniques :: Clustering, grids, visual economy, idioms
Gestalt: proximity :: Elements close together are perceived as a group
Gestalt: similarity :: Elements alike in size, shape, colour or orientation are perceived as grouped
Gestalt: common region :: Elements inside a shared boundary are grouped; the closed contour is seen as the boundary
Internal vs external consistency :: Internal: the same conventions throughout your app. External: follow platform conventions; deviate only for a clear user benefit
The four navigation questions :: Where am I? Where can I go? Where have I been? Where should I look first?
Six navigation structures :: Hub and spoke, hierarchy, linear/step-by-step, pyramid, fully connected, pan and zoom
Pyramid navigation :: Step-by-step sequence with a link back to the hub at each step
Typography rule of thumb :: 1–2 typefaces and 1–3 sizes
Icon labelling rule :: Except for the most familiar icons, always label them
Visual economy :: Minimize controls: keep only the necessary ones, move others to secondary windows, reduce clutter
Idioms: where to be careful :: Walk-up-and-use systems (e.g. kiosks), where users may not know the idiom
""",
"l07": """
Interaction cycle arrows (MVC) :: Human expresses → controller translates → model notifies → view presents → human perceives
GUI layers (top to bottom) :: Application, UI toolkit, windowing system, operating system, devices
Which layers does the programmer work with? :: The application and UI toolkit layers
Window system :: Gives apps windows, keeps the map of which app is where, and dispatches input with it
Window manager :: Controls how windows look and act: decoration, title bar, switching, virtual desktops
Is the desktop the window manager? :: No. The desktop is an application
JavaFX hierarchy from the window down :: Stage → Scene → root Pane → widgets
""",
"l08": """
Widget :: Packaged code for a UI control, with an API for creation and run-time control plus built-in interaction behaviour
Benefits of widgets :: Standard look and feel, usability through consistency, reliability, easier design, faster development
Buttons as "virtual input devices" :: They have no application model (only interaction state) and just generate events
Minimal-model widgets :: The model is built in: checkbox, radio button, toggle, text field, slider, spinner
Why are JavaFX Shapes treated as widgets? :: So they get layout and event handling
Parent class of everything in the JavaFX scene graph :: Node
Parent class of JavaFX simple widgets :: Control
textField.getText() vs textField.textProperty() :: The getter returns the String once; the property can be observed with listeners
Container widget :: A widget whose model is a list of other widgets; controls their layout, usually generates no events
Abstract model widget :: A complex widget (list, tree, table) with a separate model, connected by a translator via the Observer pattern
Why does adding to an ObservableList update a ListView? :: The ListView observes the list and redraws when it changes
Composite widget :: A reusable widget built by combining existing widgets, e.g. GreySelector = Label + Circle + TextField
Why must a composite widget extend StackPane, Region, etc.? :: Only Node descendants can be added to a layout
""",
"l09": """
What does the containment hierarchy control? :: Layout (containers) and event routing
Input event :: Something "interesting" happening on an input channel; delivered as an object holding data
Four types of events :: Device, filtered/calculated (enter, leave), window (resize, close), programmer-defined
Pseudo-event :: An event that isn't direct device input: calculated, window, programmer-defined, or timer events
Two steps of dispatch :: The window system picks the application; the application picks the widget
Bottom-up dispatch :: Deliver to the lowest, front-most widget; pass up to the parent if it's unused
Top-down dispatch :: Start at the top-level window and pass down until a widget can use it
Focus-based dispatch :: Send to the widget holding focus (keyboard), via pointers at the window-system and app levels
Why an event queue? :: It keeps events in order; the OS adds device interrupts and the loop takes them one at a time
Event loop :: while (not quit) { get next event; dispatch it }
Four generations of event binding :: Event tables → callbacks → object-oriented handling → publish-subscribe
JavaFX capture phase :: Top-down from the Stage to the target; event FILTERS run
JavaFX bubble phase :: Bottom-up from the target to the Stage; event HANDLERS run
How to stop an event's propagation in JavaFX :: event.consume()
Max times a click on a 6-deep node can be handled :: 12 (a filter and a handler at each of 6 nodes)
setOnAction vs textProperty listener on a TextField :: Action fires on Enter; the property listener fires on every change (keystroke)
Two ways to expose events from a composite widget :: A custom setOnAction-style handler, or a public property the app listens to
Which phase does setOnMousePressed register for? :: The bubbling phase (it's an event handler)
""",
"l10": """
Five layout approaches :: Fixed, stacked/linear, edge-anchored, variable intrinsic size, automated
Struts and springs :: Struts are fixed lengths; springs stretch as much as they can (edge-anchored layout)
Min / pref / max size :: Never smaller than min; pref is used initially; never bigger than max (Double.MAX_VALUE = unbounded)
HBox size aggregation :: Width = sum of the children's widths; height = max of their heights
VBox size aggregation :: Height = sum of the children's heights; width = max of their widths
Two stages of layout :: 1. allocate a parcel to each child; 2. place each child in its parcel (alignment, padding, fill)
Extra-width allocation :: Share extra space equally among children that can grow; cap anyone who would pass max and redistribute the rest
Tk packer "cavity" :: The remaining rectangular space; each widget takes a parcel from one side of it
BorderPane center :: Gets all remaining space after top/bottom (pref height, full width) and left/right (pref width)
GridPane constraints :: Row/column index, row/column span, h/v alignment, h/v grow
Grid for 2 boxes on top, 3 underneath :: 6 columns: top boxes span 3, bottom boxes span 2
""",
"l11": """
Model :: The data the application manipulates
View :: A visual display of the model; there can be several; redrawn on model change
Controller :: Receives input events, interprets them and calls model methods
381 MVC information flow :: Events → controller → model's public API → model notifies views → views read the model
Does the controller need a reference to the view? :: No. The view attaches handlers that call the controller
Gatekeeper pattern :: The model's public API is the only way the controller can change the model
Model → view communication used in the course :: Publish-subscribe: views register; the model notifies all subscribers
Why not store data in widgets? :: It breaks with new requirements: sorting, extra views, view-only modes
""",
"l12": """
Interaction model (iModel) :: A class holding view state shared by views and controllers: selection, tool, viewport, temporary objects
Four iModel rules :: Extra class; controllers and views can call it; it notifies views via pub-sub; it never talks to the model
Model or iModel: the list of shapes :: Model
Model or iModel: the current selection set :: iModel
Model or iModel: the viewport location and zoom :: iModel
Model or iModel: the rubber-band rectangle :: iModel (a temporary object)
Model or iModel: the current drawing tool :: iModel
Why not keep the selection in the view? :: With several views, each view would have to inform the others; the iModel lets all views subscribe to one source
""",
"l20": """
Imperative UI creation :: Variables for each widget; the UI is assembled step by step in code
Declarative UI creation :: The view declares its structure; no widget variables
Declarative UI updating :: Rebuild the view from state; the toolkit notices the change (reactivity)
Why is FXML a hybrid? :: Creation is declarative (XML) but updating is imperative (@FXML field via fx:id, then setText)
Manual publish-subscribe :: The programmer keeps the subscriber list and decides when to notify
Reactive system :: Observable state; the system registers subscribers, watches for changes and notifies automatically
Why is Flutter's ChangeNotifier "partly" reactive? :: It provides the mechanism, but you must still call notifyListeners()
""",
"l13": """
Direct manipulation (Shneiderman) :: A continuous representation of objects; rapid, incremental, reversible actions with feedback
Command language vs direct manipulation :: Verbs vs nouns
Mouse states :: Tracking ⇄ Dragging (button down / button up), with moves inside each
Touch states :: Out of range ⇄ Touching (no tracking state)
Why use state machines in controllers? :: Mouse verbs are overloaded; the state supplies the context that interprets each event
Transition label format :: Event / Context / Side effect
Blob demo: press on background, then drag :: Cancels the create (Pending Create → Ready)
Enum + switch structure :: One handler per event; a switch on the state inside; if-statements for context; side effect plus new state
State pattern in the course :: Abstract inner ControllerState with default handlers; anonymous instance per state; reassign currentState
""",
"l19": """
Ways to augment mouse input :: More buttons, modifier keys, time (long press, double-click), other channels (pressure, tilt)
Detecting a right-click in JavaFX :: The event is still MOUSE_PRESSED; check e.getButton() as context
Modifier as context :: Check e.isShiftDown() on the mouse event: simple, but no feedback until the click
Modifier as parallel states :: Key events switch states (Ready ⇄ ShiftReady): immediate feedback, and can handle changes mid-drag
How do you get a "500 ms elapsed" event? :: A side effect starts a timer; the timer finishing is a pseudo-event that drives a transition
Long press: release before the timer :: Stop the timer and go back to Ready
Two kinds of time-based input :: Within a threshold (double-click) vs held beyond a threshold (long press)
""",
"l14": """
Pixel model :: A frame buffer of colours, one per spot; quality = spatial resolution × colour depth
Indexed (colour-mapped) image :: Each pixel stores an index into a colour table (e.g. GIF, 256 colours)
Anti-aliasing :: Grey edge pixels that smooth jagged lines
Vector (stroke + region) pros :: Little memory; scales to any resolution (PDF, SVG, fonts)
HSV :: Hue (colour, 0–360°), saturation (purity), value (brightness)
Alpha in RGBA :: Opacity (the opposite of transparency); 1.0 = fully opaque
Retained mode :: You create shape objects and the toolkit keeps and repaints them (JavaFX Shape nodes)
Immediate mode :: You issue draw commands onto a surface; you redraw everything (Canvas + GraphicsContext)
""",
"l15": """
Control points :: The points stored to define a shape (line endpoints, rectangle corners, circle centre + radius)
Bounding box from control points requires… :: The convex hull property (it fails for a circle: use centre ± radius)
Point near a line test :: |Ax + By + C| ≤ tolerance, with the normalized implicit line equation
Circle hit test :: distance(point, centre) ≤ radius
Scale or rotate in place: steps :: Translate to the origin, scale/rotate, translate back
Order to call gc transforms for scale → rotate → translate :: gc.translate, then gc.rotate, then gc.scale, then draw at home coordinates
Why gc.save() / gc.restore()? :: GC transforms add up; restore stops them leaking into the next object
Interaction technique :: A fusion of input and output that lets a user accomplish a task
Where does a temporary creation object (e.g. an edge being drawn) live? :: In the iModel, until it is validated on mouse-up
Snapping :: Rounding the mouse position to a better place: a grid point or a point on an object
""",
"l16": """
Model → screen X :: screenX = (normX · worldW − viewLeft) · zoom
Screen → model X :: normX = (mouseX / zoom + viewLeft) / worldW
Where is the viewport state stored? :: In the iModel
Two problems with JavaFX ScrollPane :: Event conflicts (pan vs object drag) and scale problems (zoom)
World 2000 wide, viewLeft 900, object normX 0.55, zoom 1: screenX? :: 0.55·2000 − 900 = 200
Minimap :: Draws the whole world small with a rectangle for the viewport; dragging it changes the iModel viewport
""",
"l17": """
Single-selection mechanisms :: List traversal, selection panel, pointer-based
Multiple-selection mechanisms :: Modifier-click add/subtract, rubber band, lasso, select all, search/filter, traversal with modifier
Shift-click on an already-selected item :: Removes it from the selection (toggle)
Rubber band with add/subtract :: Toggle each item in the adjustment set (inside the band) in or out of the current set
Lasso inside test :: Fill the lasso on an off-screen bitmap; an item is inside if all its principal points land on filled pixels
Hit testing a rotated shape :: Inverse-transform the click into home coordinates, then use the simple contains test
Fitts' law :: MT = a + b·log2(2D/W)
Index of difficulty :: ID = log2(2D/W) bits
Ways to make selection faster :: Bring targets closer, bigger cursor hotspot, bigger targets in motor space, avoid occlusion, reduce clutter
""",
"l18": """
Why does a forward loop returning the first hit select the wrong object? :: Objects drawn later are on top, so the first hit is the bottom-most
Simple Z-order fixes :: Hit-test in reverse drawing order, or move the selected object to the end of the list
General Z-order solution :: Store z in the model; draw in increasing z; hit-test in decreasing z; bring to front with nextZ++
""",
"l21": """
Interaction design vs interface design :: Interaction design creates a technique for a specific task (selection, zoom, drag and drop…)
Post-WIMP examples :: Multi-touch, gesture and ink, 3D/VR/AR, tangible interaction
Noun-verb :: Select the object, then choose the action (direct manipulation)
Capability analysis covers… :: The human, the input device, the output device
Eight criteria for assessing an interaction :: Effectiveness, efficiency, errors, discoverability, memorability, natural mappings, predictability, satisfaction
Integrality vs separability :: Whether two dimensions (e.g. translate + rotate) should be controlled together or separately
""",
"l22": """
Norman's design concepts (8) :: Affordances, signifiers, constraints, mapping, feedback, transfer effects, population/cultural differences, conceptual models
Affordance :: The perceived and actual properties of an object that determine how it could be used
Hidden affordance :: The action is possible but not perceivable (e.g. Force Touch, swipe to delete)
False affordance :: Something looks like it supports an action it doesn't (a handle that is for scrolling)
Signifier :: "Advertising about the affordance": the cue that tells you where and how to act
Implicit vs explicit signifier :: Implicit: appearance or prior knowledge. Explicit: deliberate instructions ("Pull")
Visible constraints :: Perceivable limits on possible actions; more constraints mean fewer errors
Mapping :: The relationship between controls and their effects
Stove knobs: arbitrary / partial / full mapping possibilities :: 24 / 8 / 1
Gulf of execution :: The gap between a user's goal and the actions the system offers
Gulf of evaluation :: The gap between the system's state and the user's understanding of it; bridged by feedback
Feedback answers… :: What did I select? What mode am I in? How is the system interpreting my actions?
Positive vs negative transfer :: Old learning helps vs old learning conflicts
Population stereotype example :: Light switch down = off in North America but on in Britain
Mental model sources :: Affordances, constraints, mapping, positive transfer, cultural standards, instructions, interactions
""",
"l23": """
Heuristic :: A rule of thumb describing a feature of usable systems; used both as a design principle and as an evaluation criterion
H1 :: Visibility of system status
H2 :: Match between system and the real world
H3 :: User control and freedom
H4 :: Consistency and standards
H5 :: Error prevention
H6 :: Recognition rather than recall
H7 :: Flexibility and efficiency of use
H8 :: Aesthetic and minimalist design
H9 :: Help users recognize, diagnose and recover from errors
H10 :: Help and documentation
Response time: 0.1 s :: Perceived as instantaneous
Response time: 1 s :: Flow is uninterrupted but the delay is noticed
Response time: 1–10 s :: Flow is interrupted; show a busy indicator
Response time: over 10 s :: Past the limit of attention: show a progress bar and allow cancel
Which heuristic links to Norman's gulf of evaluation? :: H1 Visibility of system status
H3 strategies :: Cancel, universal undo, interrupt, quit, defaults, choices
Three kinds of consistency (H4) :: Consistency of effects, of language and graphics, of input (plus internal vs external)
Mistake :: Conscious deliberation leads to the wrong choice (intended action, wrong plan)
Slip :: Unconscious behaviour gets misdirected on the way to a correct goal; common in skilled users
Mode error :: Acting in one mode while thinking you're in another; reduce modes and make them visible
Capture error :: A frequent action takes over a rare one with the same start (e.g. Restart instead of Sleep); reduce with undo
Description error :: The intended action resembles nearby ones (Redo instead of Undo); reduce with rich feedback, checks, undo
Loss of activation :: Forgetting the goal partway; show the goal, or the path taken
Best form of error prevention :: Make errors impossible: allow only legal input (calendar widget, constraints)
H6 examples :: Recent files, browser history, font menus showing each font in its own style, GUI icons vs CLI recall
H7 strategies :: Accelerators (shortcuts, abbreviations, function keys), type-ahead, navigation jumps, customization, history
H9 rules for error messages :: Plain language, precisely indicate the problem, constructively suggest a solution
H10 principle :: Help is not a replacement for good design
Heuristic evaluation :: Systematic inspection of a UI by 3–5 independent evaluators against the heuristics
Problems found: 1 evaluator vs 5 :: About 35% vs about 75%
Three stages of heuristic evaluation :: Briefing session, evaluation period, debriefing session
Two passes in the evaluation period :: A task-based pass (interaction flow) and an element-based pass (specific elements)
Three factors in severity :: Frequency, size of effect (impact), persistence
Severity 0 :: Not a usability problem
Severity 1 :: Cosmetic
Severity 2 :: Minor usability problem
Severity 3 :: Major usability problem: important to fix
Severity 4 :: Usability catastrophe: imperative to fix
Four places problems are found :: A single location, two or more locations (compare), overall structure, something missing
HE advantages :: Cheap, fast, finds many problems, easy to learn, needs no end users, works on sketches
HE disadvantages :: Needs careful judgment (not a checklist), hard to simulate the real context, doesn't predict satisfaction, less credible than user tests
""",
"l24": """
Why group? :: Manipulate composite objects, organize a hierarchy, simplify selection and transformation, package for reuse
Design pattern behind Groupable :: The Composite pattern (component = Groupable, leaf = Box, composite = BoxGroup)
Why can't the model keep List<Box> once grouping exists? :: A BoxGroup isn't a Box; use polymorphism: List<Groupable>
Groupable core methods :: hasChildren, getChildren, contains, move, getLeft/Right/Top/Bottom (plus duplicate for copy/paste)
Group operation: model steps :: New group; add the selected items to it; remove them from the list; add the group to the list; return the group
Group operation: iModel steps :: Clear the selection; select the new group
Ungroup precondition :: Exactly one item selected, and it has children
Ungroup: model steps :: Remove the group from the list; add each child to the list; return the children
Ungroup: iModel steps :: Clear the selection; select each child
Are a group's children copies of the selected items? :: No. The same objects are moved into the group by reference
Pass-to-children transforms :: The group stores nothing; it forwards each transform to its children recursively; rotation and scaling use the group centre
Hierarchical transforms :: The group stores its own translation and rotation; children are adjusted to be group-relative at group time
Ungroup with hierarchical transforms :: Children must absorb the group's transform so they stay in place, still rotated
Drawing a hierarchy :: drawItem(item): if it has children, draw group decorations and recurse on each child; otherwise draw the box
Trace: move group {B,C,D} (pass-to-children) :: BoxGroup.move → B.move, C.move, D.move
Trace: move group (hierarchical) :: BoxGroup.move changes only the group's translation; no child calls
Who coordinates the model and iModel during group? :: The controller (the model never touches the iModel)
Clicking a child of a group selects… :: The group, because only top-level items are hit-tested
""",
"l25": """
"Undo is time travel": why it matters :: Lets users fix errors and explore with trial and error; reversibility is core to direct manipulation
Five undo design issues :: Pervasiveness, granularity, linearity, persistence, presentation
Pervasiveness :: Which actions can be undone: model, iModel (selection, viewport), external (save, email)?
Granularity :: The size of one undoable unit, e.g. a whole drag vs every mouse move
Linearity :: Whether actions can be undone out of order
Persistence :: How far back undo goes: the last action, the last N, the session, across sessions
Presentation :: How undo history is shown (history list, menu labels)
Baseline + forward undo :: Store the original model plus a log of actions; undo = reset to the baseline and replay actions 1..N−1
Limitations of baseline + forward undo :: Rebuilds every time, slow with many commands, logs no-op actions, every method must log
Checkpoints :: Several stored baselines that shorten forward-undo replay
Bonus of an action log :: Scripting and macros (record and replay)
Backward undo :: Apply the inverse of the last action to restore the previous state
Command pattern :: One class per action type with doIt() and undo(); stores the data both need
Inverse of move(dx, dy) :: move(−dx, −dy)
Inverse of group :: Ungroup (re-using the same group object)
What must a delete command store? :: The deleted data, captured before deleting, so undo can restore it
execute(c) :: c.doIt(); push c on the undo stack; clear the redo stack
undo() :: Pop the undo stack; c.undo(); push c on the redo stack
redo() :: Pop the redo stack; c.doIt(); push c on the undo stack
Why clear the redo stack on a new action? :: The redo history no longer applies (the grandfather paradox)
Alternative to two stacks :: One history list with a current-position pointer
One command per drag :: Move the model live during the drag; on release push one MoveCommand with the total dx/dy, without re-executing it
iModel-actions issue :: If tool or colour changes aren't on the stack, undo returns to an inconsistent state (new shapes get the wrong colour)
Destructive action :: An action with no computable inverse (greyscale, blur, crop)
Memento pattern :: Save the original state before a destructive action; undo restores it
Follow-on actions :: Extra changes triggered by an action (deleting a node deletes its links); store them in a compound command
Order for undoing a compound command :: Reverse order (restore the node before its links)
Reference-management bug :: Redoing a create makes a NEW object, so later commands still point at the old one and do nothing
Fix for the reference bug :: The command creates the object once and re-adds the SAME object on redo (if box == null create, else addBox)
""",
"l26": """
Four steps of data transfer :: Obtain from the source; store somewhere accessible; retrieve in the destination; use it
Three clipboard problems :: Data format, where to store it, what to do with the data
MIME type :: A standard data-type label (text/plain, image/png) that both apps can recognize
Two solutions to the format problem :: Standard data types (MIME), and storing several formats at once
Storing a custom object on the system clipboard :: Serialize it (JSON or XML), store a picture, or register a custom MIME type, plus fallbacks
Three possible relationships between a paste and its source :: No relationship; a link back to the source for editing; a live link that updates
System clipboard :: OS-level shared memory for transfer between apps; complex (formats, concurrency, security)
Why does an app clipboard hold a collection? :: Multiple selections are cut or copied as one unit
Cut (app clipboard) :: Remove the selected items from the model and put them on the clipboard
Copy (app clipboard) :: Leave the model unchanged; put deep copies of the selection on the clipboard
Paste (app clipboard) :: Add deep copies of the clipboard items to the model; select them in the iModel; the clipboard is unchanged
Why paste copies, not the clipboard items themselves :: So repeated pastes create independent objects
Reference copy :: b2 = b1; one object, two names
Shallow copy :: A new object, but referenced objects (e.g. the children list or children) are shared
Deep copy :: Duplicates the object and everything it references, recursively
Where is duplicate() declared and implemented? :: Declared in Groupable; implemented in Box (leaf copy) and BoxGroup (recursive copy of the children)
Other ways to copy objects :: A copy constructor, or overriding clone()
Copy-drag: Ctrl pressed mid-drag :: The box returns to its origin and a ghost follows the mouse
Copy-drag: Ctrl released mid-drag :: The ghost is deleted and the box moves to the cursor (a normal move)
Copy-drag: mouse released with Ctrl held :: A copy is added at the ghost's location; the ghost is deleted
Copy-drag states :: Ready, Dragging, Ctrl-Ready, Ctrl-Dragging
Where does the copy-drag ghost live? :: In the iModel (a temporary object)
Multi-clipboard motivation :: Pressing Ctrl-C instead of Ctrl-V overwrites the only copy of what you cut
Drop semantics :: Drop = paste + the target's own meaning (trash deletes, printer prints)
""",
"l27": """
Event-driven interaction :: User events change the model or iModel; redraws follow; no events means no redraws
Animation loop :: A timer tick changes the model or iModel; redraws follow, without user input
When event-driven isn't enough :: Autonomous objects, external data sources, operations without events, rate control
Timer tick in MVC terms :: A pseudo-event; the notify → redraw path is unchanged
Five reasons to animate :: Understandable transitions, drawing attention, feedback, teaching how the UI works, branding
Causality problem with autonomous changes :: The display changes without a user action, so users are confused or don't notice
Three Disney principles used in UIs :: Squash and stretch, anticipation, slow in / slow out
Slow in, slow out :: Accelerate at the start and decelerate at the end instead of constant speed (easing)
AnimationTimer :: JavaFX per-frame callback handle(long now) on the FX thread; the preferred animation loop
Problem with Timer/TimerTask :: It runs on a background thread, so UI updates need Platform.runLater
JavaFX Transitions vs Timelines :: Transitions animate one property with easing built in; Timelines are compound keyframe animations
""",
}
