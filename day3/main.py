import re
import math

def main():
    total = 0
    with open("input.txt", "r") as input:
        str = input.read()
        muls = re.findall("mul\(\d{1,3},\d{1,3}\)", str)

        for mul in muls:
            nums = [int(n) for n in re.findall(r'\d+', mul)]
            product = math.prod(nums)
            total += product

    print(total)


if __name__ == "__main__":
    main()