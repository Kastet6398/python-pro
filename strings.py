def get_string_length(string: str) -> int:
    if not isinstance(string, str):
        raise TypeError("Argument must be a string")

    return len(string)


def combine_strings(string1: str, string2: str) -> str:
    if not isinstance(string1, str) or not isinstance(string2, str):
        raise TypeError("Both arguments must be strings")

    return string1 + string2
