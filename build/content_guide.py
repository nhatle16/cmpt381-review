"""Units, topics (with priority) and concept cards for the study guide.

Card fields: t (topic id), title, body (markdown), exam, traps (markdown, optional),
svg (key in diagrams.DIAGRAMS, optional), verify (True when content is reconstructed, not on slides).
"""
from content_guide_a import CARDS_A
from content_guide_b import CARDS_B
from content_guide_c import CARDS_C

UNITS = [
    ("u1", "Unit 1 · Design process (L02–L05)"),
    ("u2", "Unit 2 · Screen design (L06)"),
    ("u3", "Unit 3 · Toolkits, widgets and events (L07–L09)"),
    ("u4", "Unit 4 · Layout and architecture (L10–L12, L20)"),
    ("u5", "Unit 5 · Controller state machines (L13, L19)"),
    ("u6", "Unit 6 · Graphics and interaction techniques (L14–L18)"),
    ("u7", "Unit 7 · Interaction design and usability (L21–L23)"),
    ("u8", "Unit 8 · Grouping, undo, clipboards and animation (L24–L27)"),
]

TOPICS = [
    dict(id="l02", unit="u1", lec="L02", title="Design cycle, personas and tasks", pri="med",
         why="Personas and task descriptions feed walkthroughs. Cheap short-answer marks."),
    dict(id="l03", unit="u1", lec="L03", title="Ideation and prototyping", pri="rev",
         why="Mostly definitions (design diamond, properties of sketches). Usually an MCQ at most."),
    dict(id="l04", unit="u1", lec="L04", title="The ten-plus-ten method", pri="rev",
         why="A named 7-step method. Know the steps and detail vs variation."),
    dict(id="l05", unit="u1", lec="L05", title="Task walkthroughs", pri="med",
         why="The 5 questions are classic short answer, and the final may contrast walkthroughs with heuristic evaluation."),
    dict(id="l06", unit="u2", lec="L06", title="Screen design", pri="med",
         why="Gestalt, grids and navigation structures appear in apply-your-knowledge critiques."),
    dict(id="l07", unit="u3", lec="L07", title="GUI development introduction", pri="rev",
         why="Background for events: the layer model and window system vs window manager."),
    dict(id="l08", unit="u3", lec="L08", title="Widgets", pri="med",
         why="Widget taxonomy, properties and composite widgets (Assignment 2)."),
    dict(id="l09", unit="u3", lec="L09", title="Events", pri="high",
         why="Containment hierarchy, capture and bubble, and handler code sit under every controller question."),
    dict(id="l10", unit="u4", lec="L10", title="Layout", pri="med",
         why="Size aggregation and extra-width allocation are algorithms you can be asked to trace."),
    dict(id="l11", unit="u4", lec="L11", title="Model-View-Controller", pri="high",
         why="Grouping, undo and paste questions are all asked in MVC terms."),
    dict(id="l12", unit="u4", lec="L12", title="MVC with an interaction model", pri="high",
         why="The selection set lives in the iModel, and group, ungroup and paste all update it."),
    dict(id="l20", unit="u4", lec="L20", title="Declarative and reactive UIs", pri="med",
         why="Compare-and-contrast material that ties back to publish-subscribe."),
    dict(id="l13", unit="u5", lec="L13", title="Controller state machines", pri="high",
         why="Copy-drag (L26) is a state-machine question. Drawing and coding state machines is a staple."),
    dict(id="l19", unit="u5", lec="L19", title="More state machines: modifiers and time", pri="high",
         why="Ctrl/Shift states and timers come back in copy-drag and long-press questions."),
    dict(id="l14", unit="u6", lec="L14", title="2D graphics", pri="rev",
         why="Definitions (pixel, stroke, region; retained vs immediate mode). MCQ material."),
    dict(id="l15", unit="u6", lec="L15", title="Interacting with graphics", pri="med",
         why="Hit testing and transform order feed into selection, grouping and rotation questions."),
    dict(id="l16", unit="u6", lec="L16", title="Viewports", pri="high",
         why="Numeric conversions are easy marks, and viewport state is iModel state."),
    dict(id="l17", unit="u6", lec="L17", title="Selection and multiple selection", pri="high",
         why="The multiple-selection set is the input to group, cut and copy."),
    dict(id="l18", unit="u6", lec="L18", title="Z-ordering", pri="med",
         why="Short topic. Reverse-order hit testing makes a quick MCQ or code fix."),
    dict(id="l21", unit="u7", lec="L21", title="Design of interaction techniques", pri="med",
         why="The 8 assessment criteria and the paradigms frame design questions."),
    dict(id="l22", unit="u7", lec="L22", title="Design concepts (Norman)", pri="high",
         why="Heuristic-evaluation answers lean on affordance, mapping, feedback and transfer vocabulary."),
    dict(id="l23", unit="u7", lec="L23", title="Design heuristics and heuristic evaluation", pri="must",
         why="After the midterm. Naming heuristics, rating severity and classifying slips make ideal exam questions."),
    dict(id="l24", unit="u8", lec="L24", title="Grouping", pri="must",
         why="After the midterm and code-heavy: Groupable, the group/ungroup steps, transforms on groups."),
    dict(id="l25", unit="u8", lec="L25", title="Undo and redo", pri="must",
         why="After the midterm. Command classes, stack traces and the 5 issues are the likeliest code questions."),
    dict(id="l26", unit="u8", lec="L26", title="Clipboards, cut, copy and paste", pri="must",
         why="After the midterm. Deep copy, the app clipboard and the copy-drag state machine."),
    dict(id="l27", unit="u8", lec="L27", title="Animation", pri="high",
         why="After the midterm, but short: event- vs animation-driven, why animate, easing."),
]

CARDS = CARDS_A + CARDS_B + CARDS_C
