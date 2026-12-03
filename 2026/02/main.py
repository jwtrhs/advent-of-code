import itertools

COLOR_SEQUENCE = "roygbv"

COLOR_TO_INDEX: dict[str, int] = dict([
    [color, index]
    for index, color
    in enumerate(COLOR_SEQUENCE)
])

OPTIMAL_PROGRAM_SEQUENCE = COLOR_SEQUENCE[0] + COLOR_SEQUENCE[1::][::-1]

OPTIMAL_COLOR_TO_INDEX: dict[str, int] = dict([
    [color, index]
    for index, color
    in enumerate(OPTIMAL_PROGRAM_SEQUENCE)
])


def distance(from_: str, to: str) -> int:
    """
    >>> distance("r", "r")
    6

    >>> distance("r", "v")
    5

    >>> distance("v", "r")
    1
    """
    from_index = COLOR_TO_INDEX[from_]
    to_index = COLOR_TO_INDEX[to]
    seq_len = len(COLOR_TO_INDEX)
    if from_index == to_index:
        return seq_len
    return (((to_index - from_index) + seq_len) % seq_len)


def total_distance(program: str) -> int:
    """
    >>> total_distance("roygbv")
    11

    >>> total_distance("vbgyor")
    30

    >>> total_distance("vvvvvv")
    35
    """
    return sum([
        distance(a, b)
        for a, b
        in itertools.pairwise('r' + program)  # add 'r' to the program as the starting position
    ])


def rearrange_program(program: str) -> str:
    """
    >>> rearrange_program("vrvbvg")
    'rvvvbg'
    """
    optimal_color_order = COLOR_SEQUENCE[0] + COLOR_SEQUENCE[1::][::-1]
    optimal_color_order_to_index: dict[str, int] = dict([
        [color, index]
        for index, color
        in enumerate(optimal_color_order)
    ])
    return "".join(sorted(program, key=lambda x: optimal_color_order_to_index[x]))


def max_distance(program: str) -> int:
    """
    >>> max_distance("vrvbvg")
    33

    >>> max_distance("groovyyoyo")
    55

    >>> max_distance("roygbvroygbvroygbv")
    103
    """
    rearranged_program = rearrange_program(program)
    return total_distance(rearranged_program)


input_program = open("input.txt", "r").readline().strip()
print(f"part 1: {total_distance(input_program)}")


rearranged_input_program = rearrange_program(input_program)
print(f"part 2: {total_distance(rearranged_input_program)}")
