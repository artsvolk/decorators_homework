import os
from datetime import datetime
from functools import wraps


def logger(path):
    """Параметризованный декоратор, записывающий лог вызова функции в указанный файл."""
    def __logger(old_function):
        @wraps(old_function)
        def new_function(*args, **kwargs):
            # запись времени вызова
            current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            func_name = old_function.__name__

            # форматирование аргументов
            args_str = ', '.join(repr(arg) for arg in args)
            kwargs_str = ', '.join(f"{k}={repr(v)}" for k, v in kwargs.items())
            all_args = ', '.join(filter(None, [args_str, kwargs_str]))

            # вызов функции
            result = old_function(*args, **kwargs)

            # формирование лог-записи
            log_entry = (
                f"[{current_time}] Вызов функции '{func_name}' "
                f"с аргументами: ({all_args}) → возвращает: {repr(result)}"
            )

            # запись в указанный файл
            with open(path, 'a', encoding='utf-8') as log_file:
                log_file.write(log_entry + '\n')

            return result

        return new_function

    return __logger


def test_2():
    paths = ('log_1.log', 'log_2.log', 'log_3.log')

    for path in paths:
        if os.path.exists(path):
            os.remove(path)

        @logger(path)
        def hello_world():
            return 'Hello World'

        @logger(path)
        def summator(a, b=0):
            return a + b

        @logger(path)
        def div(a, b):
            return a / b

        assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
        result = summator(2, 2)
        assert isinstance(result, int), 'Должно вернуться целое число'
        assert result == 4, '2 + 2 = 4'
        result = div(6, 2)
        assert result == 3, '6 / 2 = 3'
        summator(4.3, b=2.2)

    for path in paths:
        assert os.path.exists(path), f'файл {path} должен существовать'

        with open(path, encoding='utf-8') as log_file:
            log_file_content = log_file.read()

        assert 'summator' in log_file_content, 'должно записаться имя функции'

        for item in (4.3, 2.2, 6.5):
            assert str(item) in log_file_content, f'{item} должен быть записан в файл'


if __name__ == '__main__':
    test_2()
    print("✅ test_2 пройден успешно. Логи записаны в log_1.log, log_2.log, log_3.log")