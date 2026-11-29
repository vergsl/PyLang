# with open("src/program.py1", "r", encoding="utf-8") as file:
#     content = file.read()
    
# print(content)

# x = 1

# with open("src/program.py1","r", encoding ="utf-8") as f:
#     for line in f:
        
#         print(x, line.rstrip())
#         x += 1


# with open("src/program.py1","r", encoding ="utf-8") as f:
#     for line in f:
#         print(line.rstrip("\n"))
    

keywords = ["print", "input"]


variables = {}

with open("src/program.py1","r", encoding ="utf-8") as f:
    for line in f:

        if line.startswith("print"):
            line = line.replace("print", "").strip()

            if line in variables:
                print(variables[line])
                
            else:
                print(line.strip('"'))
                
                
        
        
        elif line.startswith("input"):
            line = line.rstrip().split()

            if len(line) <= 1:
                print("Ошибка: не указано имя переменной")
                
            else:
                variable = line[1]
                
                if not variable.isidentifier() or variable in keywords:
                    print("Ошибка: неправильное имя переменной")
                    
                else:
            
                    result =" ".join(line[2:]).strip('"')
            
                    if result:
                        value = input(result)
                 
                        variables[variable] = value 
                 
                    else:
                        value = input()
            
                        variables[variable] = value 
            

                
            