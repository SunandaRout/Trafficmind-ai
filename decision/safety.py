ROADS = ("NORTH","SOUTH","EAST","WEST")
def validate_single_green(states: dict[str,str]) -> bool:
    greens = [r for r in ROADS if states.get(r) == "GREEN"]
    if len(greens) > 1: raise ValueError(f"Safety interlock: conflicting greens: {greens}")
    return True
def transition_sequence(next_road: str) -> list:
    if next_road not in ROADS: raise ValueError("Unknown road")
    return [{"state":"YELLOW","road":"CURRENT","duration_s":3},
            {"state":"ALL_RED","road":"ALL","duration_s":2},
            {"state":"GREEN","road":next_road,"duration_s":15}]
