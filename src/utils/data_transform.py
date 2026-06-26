"""Data transformation utilities."""


def flatten(nested_list):
    """Flatten a nested list into a single-level list."""
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst, size):
    """Split a list into chunks of a given size."""
    if not isinstance(size, int) or size <= 0:
        raise ValueError("Chunk size must be a positive integer")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique(lst):
    """Return unique elements from a list, preserving order."""
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(lst, key_func):
    """Group list elements by a key function."""
    groups = {}
    for item in lst:
        key = key_func(item)
        if key not in groups:
            groups[key] = []
        groups[key].append(item)
    return groups


def zip_dict(keys, values):
    """Create a dictionary from separate lists of keys and values."""
    if len(keys) != len(values):
        raise ValueError("Keys and values must have the same length")
    return dict(zip(keys, values))


def invert_dict(d):
    """Invert a dictionary (swap keys and values)."""
    if not isinstance(d, dict):
        raise TypeError("Input must be a dictionary")
    if len(set(d.values())) != len(d.values()):
        raise ValueError("Cannot invert: duplicate values exist")
    return {v: k for k, v in d.items()}


def deep_merge(dict1, dict2):
    """Deep merge two dictionaries. Values from dict2 take precedence."""
    if not isinstance(dict1, dict) or not isinstance(dict2, dict):
        raise TypeError("Both inputs must be dictionaries")
    result = dict1.copy()
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def pluck(lst_of_dicts, key):
    """Extract a list of values for a given key from a list of dicts."""
    return [d.get(key) for d in lst_of_dicts]


def partition(lst, predicate):
    """Split a list into two lists based on a predicate function."""
    true_list = []
    false_list = []
    for item in lst:
        if predicate(item):
            true_list.append(item)
        else:
            false_list.append(item)
    return true_list, false_list
