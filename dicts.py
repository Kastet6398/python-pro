def get_dict_keys(a: dict) -> list:
    if not isinstance(a, dict):
        raise TypeError("Argument must be a dict")

    return list(a.keys())


def add_dicts(dict1: dict, dict2: dict) -> dict:
    if not isinstance(dict1, dict) or not isinstance(dict2, dict):
        raise TypeError("Both arguments must be dicts")

    dict1 = dict1.copy()
    dict1.update(dict2)

    return dict1
