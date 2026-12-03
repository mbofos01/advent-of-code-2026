import functools
import time


def timed(func):
    """Print the wall-clock time taken by the decorated function."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"[{func.__name__}] {time.perf_counter() - start:.4f}s")

    return wrapper
