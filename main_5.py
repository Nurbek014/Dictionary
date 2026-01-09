car_count = {
    "Chevrolet": 120,
    "Toyota": 95,
    "BMW": 60,
    "Kia": 75
}

eng_kop = max(car_count, key=car_count.get)
eng_kam = min(car_count, key=car_count.get)

print(eng_kop, car_count[eng_kop])
print(eng_kam, car_count[eng_kam])
