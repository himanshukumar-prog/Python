import pandas as pd

students = {
    "Name": ["Himanshu", "Rahul", "Aman"],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(students)

print(df)
