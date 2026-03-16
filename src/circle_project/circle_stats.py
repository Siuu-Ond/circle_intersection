from math import sqrt


def radius_sum(r1, r2):
   sum = r1 + r2
   return(sum)

def euclid_distance(x1, y1, x2, y2):
    distance = sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return(distance)

def has_intersection(circle_1, circle_2):
    intersection = radius_sum(circle_1["r"], circle_2["r"]) - euclid_distance(circle_1["x"], circle_1["y"], circle_2["x"], circle_2["y"])
    count = 0
    if intersection == 0:
        count = 1
    elif intersection > 0:
        count = 2


    d = {"is_intersection": intersection>0, "intersections_count": count }
    return(d)