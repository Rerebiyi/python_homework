# Task 2: Read a CSV File
# Task 3: Find the Column Index
# Task 4: Find the Employee First Name
# Task 5: Find the Employee
# Task 6: Find the Employee with a Lambda
# Task 7: Sort the Rows by last_name Using a Lambda
# Task 8: Create a dict for an Employee
# Task 9: A dict of dicts, for All Employees
# Task 10: Use the os Module
# Task 11: Creating Your Own Module
# Task 12: Read minutes1.csv and minutes2.csv
# Task 13: Create minutes_set
# Task 14: Convert to datetime
# Task 15: Write Out Sorted List

import csv
import traceback
import os
import custom_module
from datetime import datetime


def read_employees():
    employees_dict = {}
    rows = []

    try:
        with open("../csv/employees.csv", "r") as file:
            reader = csv.reader(file)

            first_row = True

            for row in reader:
                if first_row:
                    employees_dict["fields"] = row
                    first_row = False
                else:
                    rows.append(row)

            employees_dict["rows"] = rows

            return employees_dict

    except Exception as e:
       trace_back = traceback.extract_tb(e.__traceback__)
       stack_trace = list()
       for trace in trace_back:
          stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
       print(f"Exception type: {type(e).__name__}")
       message = str(e)
       if message:
          print(f"Exception message: {message}")
       print(f"Stack trace: {stack_trace}")


def column_index(column_name):
    return employees["fields"].index(column_name)


def first_name(row_number):
    first_name_column = column_index("first_name")
    return employees["rows"][row_number][first_name_column]


def employee_find(employee_id):

    def employee_match(row):
        return int(row[employee_id_column]) == employee_id

    matches = list(filter(employee_match, employees["rows"]))

    return matches


def employee_find_2(employee_id):
   matches = list(filter(lambda row : int(row[employee_id_column]) == employee_id , employees["rows"]))
   return matches


def sort_by_last_name():
    last_name_column = column_index("last_name")

    employees["rows"].sort(
        key=lambda row: row[last_name_column]
    )

    return employees["rows"]


def employee_dict(row):
    employee = {}

    for index in range(len(employees["fields"])):
        field_name = employees["fields"][index]

        if field_name != "employee_id":
            employee[field_name] = row[index]

    return employee


def all_employees_dict():
    all_employees = {}

    for row in employees["rows"]:
        employee_id = row[employee_id_column]
        all_employees[employee_id] = employee_dict(row)

    return all_employees


def get_this_value():
    return os.getenv("THISVALUE")


def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)


def read_csv_dict(file_name):
    data_dict = {}
    rows = []

    try:
        with open(file_name, "r") as file:
            reader = csv.reader(file)

            first_row = True

            for row in reader:
                if first_row:
                    data_dict["fields"] = row
                    first_row = False
                else:
                    rows.append(tuple(row))

            data_dict["rows"] = rows

            return data_dict

    except Exception as e:
       trace_back = traceback.extract_tb(e.__traceback__)
       stack_trace = list()
       for trace in trace_back:
          stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
       print(f"Exception type: {type(e).__name__}")
       message = str(e)
       if message:
          print(f"Exception message: {message}")
       print(f"Stack trace: {stack_trace}")


def read_minutes():
    minutes1 = read_csv_dict("../csv/minutes1.csv")
    minutes2 = read_csv_dict("../csv/minutes2.csv")

    return minutes1, minutes2


def create_minutes_set():
    minutes1_set = set(minutes1["rows"])
    minutes2_set = set(minutes2["rows"])

    return minutes1_set.union(minutes2_set)


def create_minutes_list():
    minutes_list = list(minutes_set)

    minutes_list = list(
        map(
            lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")),
            minutes_list
        )
    )

    return minutes_list


def write_sorted_list():
    minutes_list.sort(key=lambda x: x[1])

    converted_list = list(
        map(
            lambda x: (x[0], datetime.strftime(x[1], "%B %d, %Y")),
            minutes_list
        )
    )

    with open("./minutes.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(minutes1["fields"])

        for row in converted_list:
            writer.writerow(row)

    return converted_list


employees = read_employees()

minutes1, minutes2 = read_minutes()

minutes_set = create_minutes_set()

minutes_list = create_minutes_list()

sorted_minutes_list = write_sorted_list()

employee_id_column = column_index("employee_id")

sort_by_last_name()

print(employee_dict(employees["rows"][0]))

print(all_employees_dict())

set_that_secret("basketball")

print(custom_module.secret)

print(minutes1)
print(minutes2)

print(minutes_set)

print(minutes_list)

print(sorted_minutes_list)

print(employees)