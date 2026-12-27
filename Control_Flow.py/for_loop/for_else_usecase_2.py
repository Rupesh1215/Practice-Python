# Checking whether all files are .csv files

files = ["results.csv","final.csv","data.csv","required.txt"]
# files = ["results.csv","final.csv","data.csv","required.csv"]

for file in files:
    if not file.endswith(".csv"):
        print(f"{file} is not a CSV")
        break
else:
    print("All files are .csv files")