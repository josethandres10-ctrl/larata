import csv
import os

file = "students.csv"

def create_file():
    if not os.path.exists(file):
        f = open(file, "w", newline="")
        writer = csv.writer(f)
        writer.writerow(["id", "name", "age"])
        f.close()

def read_data():
    create_file()
    f = open(file, "r")
    data = list(csv.reader(f))
    f.close()
    return data

def save_data(data):
    f = open(file, "w", newline="")
    writer = csv.writer(f)
    writer.writerows(data)
    f.close()

def add_row(row):
    f = open(file, "a", newline="")
    writer = csv.writer(f)
    writer.writerow(row)
    f.close()