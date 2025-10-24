from flask import Flask, render_template, request, redirect, url_for
import csv
import os
from collections import deque

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# --------------------------------------------
# Data Structures: Queue and Stack
# --------------------------------------------

# Queue for pending uploads
upload_queue = deque()

# Stack for undo operations
undo_stack = []

PRODUCT_FILE = os.path.join(UPLOAD_FOLDER, 'products.csv')


def read_products(filepath=None):
    """Reads products from a CSV file and returns a list of dicts"""
    if filepath is None:
        filepath = os.path.join("uploads", "products.csv")

    products = []
    if os.path.exists(filepath):
        with open(filepath, newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                if len(row) == 4:
                    name, price, description, image_url = row
                    products.append({
                        "name": name,
                        "price": float(price),
                        "description": description,
                        "image_url": image_url
                    })
    return products



def binary_search(products, target):
    """Binary search for a product name in a sorted list of product names."""
    low, high = 0, len(products) - 1

    while low <= high:
        mid = (low + high) // 2
        mid_val = products[mid]

        if isinstance(mid_val, dict):
            mid_name = mid_val['name'].lower()
        else:
            mid_name = str(mid_val).lower()

        if mid_name == target.lower():
            return mid
        elif mid_name < target.lower():
            low = mid + 1
        else:
            high = mid - 1

    return -1



def greedy_budget(products, budget):
    """Select products that can be bought within a given budget (greedy approach)."""
    # Sort products by price (ascending)
    products = sorted(products, key=lambda x: x['price'])

    chosen = []
    total = 0

    for p in products:
        if total + p['price'] <= budget:
            chosen.append(p)
            total += p['price']

    return chosen




@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        description = request.form['description']
        image_url = request.form['image_url']

        # Save to CSV
        with open(os.path.join(UPLOAD_FOLDER, 'products.csv'), 'a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([name, price, description, image_url])

        # Add to undo stack
        undo_stack.append(name)

        return render_template('add_success.html', name=name)
    return render_template('add_product.html')

@app.route('/undo_last')
def undo_last():
    if undo_stack:
        last_product = undo_stack.pop()
        message = f"Undid last added product: {last_product}"
    else:
        message = "No actions to undo."
    return render_template('add_success.html', name=message)


@app.route('/upload', methods=['GET', 'POST'])
def upload_csv():
    message = None
    if request.method == 'POST':
        file = request.files['file']
        if file and file.filename.endswith('.csv'):
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)
            message = f"Uploaded {file.filename} successfully!"
        else:
            message = "Please upload a valid CSV file."
    return render_template('upload.html', message=message)

@app.route('/process_queue')
def process_queue():
    if upload_queue:
        next_file = upload_queue.popleft()
        message = f"Processed file: {next_file}"
    else:
        message = "No files in queue."
    return render_template('upload.html', message=message, queue=list(upload_queue))


@app.route('/view_products')
def view_products():
    """Display all products with sorting options"""
    sort_by = request.args.get('sort', 'name')
    products = read_products()

    if sort_by == 'price':
        products = sorted(products, key=lambda x: x['price'])
    else:
        products = sorted(products, key=lambda x: x['name'].lower())

    return render_template('view_products.html', products=products, sort_by=sort_by)


@app.route('/search', methods=['GET', 'POST'])
def search_product():
    """Search for a product by name using binary search"""
    result = None
    products = sorted(read_products(), key=lambda x: x['name'].lower())
    if request.method == 'POST':
        name = request.form['name']
        result = binary_search(products, name)
    return render_template('search.html', result=result)


@app.route('/budget', methods=['GET', 'POST'])
def budget_calculator():
    """Greedy algorithm example - count how many products fit within a budget"""
    products = read_products()
    count = None
    if request.method == 'POST':
        budget = float(request.form['budget'])
        count = greedy_budget(products, budget)
    return render_template('budget.html', count=count)


if __name__ == '__main__':
    app.run(debug=True)

