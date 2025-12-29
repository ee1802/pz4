import time
import logging

# --- Настройка логгера ---
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s'  # Упростим формат, чтобы было чище
)
logger = logging.getLogger(__name__)


# --- 1. Итеративная (быстрая) функция ---
def fib_iterative(n):
    if n <= 0: return 0
    if n == 1: return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# --- 2. Рекурсивная (медленная, классическая) функция ---
def fib_recursive(n):
    # Убрали @lru_cache - теперь это "честная" тяжелая рекурсия
    if n <= 0: return 0
    if n == 1: return 1
    return fib_recursive(n - 1) + fib_recursive(n - 2)


# --- Вспомогательная функция замера ---
def measure_time(func, arg, func_name):
    start = time.time()
    result = func(arg)
    end = time.time()
    duration = end - start
    logger.info(f"[{func_name}] для N={arg} | Время: {duration:.4f} сек | Результат: {result}")


# --- 3. Сумма вложенных списков ---
def recursive_list_sum(data):
    total = 0
    for element in data:
        if isinstance(element, list):
            total += recursive_list_sum(element)
        elif isinstance(element, (int, float)):
            total += element
    return total


if __name__ == "__main__":
    print("--- ЗАДАНИЕ 1: Сравнение скорости ---")

    # 1. Сначала просто выведем 50-е число (итеративно, так как рекурсивно это невозможно дождаться)
    val_50 = fib_iterative(50)
    print(f"50-е число Фибоначчи: {val_50} (посчитано итеративно)\n")

    print("Запускаем сравнение скорости (на N=35, чтобы увидеть разницу)...")

    # Сравниваем на числе 35.
    # Итерация будет мгновенной (0.000 сек).
    # Рекурсия займет около 2-5 секунд (в зависимости от мощности процессора).
    measure_time(fib_iterative, 35, "Итерация")
    measure_time(fib_recursive, 35, "Рекурсия")

    print("\n--- ЗАДАНИЕ 2: Сумма списка ---")
    complex_list = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]
    s = recursive_list_sum(complex_list)
    print(f"Список: {complex_list}")
    print(f"Сумма: {s}")