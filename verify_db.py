from db import engine
from sqlalchemy import inspect

inspector=inspect(engine)

# print(inspector.get_table_names())

# columns = inspector.get_columns("students")

# for column in columns:
#     print(column["name"], column["type"])

# primary_key = inspector.get_pk_constraint("students")

# print(primary_key)
# constraints = inspector.get_check_constraints("students")

# for constraint in constraints:
#     print(constraint["name"])
#     print(constraint["sqltext"])

print("Students:", inspector.has_table("students"))
print("Employees:", inspector.has_table("employees"))