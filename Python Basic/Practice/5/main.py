def area_sum(rectangles: list[dict[str, int]]) -> int:
    total_area = 0
    single_area = 0
    for rectangle in rectangles:
        single_area = rectangle["height"] * rectangle["width"]
        total_area += single_area
    return total_area
