import time
from uploads.app import binary_search, greedy_budget

products = [{'name': f'Product{i}', 'price': i} for i in range(1, 10001)]
products = sorted(products, key=lambda x: x['name'].lower())

start = time.time()
result = binary_search(products, 'Product7500')
end = time.time()
print(f"Binary Search Runtime: {end - start:.6f} seconds")

start = time.time()
count = greedy_budget(products, 50000)
end = time.time()
print(f"Greedy Algorithm Runtime: {end - start:.6f} seconds")
print(f"Items bought under budget: {count}")
