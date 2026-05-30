from datetime import datetime

def function_logger(path):
    def decorator(func):
        def wrapper(*args, **kwargs):
            start = datetime.now()
            result = None
            has_result = False
            try:
                result = func(*args, **kwargs)
                has_result = True
                return result
            finally:
                end = datetime.now()
                with open(path, "a", encoding="utf-8") as f:
                    f.write(func.__name__ + "\n")
                    f.write(str(start) + "\n")
                    f.write(str(args) + "\n")
                    if kwargs:
                        f.write(str(kwargs) + "\n")
                    f.write(str(result) + "\n" if has_result else "-\n")
                    f.write(str(end) + "\n")
                    f.write(str(end - start) + "\n")
        return wrapper
    return decorator
