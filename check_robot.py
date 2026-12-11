from robot_logic import get_robot_status, can_start_mission

print("--- ТЕСТИРУЕМ get_robot_status ---")

def check_status(battery, expected_status):
    actual_status = get_robot_status(battery)
    assert actual_status == expected_status
    print(
        f"Проверка пройдена: заряд {battery}% - "
        f"{actual_status}"
    )

check_status(80, "Готов к миссии")
check_status(21, "Готов к миссии")
check_status(20, "Нужна зарядка")
check_status(0, "Нужна зарядка")

try:
    get_robot_status(-1)
    assert False
except ValueError:
    print(
        "Проверка пройдена: отрицательный заряд вызвал ошибку"
    )


# --- ДОПОЛНИТЕЛЬНО: Тестируем новую функцию can_start_mission ---
print("\n--- ТЕСТИРУЕМ can_start_mission ---")

def check_mission(battery, task_energy, expected_result):
    actual_result = can_start_mission(battery, task_energy)
    assert actual_result == expected_result
    print(f"Миссия: заряд {battery}%, нужно энергии {task_energy}%. Допуск: {actual_result}")

check_mission(80, 50, True)

check_mission(20, 10, False)

check_mission(21, 21, True)

check_mission(50, 60, False)

