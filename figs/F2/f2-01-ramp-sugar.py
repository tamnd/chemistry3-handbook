"""F2, Chapter 1, fig:rsk-ramp-lab. The sheet for the separation of sand, salt and paper clips, which is a lab of Chapter 7."""

from _f2_01 import sheet, sheet_high

from chb.figlib import FULL, figure

HEAD = [(0.15, "task", "part sand, salt and clips"), (5.4, "date", "Saturday"), (8.3, "who", "me"), (10.1, "near", "my sister, 2")]
ROWS = [("R", ["paper clips, a magnet, the flat cell in the scale", "fine sand that makes dust, water on the floor"]),
        ("A", ["My sister swallows clip and magnet, or the cell: rare, very bad.", "I breathe dust, or I slip: now and then, small."]),
        ("M", ["Everybody at the table wears safety glasses.", "One large weak magnet. I count the clips: 5 before, 5 after.", "My sister is not in the room.", "The lid of the scale is screwed on.",
        "I pour the sand slowly, close to the bowl."]),
        ("P", ["Swallowed: we call at once and go to a hospital.", "The numbers to call hang on the door."]), ("W", ["sand: bin, never the sink; salt water: sink", "clips: back into their box"]),
        ("S", ["I count only four clips. I look until I have the fifth."])]
HIGH = sheet_high(HEAD, ROWS, short=True)


@figure("f2-01-ramp-sugar", size=(FULL, (HIGH + 0.1) * FULL / 13.4), kind="drawing",
        alt="The sheet for a separation. Task: part sand, salt and clips. Date: Saturday. Who: me. Near: my sister, 2. Hazards: paper clips, a magnet, the flat cell in the scale; fine "
            "sand that makes dust, wet floor. Risk: my sister swallows a clip and the magnet, or the cell: rare, very bad; I breathe dust or slip: now and then, small. "
            "Minimize: everybody at the table wears safety glasses; one large weak magnet; I count the clips, 5 before and 5 after; my sister is not in the room; the lid of the scale is "
            "screwed on; I pour the sand slowly, close to the bowl. Prepare: swallowed, we call at once and go to a hospital; the numbers to call hang on the door. Where: sand to the bin, never the sink; salt "
            "water to the sink. Stop: I count only four clips; nobody goes on until the fifth is found.")
def ramp_lab(c):
    c.view(0, 13.4, 0, HIGH + 0.1)
    sheet(c, 0.1, 13.3, HIGH + 0.05, HEAD, ROWS, label=2.62, short=True)
