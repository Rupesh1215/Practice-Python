# Comprehension allows users to perfrom data transformation and looping at a time
# Filter is optional in some cases

domains = [
    'www.google.com',
    'openai.com',
    'localhost',
    'WWW.YOUTUBE.COM'
]

cleaned_domains = [
    d.lower().replace('www.','') # Data Transformation
    for d in domains #Loop
    if '.' in d # Filtering
]

print(cleaned_domains)