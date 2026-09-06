import json
def convert_to_json():
    data={"name":"mounika","course":"python"}
    return json.dumps(data)
print(convert_to_json())
