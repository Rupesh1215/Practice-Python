prices = ['$12.50','$35.34','$87.38']

print(list(map(lambda p: float(p.replace('$','')),prices)))