def calculate_area(radius):
    pi = 3.14
    area = pi * radius * radius
    return area
radius = float(input("enter a radius:"))
print("area = ",calculate_area(radius))