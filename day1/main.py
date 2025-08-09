path_to_file = 'input.txt'
list_1, list_2 = [], []

# Extract input into two lists
def extract_input():
    with open(path_to_file, 'r') as input_file:
        for line in input_file:
            line_items = line.split()
            list_1.append(int(line_items[0]))
            list_2.append(int(line_items[1]))
    return list_1, list_2

def main():
    extract_input()
    # Sanity check
    assert len(list_1) == len(list_2)
    list_1.sort()
    list_2.sort()
    # Go through every line and tally up
    diff = 0
    for n in range (len(list_1)):
        line_diff = abs(list_1[n] - list_2[n])
        diff += line_diff

    print(diff)

if __name__ == "__main__":
    main()