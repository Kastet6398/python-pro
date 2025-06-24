def add_sets(set1: set, set2: set) -> set:
    if not isinstance(set1, set) or not isinstance(set2, set):
        raise TypeError("Both arguments must be sets")

    return set(list(set1) + list(set2))


def is_subset(child: set, parent: set) -> bool:
    if not isinstance(child, set) or not isinstance(parent, set):
        raise TypeError("Both arguments must be sets")

    return child.issubset(parent)
