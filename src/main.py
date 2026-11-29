# with open("src/program.py1", "r", encoding="utf-8") as file:
#     content = file.read()
    
# print(content)

x = 1

with open("src/program.py1","r", encoding ="utf-8") as f:
    for line in f:
        
        print(x, line.rstrip())
        x += 1
