colors = "roygbv"

def part1(input):
    marker = 0
    result = 0
    for color in input:
        if colors.index(color) > marker:
            result += colors.index(color) - marker
        elif colors.index(color) < marker:
            result += (6 - marker) + colors.index(color)
        else:
            result += 6
        marker = colors.index(color)
    return result
    

def part2(input):
    longest_way = "rvbgyo"
    rearanged_input = ""
    for letter in longest_way:
        rearanged_input += letter * input.count(letter)

    return part1(rearanged_input)


with open("inputs/day2", "r") as file:
    input = file.read()
    print(part1(input))
    print(part2(input))
