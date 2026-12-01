def most_frequent(List):
    return max(set(List), key=List.count)

def less_frequent(List):
    return min(set(List), key=List.count)

def remove_items(list, item):
    res = [i for i in list if i != item]
    return res


def part1(input):
    result = 1
    numeric_input = [int(x) for x in input]
    for _ in range(3):
        number = most_frequent(numeric_input)
        result *= number
        numeric_input = remove_items(numeric_input, number)

    return result

def part2(input):
    result = 1
    numeric_input = [int(x) for x in input]
    for _ in range(3):
        number = less_frequent(numeric_input)
        result *= number
        numeric_input = remove_items(numeric_input, number)

    return result


with open("inputs/day1", "r") as file:
    input = file.readlines()
    print(part1(input))
    print(part2(input))
