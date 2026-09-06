import re
def find_numbers():
    text = "i have 10 apples and 20 oranges."
    return re.findall(r"\d+",text)
print(find_numbers())