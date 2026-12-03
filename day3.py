
def part1(input):
    result = 0
    input = [line.replace("\n", "") for line in input]
    for area in range(1, len(input[0])):
        for i, line in enumerate(input):
            for j, spot in enumerate(line):
                if spot == "#" and i + area < len(input[0]) and j + area < len(input):
                    if input[i+area][j] == "#" and input[i+area][j+area] == "#" and input[i][j+area] == "#":
                        result += 1
    return result

def check_area(input, area, i, j):
    result = 0
    for rep in range(area):
        if input[i][j+rep] == "#" and input[i+area-rep][j] == "#" and input[i+area][j+area-rep] == "#" and input[i+rep][j+area] == "#":
            result += 1
    return result

def part2(input):
    result = 0
    input = [line.replace("\n", "") for line in input]
    for area in range(1, len(input[0])):
        for i, line in enumerate(input):
            for j in range(0, len(line)):
                if i + area < len(input[0]) and j + area < len(input):
                    result += check_area(input, area, i, j)
    return result


with open("inputs/day3", "r") as file:
    input = file.readlines()
    print(part1(input))
    print(part2(input))
