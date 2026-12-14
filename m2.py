import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

input_path = HERE / "Milestone2_input.json"

with open(input_path, "r", encoding="utf-8") as file:
    data = json.load(file)


def loadData(data):
    sides = []
    errors = []
    cares = []
    items = data if isinstance(data, list) else [data]

    for i in items:
        sides.append(i["side"])
        errors.append(i.get("stage_error", 0))
        cares.append(i["care_areas"])

    return sides, errors, cares


def optimal_calculator(sides, errors, cares):
    optimal_areas = []

    for side, error, care_group in zip(sides, errors, cares):
        effective_side = side - (2 * error / math.sqrt(3))

        if effective_side <= 0:
            optimal_areas.append(float("inf"))
            continue

        total_area = 0

        for A in care_group:
            total_area += A[2] * A[3]

        areaOfhex = (3 * math.sqrt(3) / 2) * effective_side * effective_side
        optimal_areas.append(total_area / areaOfhex)

    return optimal_areas


def intersects_box(cx, cy, a, min_x, min_y, max_x, max_y):
    root3 = math.sqrt(3)
    half_h = root3 * a / 2

    if (
        cx + a < min_x or cx - a > max_x or
        cy + half_h < min_y or cy - half_h > max_y
    ):
        return False

    vertices = [
        (cx + a, cy),
        (cx + a / 2, cy + half_h),
        (cx - a / 2, cy + half_h),
        (cx - a, cy),
        (cx - a / 2, cy - half_h),
        (cx + a / 2, cy - half_h)
    ]

    corners = [
        (min_x, min_y),
        (min_x, max_y),
        (max_x, min_y),
        (max_x, max_y)
    ]

    axes = [
        (1, 0),
        (0, 1),
        (root3 / 2, 0.5),
        (0, 1),
        (root3 / 2, -0.5),
        (root3 / 2, 0.5),
        (0, 1),
        (root3 / 2, -0.5)
    ]

    for ax, ay in axes:
        hex_min = min(x * ax + y * ay for x, y in vertices)
        hex_max = max(x * ax + y * ay for x, y in vertices)

        box_values = [
            min_x * ax + min_y * ay,
            min_x * ax + max_y * ay,
            max_x * ax + min_y * ay,
            max_x * ax + max_y * ay
        ]

        box_min = min(box_values)
        box_max = max(box_values)

        if hex_max < box_min - 1e-9 or box_max < hex_min - 1e-9:
            return False

    return True


def placeHex(cares, sides, errors):
    globalCentres = []

    for a, error, care_group in zip(sides, errors, cares):
        effective_side = a - (2 * error / math.sqrt(3))

        if effective_side <= 0:
            raise ValueError(
                f"stage_error={error} is too large for side={a}"
            )

        centres = set()

        dx = 1.5 * effective_side
        dy = math.sqrt(3) * effective_side
        half_h = dy / 2

        for A in care_group:
            min_x = A[0]
            min_y = A[1]
            max_x = A[0] + A[2]
            max_y = A[1] + A[3]

            start_row = math.ceil((min_y - half_h) / dy)
            end_row = math.floor((max_y + half_h) / dy)

            for row in range(start_row, end_row + 1):
                cy = row * dy
                offset = dx / 2 if row % 2 else 0

                start_col = math.ceil(
                    (min_x - effective_side - offset) / dx
                )
                end_col = math.floor(
                    (max_x + effective_side - offset) / dx
                )

                for col in range(start_col, end_col + 1):
                    cx = col * dx + offset

                    if intersects_box(
                        cx, cy, effective_side,
                        min_x, min_y, max_x, max_y
                    ):
                        centres.add((round(cx, 6), round(cy, 6)))

        globalCentres.append(sorted(centres))

    return globalCentres


if __name__ == "__main__":
    sides, errors, cares = loadData(data)

    optimal_counts = optimal_calculator(sides, errors, cares)

    placed_centres = placeHex(cares, sides, errors)

    print(placed_centres)

    with open(HERE / "output2.json", "w", encoding="utf-8") as f:
        json.dump(placed_centres, f, indent=4)
