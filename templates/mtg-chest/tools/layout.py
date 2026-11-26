"""All dimensions are millimetres. Bay keys are one-based row,column."""
import math


def positive(value, name, integer=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    if value <= 0 or (integer and not isinstance(value, int)):
        raise ValueError(f"{name} must be a positive {'integer' if integer else 'number'}")
    return value


def layout(cfg):
    rows = positive(cfg["rows"], "rows", True)
    cols = positive(cfg["columns"], "columns", True)
    default = positive(cfg["default_cards"], "default_cards", True)
    sizing = cfg["sizing"]
    if not sizing["name"].strip():
        raise ValueError("Name the stack measurement or sizing preset")
    if positive(sizing["sleeve_width_mm"], "sleeve width") > 69 or positive(sizing["sleeve_height_mm"], "sleeve height") > 94:
        raise ValueError("Sleeve exceeds the working tub cross-section; review the tub and V23 interfaces")
    step = positive(sizing["stack_mm"], "stack depth") / positive(sizing["cards"], "measured count", True)
    reserve = positive(sizing["reserve_mm"], "deck reserve")
    gap = cfg["spacing_mm"]
    gx = positive(gap["columns"], "column spacing")
    gy = positive(gap["rows"], "row spacing")
    if cols > 1 and gx < 1:
        raise ValueError("Column spacing leaves less than 1 mm assembly clearance")
    if rows > 1 and gy < 22:
        raise ValueError("Leave 22 mm between dock footprints for release access and the 8 degree tilt")
    overrides = cfg.get("overrides", {})
    keys = {f"{r+1},{c+1}" for r in range(rows) for c in range(cols)}
    if set(overrides) - keys:
        raise ValueError(f"Override outside grid: {set(overrides)-keys}")
    bays = []
    row_depth = []
    for r in range(rows):
        depth = 0
        for c in range(cols):
            key = f"{r+1},{c+1}"
            count = positive(overrides.get(key, default), key, True)
            # Holder uses the frontmost station. The unchanged rear chamber measures 74 mm.
            # Keep both detent stations and the front and rear tub features intact.
            delta = max(-32., count*step + reserve - 74.)
            depth = max(depth, 110+delta)
            bays.append(dict(key=key, cards=count, deck_mm=count*step, change_mm=delta,
                             chamber_mm=74+delta,sleeve_width_mm=sizing['sleeve_width_mm'],
                             sleeve_height_mm=sizing['sleeve_height_mm'], x=(c-(cols-1)/2)*(74+gx)))
        row_depth.append(depth)
    length = sum(row_depth) + gy*(rows-1)
    y = -length/2
    for r, depth in enumerate(row_depth):
        for bay in bays[r*cols:(r+1)*cols]:
            bay["y"] = y+depth/2
        y += depth+gy
    cx = max(77., (74*cols + (cols-1)*gx)/2+2)
    cy = max(57., length/2+2)
    limits = cfg.get("max_finished_mm")
    if limits is not None:
        if len(limits)!=3 or any(positive(n,"finished dimension limit")<=0 for n in limits):
            raise ValueError("Supply X, Y and Z maximum dimensions")
        if any(a>b for a,b in zip((2*cx+24,2*cy+24,177),limits)):
            raise ValueError("Requested grid exceeds the finished size limit before shell fitting")
    return dict(bays=bays, cx=cx, cy=cy, row_depth_mm=row_depth, parts=13+4*len(bays))

