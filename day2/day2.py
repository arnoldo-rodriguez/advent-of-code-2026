from collections import defaultdict
# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)

# A robot with program roygbv would travel a total distance of 11.
# A robot with program vbgyor would travel a total distance of 30.
# A robot with program vvvvvv would travel a total distance of 35.
waypoints = "roygbv"

test_cases = [
    ["obbvb", 16],
    ["roygbv", 11],
    ["vbgyor", 30],
    ["vvvvvv", 35]      ,
]
# rogbv
# rvbgo
program = "rvbgrogovrbrgobrgbgrbvvgrovrogrggrrgbvrboborbgggbggrrgroggggobbrvorrborgrrvbgorrgbvggbbggrvvgroorgbbbvbgrrvbgvgrorgggvoggrrobgggbvggrggbvrbgorgrorgrgrrbbrborggrgbogbrgorvogrvobbgbggggbrbrrvbgggggrbovgvgobooovorvgovgrgrroovgrbgvgoovbgvgrrrorboogobgrvrvborrgrbgbvbovvbobvbggbggorbbrrbgbvbbrgooggrvgoobvgbvvgvvrvroobgbgrggvvorbrrogbrorogbgboggbgggrvgggovvbgbvoggvogrrorvbgggrrobrbvbvgrbgggvrrorrgggrrgobgrvrogvrrggrrgrgrbrbvrbbobooogbvbgggvbbggggrroovrbbvgbrgborgrggbrrvggvgbbrbgogbogvgovgrbbrvggogoggrrbgbggbgvvgoorbggbgvgogrbbrgbbbrgobvvbbbbbgrgbgoorobvogvbrrbbrbbrggbrovrvborrbrbroogrrgrgggvggvbgbvovgbbbrbgbrogggbvvrggvrvggbggvbggrbrggbroorbrbgrbrvbgvvggrobgvbrbvggrvgrbbbbgogbgrvoggobrrrgggvvrbbbrbbggrbrboobbbgogbbvrvvbbbrggvgbbbbggbggvvvgroggbvoggbgobrvbrvbgvgrrrgbgobrbgoggrrogvobggogggbrrbrogvoggbrgrvbgororgorrbbogggobggogobgbbggbvgrbgrrrgvbgborbggvrbvbrvrggbgrgobbrbborgbgggggrvbbrbrbggbbgrbobvgrrgrrbbgogvgrbbbobgbvrgvboobrorgvobgbboooggggrgrgr"

length = len(waypoints)
step = 0
position = 0
# current_program = test_cases[3][0]
# current_program = program
total_distance = 0

# def go_to(instruction, position):
#     for i in range(length):
#         p = (position + i + 1) % length
#         if waypoints[p] == instruction:
#             return i + 1


# while step < len(current_program):
#     distance = go_to(current_program[step], position)
#     total_distance += distance
#     position = (position + distance) % length
#     step += 1

# print("Part1: ", total_distance)

# Part2

test_cases2 = [
    ["rybryb", 32],
    ["vrvbvg", 33],
    ["groovyyoyo", 55],
    ["roygbvroygbvroygbv", 103]      ,
]

# rvbgo
counter = defaultdict(int)
for c in program:
    counter[c] += 1

new_program =  "r" * counter["r"] + "v" * counter["v"] + "b" * counter["b"] + "g" * counter["g"] + "o" * counter["o"]
print("New Program: ", new_program)
current_program = new_program

def go_to(instruction, position):
    for i in range(length):
        p = (position + i + 1) % length
        if waypoints[p] == instruction:
            return i + 1


while step < len(current_program):
    distance = go_to(current_program[step], position)
    total_distance += distance
    position = (position + distance) % length
    step += 1

print("Part2: ", total_distance)