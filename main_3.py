speed = {
    "Tesla": 250,
    "BMW": 240,
    "Mercedes": 260,
    "Audi": 230
}

values = sorted(speed.values(), reverse=True)

for v in values:
    for car in speed:
        if speed[car] == v:
            print(car, v)
