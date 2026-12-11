def get_robot_status(battery):
    if battery < 0 or battery > 100:
        raise ValueError(
            "Заряд батареи должен быть от 0 до 100"
        )
    if battery <= 20:
        return "Нужна зарядка"
    return "Готов к миссии"

def can_start_mission(battery, task_energy):
    if battery > 20 and battery >= task_energy:
        return True
    else:
        return False