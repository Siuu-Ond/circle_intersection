from circle_stats import has_intersection
from circles_intersection_draw import draw_data


circle_1 = {"x": 10, "y":10, "r": 6}
circle_2 = {"x": 3, "y": 0, "r": 2}


result = has_intersection(circle_1, circle_2)


if result["is_intersection"]:
    print(f"Kružnice se protínají a mají {result['intersections_count']} průniky.")
else:
    print("Kružnice se neprotínají.")


draw_data(circle_1, circle_2)

