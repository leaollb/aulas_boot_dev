def area_sum(rectangles: list[dict[str, int]]) -> int:
    area_summed = 0
    area = 0
    for rec in rectangles:
        area = rec["height"] * rec["width"]
        area_summed += area
    return area_summed
