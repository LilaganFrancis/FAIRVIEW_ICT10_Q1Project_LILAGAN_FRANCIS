from pyscript import document

# menu item dictionary
menu_prices = {                     # dict
    "classic": 179.00,
    "spicy": 199.00,
    "garlic": 210.00,
    "honey": 220.00,
    "bucket": 899.00
}

# calculate the total order function
def calculate_total(event):
    # collects data inputted by user
    name = document.getElementById("name").value       # str
    address = document.getElementById("address").value # str
    contact = document.getElementById("contact").value # str

    # Initialize empty list and total counter
    selected_items = []   # list
    total = 0.0           # float

    # check menu items if selected
    for item_id, price in menu_prices.items():
        checkbox = document.getElementById(item_id)
        if checkbox.checked:
            selected_items.append(item_id.replace("_", " ").title())
            total += price

    # order summary 
    items_list = "\n".join(selected_items) if selected_items else "No items selected."
    summary = (
        f"Customer Information\n"
        f"Name: {name}\n"
        f"Address: {address}\n"
        f"Contact: {contact}\n\n"
        f"Order Summary\n{items_list}\n\n"
        f"Total: ₱{total:.2f}"
    )

    # display order summary
    document.getElementById("summary").innerText = summary
