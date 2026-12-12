import pytest
from robot_logic import get_robot_status, can_start_mission

def test_robot_is_ready():
    assert get_robot_status(80) == "Готов к миссии"

def test_robot_is_ready_with_21_percent():
    assert get_robot_status(21) == "Готов к миссии"

def test_robot_needs_charging_with_20_percent():
    assert get_robot_status(20) == "Нужна зарядка"

def test_robot_needs_charging_with_zero_percent():
    assert get_robot_status(0) == "Нужна зарядка"

def test_negative_battery_raises_error():
    with pytest.raises(ValueError):
        get_robot_status(-1)

def test_mission_can_start():
    assert can_start_mission(80, 50) == True
    assert can_start_mission(21, 21) == True

def test_mission_cannot_start_low_battery():
    assert can_start_mission(20, 10) == False
    assert can_start_mission(0, 0) == False

def test_mission_cannot_start_not_enough_energy():
    assert can_start_mission(50, 60) == False