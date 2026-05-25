# Task 1: Writing and Testing a Decorator

import logging

logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log", "a"))


def logger_decorator(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)

        positional_params = args if args else "none"
        keyword_params = kwargs if kwargs else "none"

        logger.log(logging.INFO, f"function: {func.__name__}")
        logger.log(logging.INFO, f"positional parameters: {positional_params}")
        logger.log(logging.INFO, f"keyword parameters: {keyword_params}")
        logger.log(logging.INFO, f"return: {result}")

        return result

    return wrapper

@logger_decorator
def say_hello():
    print("Hello, World!")

@logger_decorator
def return_true(*args):
    return True

@logger_decorator
def keyword_function(**kwargs):
    return logger_decorator

say_hello()

return_true(1, 2, 3, "python")

keyword_function(name="John", age=25)
