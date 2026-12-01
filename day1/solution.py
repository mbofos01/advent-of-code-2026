from collections import Counter

from tools import puzzle_runner, read_digits

input_path = puzzle_runner.input_file(__file__)
numbers = read_digits(input_path)

counter = Counter(numbers)

product = 1

for item, count in counter.most_common(3):
    product *= item

puzzle_runner.check_demo_result(input_path, product, 186276)
print(f"Part 1: Product of the counts of the three most common items: {product}")

product = 1
for item, count in counter.most_common()[-3:]:
    product *= item

puzzle_runner.check_demo_result(input_path, product, 193050)
print(f"Part 2: Product of the counts of the three least common items: {product}")
