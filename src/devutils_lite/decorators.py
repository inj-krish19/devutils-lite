import time
import functools
from typing import Callable, Any


def timer(func: Callable) -> Callable:
    """
    Decorator to measure execution time of a function.
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"[TIMER] {func.__name__} executed in {end - start:.4f} seconds")
        return result

    return wrapper


def retry(attempts: int = 3):
    """
    Decorator to retry a function if it raises an exception.
    """

    def decorator(func: Callable) -> Callable:

        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"[RETRY] Attempt {attempt} failed: {e}")
                    last_exception = e
            raise last_exception

        return wrapper

    return decorator