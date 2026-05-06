"""
Live Coding Practice for ECV Cargo Logistics
Junior Software Developer (AI-Augmented) Interview
Date: May 6, 2026
Author: Mark Jayson H. Cortez
"""

# ============ INVENTORY MANAGEMENT FUNCTIONS ============

def check_low_stock(items, threshold=20):
    """
    Find items with quantity below threshold.
    
    Args:
        items: List of dictionaries with 'name', 'qty', 'price' keys
        threshold: Minimum quantity before alert (default 20)
    
    Returns:
        List of product names that need reordering
    """
    low = []
    for item in items:
        if item['qty'] < threshold:
            low.append(item['name'])
    return low


def calculate_total_value(items):
    """
    Calculate total inventory value (quantity * price).
    
    Args:
        items: List of dictionaries with 'qty' and 'price' keys
    
    Returns:
        Float representing total value of all inventory
    """
    total = 0
    for item in items:
        total += item['qty'] * item['price']
    return total


def find_most_expensive_product(items):
    """
    Find the product with highest price.
    
    Args:
        items: List of dictionaries with 'name' and 'price' keys
    
    Returns:
        Dictionary of the most expensive product
    """
    if not items:
        return None
    
    most_expensive = items[0]
    for item in items:
        if item['price'] > most_expensive['price']:
            most_expensive = item
    return most_expensive


def calculate_reorder_quantity(items, min_stock=20, max_stock=100):
    """
    Calculate how many units to reorder for each product.
    
    Args:
        items: List of dictionaries with 'name' and 'qty' keys
        min_stock: Minimum desired stock level
        max_stock: Maximum stock capacity
    
    Returns:
        List of dictionaries with product name and reorder quantity
    """
    reorder_list = []
    for item in items:
        if item['qty'] < min_stock:
            needed = max_stock - item['qty']
            reorder_list.append({
                'name': item['name'],
                'current_qty': item['qty'],
                'reorder_qty': needed
            })
    return reorder_list


def generate_inventory_report(items):
    """
    Generate a complete inventory report.
    
    Args:
        items: List of inventory items
    
    Returns:
        Dictionary with summary statistics
    """
    total_products = len(items)
    total_value = calculate_total_value(items)
    low_stock_items = check_low_stock(items)
    most_expensive = find_most_expensive_product(items)
    
    # Calculate average price
    total_price = sum(item['price'] for item in items)
    avg_price = total_price / total_products if total_products > 0 else 0
    
    # Calculate total quantity
    total_qty = sum(item['qty'] for item in items)
    
    return {
        'total_products': total_products,
        'total_quantity': total_qty,
        'total_value': total_value,
        'average_price': avg_price,
        'low_stock_count': len(low_stock_items),
        'low_stock_products': low_stock_items,
        'most_expensive_product': most_expensive['name'] if most_expensive else None,
        'most_expensive_price': most_expensive['price'] if most_expensive else None
    }


def format_currency(amount):
    """Helper function to format Philippine Peso"""
    return f"₱{amount:,.2f}"


# ============ MAIN EXECUTION ============

