# Filter the students with name starting with "R"

marks = [
    ['Rupesh',80],
    ['Ravi',73],
    ['Gopi',33]
]

print(list(filter(lambda row: row[0].startswith('R'),marks)))