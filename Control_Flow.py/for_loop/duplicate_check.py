# Finding duplicate file names

file_list = [
    'report.csv',
    'data.xlsx',
    'summary.docx',
    'report.csv',
    'data.csv'
             ]
duplicates = []

for file in file_list:
    if file in duplicates:
        print(f"{file} match found")
        break
    else:
        duplicates.append(file)
else:
    print("No match found")