def main():
    """Main function to run all inventory analysis"""
    
    print("=" * 60)
    print("ECV CARGO LOGISTICS - INVENTORY MANAGEMENT SYSTEM")
    print("=" * 60)
    
    # Test data
    inventory = [
        {"name": "Paracetamol", "qty": 15, "price": 5.99},
        {"name": "Amoxicillin", "qty": 45, "price": 8.50},
        {"name": "Vitamin C", "qty": 8, "price": 12.99},
        {"name": "Ibuprofen", "qty": 30, "price": 7.49},
        {"name": "Aspirin", "qty": 3, "price": 4.99}
    ]
    
    print("\n📦 CURRENT INVENTORY:")
    print("-" * 60)
    for item in inventory:
        print(f"  • {item['name']:15} | Qty: {item['qty']:3} | Price: {format_currency(item['price'])} | Value: {format_currency(item['qty'] * item['price'])}")
    
    # 1. Low Stock Check
    print("\n⚠️  LOW STOCK ALERT:")
    print("-" * 60)
    low_stock = check_low_stock(inventory)
    if low_stock:
        for product in low_stock:
            print(f"  • ORDER: {product}")
    else:
        print("  ✓ All stocks are above threshold")
    
    # 2. Total Value Calculation
    print("\n💰 FINANCIAL SUMMARY:")
    print("-" * 60)
    total_val = calculate_total_value(inventory)
    print(f"  Total Inventory Value: {format_currency(total_val)}")
    
    # 3. Most Expensive Product
    print("\n💎 PREMIUM PRODUCTS:")
    print("-" * 60)
    expensive = find_most_expensive_product(inventory)
    if expensive:
        print(f"  Most Expensive: {expensive['name']} at {format_currency(expensive['price'])}")
    
    # 4. Reorder Recommendations
    print("\n📋 REORDER RECOMMENDATIONS:")
    print("-" * 60)
    reorder_list = calculate_reorder_quantity(inventory, min_stock=20, max_stock=100)
    if reorder_list:
        for item in reorder_list:
            print(f"  • {item['name']}: Current={item['current_qty']}, Order {item['reorder_qty']} units")
    else:
        print("  ✓ No reordering needed")
    
    # 5. Complete Report
    print("\n📊 COMPREHENSIVE REPORT:")
    print("-" * 60)
    report = generate_inventory_report(inventory)
    print(f"  Total Products: {report['total_products']}")
    print(f"  Total Quantity: {report['total_quantity']} units")
    print(f"  Total Value: {format_currency(report['total_value'])}")
    print(f"  Average Price: {format_currency(report['average_price'])}")
    print(f"  Low Stock Products: {report['low_stock_count']}")
    if report['low_stock_count'] > 0:
        print(f"  Items to Reorder: {', '.join(report['low_stock_products'])}")
    
    print("\n" + "=" * 60)
    print("✅ INVENTORY ANALYSIS COMPLETE")
    print("=" * 60)


# ============ EXTRA CREDIT: ODOO-STYLE CLASS ============

class InventoryModel:
    """
    Odoo-style model for inventory management.
    Demonstrates understanding of Odoo patterns.
    """
    
    def __init__(self, name):
        self._name = name
        self.items = []
    
    def create(self, values):
        """Create a new inventory record (Odoo create method style)"""
        record = {
            'id': len(self.items) + 1,
            **values
        }
        self.items.append(record)
        return record
    
    def search(self, **filters):
        """Search records (Odoo search method style)"""
        results = self.items
        for key, value in filters.items():
            results = [item for item in results if item.get(key) == value]
        return results
    
    def get_low_stock(self, threshold=20):
        """Get all items below threshold"""
        return [item for item in self.items if item.get('qty', 0) < threshold]
    
    def get_total_value(self):
        """Calculate total value of all items"""
        return sum(item.get('qty', 0) * item.get('price', 0) for item in self.items)


def demonstrate_odoo_style():
    """Show understanding of Odoo framework patterns"""
    print("\n🏗️  ODOO-STYLE DEMONSTRATION:")
    print("-" * 60)
    
    # Create Odoo-style model
    inventory_model = InventoryModel('pharmacy.inventory')
    
    # Create records (like Odoo's create method)
    inventory_model.create({'name': 'Paracetamol', 'qty': 15, 'price': 5.99})
    inventory_model.create({'name': 'Amoxicillin', 'qty': 45, 'price': 8.50})
    inventory_model.create({'name': 'Vitamin C', 'qty': 8, 'price': 12.99})
    
    # Search records (like Odoo's search method)
    results = inventory_model.search(price=8.50)
    print(f"  Search for price=8.50: Found {len(results)} item(s)")
    
    # Get low stock
    low = inventory_model.get_low_stock(threshold=20)
    print(f"  Low stock items: {[item['name'] for item in low]}")
    
    # Calculate total value
    total = inventory_model.get_total_value()
    print(f"  Total inventory value: {format_currency(total)}")


# ============ RUN THE PROGRAM ============

if __name__ == "__main__":
    main()
    demonstrate_odoo_style()