from decision.priority import calculate_pcu, calculate_priority

RAW = {
 "NORTH":{"cars":12,"bikes":10,"autos":4,"buses":1,"trucks":1,"avg_wait_s":40,"queue_m":28},
 "SOUTH":{"cars":8,"bikes":6,"autos":2,"buses":0,"trucks":0,"avg_wait_s":70,"queue_m":15},
 "EAST":{"cars":20,"bikes":14,"autos":6,"buses":2,"trucks":2,"avg_wait_s":55,"queue_m":52},
 "WEST":{"cars":5,"bikes":4,"autos":1,"buses":0,"trucks":0,"avg_wait_s":110,"queue_m":9}
}
def build_demo_state():
    roads = {}
    for name, v in RAW.items():
        x = dict(v)
        x["count"] = sum(v[k] for k in ("cars","bikes","autos","buses","trucks"))
        x["pcu"] = calculate_pcu(v)
        x["priority"] = calculate_priority(x["pcu"], x["avg_wait_s"])
        x["density_pct"] = min(100, round(x["pcu"] / 60 * 100))
        x["density_label"] = ("LOW" if x["density_pct"] < 40 else "MEDIUM" if x["density_pct"] < 70
                              else "HIGH" if x["density_pct"] <= 85 else "CONGESTED")
        roads[name] = x
    alerts = [{"id":1,"severity":"warning","message":"Congestion: EAST approach (illustrative)"},
              {"id":2,"severity":"info","message":"Pedestrian activity: NORTH (demo)"}]
    return {"roads":roads,"alerts":alerts}
