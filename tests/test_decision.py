import pytest
from decision.priority import calculate_pcu,calculate_priority
from decision.engine import choose_next_phase,green_seconds
from decision.safety import validate_single_green
def test_pcu_example():
    assert calculate_pcu({"cars":12,"bikes":10,"autos":4,"buses":1,"trucks":1}) == 26.0
def test_priority_example():
    assert calculate_priority(43.5,55) == 57.25
def test_fairness():
    roads={"NORTH":{"pcu":40,"avg_wait_s":40},"WEST":{"pcu":5,"avg_wait_s":121}}
    assert choose_next_phase(roads)=="WEST"
def test_green_clamped():
    assert green_seconds(0)==15 and green_seconds(100)==45
def test_single_green():
    assert validate_single_green({"NORTH":"GREEN","SOUTH":"RED","EAST":"RED","WEST":"RED"})
def test_conflicting_green_rejected():
    with pytest.raises(ValueError):
        validate_single_green({"NORTH":"GREEN","SOUTH":"GREEN","EAST":"RED","WEST":"RED"})
