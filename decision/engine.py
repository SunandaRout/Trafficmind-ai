MAX_WAIT_SECONDS = 120
def choose_next_phase(roads: dict) -> str:
    if not roads: raise ValueError("No road metrics supplied")
    overdue = [(n,float(v.get("avg_wait_s",0))) for n,v in roads.items()
               if float(v.get("avg_wait_s",0)) > MAX_WAIT_SECONDS]
    if overdue: return max(overdue,key=lambda x:x[1])[0]
    return max(roads,key=lambda n: float(roads[n].get("pcu",0)) + 0.25*float(roads[n].get("avg_wait_s",0)))
def green_seconds(pcu: float) -> int:
    return int(max(15,min(45,5+2*float(pcu))))
