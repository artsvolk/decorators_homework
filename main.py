import os
from datetime import datetime
from functools import wraps


def logger(old_function):
    """Декоратор, записывающий информацию о вызове функции в файл main.log."""
    @wraps(old_function)
    def new_function(*args, **kwargs):
        # запись текущего времени в читаемом формате
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        func_name = old_function.__name__

        # формирование строки с аргументами для лога
        args_str = ', '.join(repr(arg) for arg in args)
        kwargs_str = ', '.join(f"{k}={repr(v)}" for k, v in kwargs.items())
        all_args = ', '.join(filter(None, [args_str, kwargs_str]))

        # вызов оригинальной функции
        result = old_function(*args, **kwargs)

        # запись в лог-файл
        log_entry = (
            f"[{current_time}] Вызов функции '{func_name}' "
            f"с аргументами: ({all_args}) → возвращает: {repr(result)}"
        )

        with open('main.log', 'a', encoding='utf-8') as log_file:
            log_file.write(log_entry + '\n')

        return result

    return new_function


def test_1():
    path = 'main.log'
    if os.path.exists(path):
        os.remove(path)

    @logger
    def hello_world():
        return 'Hello World'

    @logger
    def summator(a, b=0):
        return a + b

    @logger
    def div(a, b):
        return a / b

    assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
    result = summator(2, 2)
    assert isinstance(result, int), 'Должно вернуться целое число'
    assert result == 4, '2 + 2 = 4'
    result = div(6, 2)
    assert result == 3, '6 / 2 = 3'

    assert os.path.exists(path), 'файл main.log должен существовать'

    summator(4.3, b=2.2)
    summator(a=0, b=0)

    with open(path, encoding='utf-8') as log_file:
        log_file_content = log_file.read()

    assert 'summator' in log_file_content, 'должно записаться имя функции'
    for item in (4.3, 2.2, 6.5):
        assert str(item) in log_file_content, f'{item} должен быть записан в файл'


if __name__ == '__main__':
    test_1()
    print("✅ test_1 пройден успешно. Лог записан в main.log")