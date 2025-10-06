from pyscript import display, HTML

#  Information about the restaurant
restaurant_name = "Geoffrey's Fried Chicks"   # str 
owner_name = "Geoffrey Lilagan"               # str
year_established = 2067                       # int

# popular items
popular_item_price = 179.00                   # float
has_delivery = False                          # bool

# lists of foods
product_names = ["Spicy Fried Chicken", "Garlic Butter Wings", "Honey Glazed Chicks"]   # list
business_hours = "Mon–Sun: 6:00 AM – 7:00 PM"                                           # str

# menu prices
menu_prices = {                            # dict
    "Classic Fried Chicken": 179.00,
    "Spicy Fried Chicken": 199.00,
    "Garlic Butter Wings": 210.00,
    "Honey Glazed Chicks": 220.00,
    "Family Bucket (8 pcs)": 899.00
}

# allergens
common_allergens = ["Soy", "Wheat", "Peanuts"]   # list

# tax rate
tax_rate = 0.12                                 # float 

# display restaurant info from html
display(restaurant_name, target="restaurantName")
display(owner_name, target="ownerName")
display(year_established, target="yearEstablished")

# display menu table
table_html = "<table class='table table-striped'>"
table_html += "<thead><tr><th>Product</th><th>Price</th></tr></thead><tbody>"
for item, price in menu_prices.items():
    table_html += f"<tr><td>{item}</td><td>₱{price:.2f}</td></tr>"
table_html += f"<tr class='table-warning'><td><strong>Popular Item</strong></td><td><strong>₱{popular_item_price:.2f}</strong></td></tr>"
table_html += "</tbody></table>"

display(HTML(table_html), target="menuPrices")

# allergens and product names display 
display(HTML("".join([f"<li>{p}</li>" for p in product_names])), target="productNames")
display(HTML("".join([f"<li>{a}</li>" for a in common_allergens])), target="commonAllergens")

# business tax and delivery display
display(business_hours, target="businessHours")
display(f"{tax_rate*100:.0f}%", target="taxRate")
display("Available" if has_delivery else "Not Available", target="delivery")
