from itertools import combinations

def main():
    safe_count = 0
    with open('input.txt', 'r') as input:
        for line in input:
            delta = 0

            levels = [int(level) for level in line.split()]
            # We can discard all unsafe scenarios and advance safe count at the end
            pairs = zip(levels, levels[1:])
            if all(x < y for x, y in pairs) or all(x > y for x, y in pairs):
                print (levels)
                if all(abs(x - y) >= 1 and abs(x - y) <= 3 for x, y in pairs):
                    safe_count += 1
        
    print(safe_count)


if __name__ == "__main__":
    main()