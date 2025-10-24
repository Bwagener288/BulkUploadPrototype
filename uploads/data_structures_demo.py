import heapq

class UndoStack:
    def __init__(self):
        self.stack = []

    def add_action(self, action):
        self.stack.append(action)
        print(f"Action added: {action}")

    def undo(self):
        if self.stack:
            last_action = self.stack.pop()
            print(f"Undo action: {last_action}")
        else:
            print("Nothing to undo!")


class UploadQueue:
    def __init__(self):
        self.queue = []

    def add_task(self, task):
        self.queue.append(task)
        print(f"Task added: {task}")

    def process_next(self):
        if self.queue:
            task = self.queue.pop(0)
            print(f"Processing task: {task}")
        else:
            print("No tasks in queue.")


products = {
    "apple": {"price": 10, "category": "fruit"},
    "milk": {"price": 25, "category": "dairy"},
    "bread": {"price": 15, "category": "bakery"}
}

print("\nProduct Lookup (Hash Table):")
print("Milk info:", products.get("milk"))


product_prices = [(50, "Phone"), (20, "Book"), (200, "Laptop"), (100, "Watch")]
heapq.heapify(product_prices)

print("\nTop Priority (Lowest Price First):")
while product_prices:
    price, name = heapq.heappop(product_prices)
    print(f"{name}: R{price}")


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root

def inorder(root):
    if root:
        inorder(root.left)
        print(root.key)
        inorder(root.right)

root = Node(50)
for value in [30, 20, 40, 70, 60, 80]:
    insert(root, value)

print("\nBinary Search Tree (Inorder Traversal):")
inorder(root)


graph = {
    "Laptop": ["Mouse", "Keyboard"],
    "Phone": ["Charger", "Case"],
    "Charger": [],
    "Case": []
}

print("\nProduct Relationship Graph:")
for item, related in graph.items():
    print(f"{item} → {related}")


product_name = "Wireless Mouse"
print("\nString Operations:")
print("Uppercase:", product_name.upper())
print("Reversed:", product_name[::-1])
print("Contains 'Mouse'?", "Mouse" in product_name)
