import sys
# oh boy I had to do this
sys.setrecursionlimit(10000)

actual = ["[1->9]", "[oct]", "[*9]", "[3]", "[0->9]", "[bksp]", "[/2]", "[*8]", "[7]"]
test = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]


input = actual

def exec_button(num, button):
    # print("exec_button", num, x)
    if "*" in button:
        return multiply(num, button)
    elif "/" in button:
        return divide(num, button)
    elif "bksp" in button:
         return bksp(num, button)
    elif "oct" in button:
         return octal(num, button)
    elif "->" in button:
         return replace(num, button)
    else:
        return append(num, button)

def append(num, button):
    button_num = int(button[1])
    if (num == 0):
        return button_num
    else:
        return int(num*10) + button_num
    
def multiply(num, button):
    button_num = int(button[2])
    return int(num * button_num)
    
def divide(num, button):
    button_num = int(button[2])
    return num//button_num
    
def replace(num, button):
    instance = button[1]
    new_value = button[4]
    num_str = str(num)
    new_num_str = num_str
    
    new_num_str = num_str.replace(instance, new_value)
    
    return int(new_num_str)
    
def octal(num, button):
    return int(f"{num:o}") 
    
def bksp(num, button):
    return num // 10
    

numbers = set()

# Part 1 
def part_1():
    for x in input:
        for y in input:
            for z in input:
                # print(x, y, z)
                num = 0
                num = exec_button(num, x)
                if num != 0:
                    # print(num, ":", x)
                    numbers.add(num)
                num = exec_button(num, y)
                if num != 0:
                    # print(num, ":", x, y)
                    numbers.add(num)
                num = exec_button(num, z)
                if num != 0:
                    # print(num, ":", x, y, z)
                    numbers.add(num)

        
# Part 2
def part_2(prev_i, num, buttons, last_nums):
    for i in range(len(input)):
        resolved_i = (i + 1) % len(input)
        button = input[resolved_i]
        new_num = exec_button(num, button)
        

        if new_num > 9999:
            continue

        # new_num not in numbers should help here with the depth of the stack of calls since mathematically getting to
        # a state we've been before means that we can all all subsequent steps as well from before
        if new_num != 0 and new_num not in numbers:
            buttons.append(button)
            last_nums.append(new_num)
            numbers.add(new_num)
            
            # print(new_num, buttons, last_nums)
            part_2(resolved_i, new_num, buttons, last_nums)
            buttons.pop()
            last_nums.pop()
   
                

# part_1()
buttons = []
last_nums = []
part_2(-1, 0, buttons, last_nums)
print(numbers)
total_sum = sum(numbers)

print("Sum:", total_sum)

            
            
    