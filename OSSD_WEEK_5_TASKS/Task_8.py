odometer = (1050, 1085, 1120, 1200, 1215)

trips = [(start, end, end - start) for start, end in zip(odometer[:-1], odometer[1:])]

print(trips)
