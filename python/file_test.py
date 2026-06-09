import json
with open("text_file.txt", "w") as f:
    data = "Hello, World!"
    json.dump(data, f)
with open("text_file.txt", "r") as f:
    data = json.load(f)
    print(data)