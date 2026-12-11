PCU_WEIGHTS = {"cars":1.0,"bikes":0.5,"autos":0.75,"buses":3.0,"trucks":3.0}
def calculate_pcu(counts: dict) -> float:
    return round(sum(max(0.0,float(counts.get(k,0))) * w for k,w in PCU_WEIGHTS.items()),2)
def calculate_priority(pcu: float, avg_wait_s: float) -> float:
    return round(float(pcu) + 0.25 * max(0.0,float(avg_wait_s)),2)
