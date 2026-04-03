def array_diff(a: list, b: list) -> list:
    result = []
    for item in a:
        if item not in b:
            result.append(item)
    return result

def sum_pairs(nums: list, sum: int) -> list:
    checked = set()
    for num in nums:
        comp = sum - num
        if comp in checked:
            return [comp, num]
        checked.add(num)
    return None

def remove_duplicate_ids(obj: dict) -> dict:
    keys = list(obj.keys())
    keys.sort(key=int, reverse=True)
    used_symbols = set()
    result = {}
    for key in keys:
        unique = []
        for symbol in obj[key]:
          if symbol not in used_symbols and symbol not in unique:
            unique.append(symbol)
        used_symbols.update(unique)
        result[key] = unique
    return result

# В данной функции определите самостоятельно, что она принимает, а что возвращает
def lazy(num: int):
    def decorator(func):
        count = 0
        def wrapper(*args, **kwargs):
            nonlocal count
            count += 1
            if num > 0:
                return func(*args, **kwargs) if (count - 1) % num == 0 else None
            elif num < 0:
                m = -num
                return None if count % m == 0 else func(*args, **kwargs)
        return wrapper
    return decorator
