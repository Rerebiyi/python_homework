# Task 3: List Comprehensions Practice

import csv

employee_list = []

with open("../csv/employees.csv", "r") as file:
    csv_reader = csv.reader(file)

    for row in csv_reader:
        employee_list.append(row)

employee_names = [
    row[1] + " " + row[2]
    for row in employee_list[1:]
]

print(employee_names)

names_with_e = [
    name
    for name in employee_names
    if "e" in name
]

print(names_with_e)