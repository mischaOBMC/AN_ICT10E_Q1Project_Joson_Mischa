from pyscript import display

# String
restaurant_name=" ✿ Flour Power Bakery  ✿"
owner= "Mischa Joson ⋆.𐙚 ̊"
openingHours= "11:00AM - 8:00PM"

# Int
year_since= 2025

#List
product_names= ["Apple Turnover", "Pain au Chocolat", "Almond Bear Claw", "Raspberry Strudel", "Blueberry Danish", "Cinammon Roll", "Sticky Pecan Bun", "Lemon Bar", "Brioche Loaf", "Panettone", "Lemon Tart", "Strawberry Tart", "Mango Tart", "Carrot Cake", "Red Velvet Cupcakes", "Madeleines", "Chocolate Dream Cake", "Strawberry Shortcake", "Caramel Brownie", "Chocolate Chip Cookie"]

#Dictionary
menu={
    "Apple Turnover": 110,
    "Pain au Chocolat": 95, 
    "Almond Bear Claw": 120,
    "Raspberry Strudel": 110,
    "Blueberry Danish": 110,
    "Cinammon Roll": 90,
    "Sticky Pecan Bun": 90,
    "Lemon Bar": 60,
    "Brioche Loaf": 220,
    "Panettone": 240,
    "Lemon Tart": 80,
    "Strawberry Tart": 80,
    "Mango Tart": 80,
    "Carrot Cake": 120,
    "Red Velvet Cupcakes": 110,
    "Madeleines": 90,
    "Chocolate Dream Cake": 450,
    "Strawberry Shortcake": 120,
    "Caramel Brownie": 90,
    "Chocolate Chip Cookie": 75
}

display(restaurant_name, target="name1")
display(f"by {owner}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Mon-Sat {openingHours}", target="openingHours")

display(product_names[0], target="prod1")
display(f"P{menu['Apple Turnover']:.2f}", target="price1")

display(product_names[1], target="prod2")
display(f"P{menu['Pain au Chocolat']:.2f}", target="price2")

display(product_names[2], target="prod3")
display(f"P{menu['Almond Bear Claw']:.2f}", target="price3")

display(product_names[3], target="prod4")
display(f"P{menu['Raspberry Strudel']:.2f}", target="price4")

display(product_names[4], target="prod5")
display(f"P{menu['Blueberry Danish']:.2f}", target="price5")

display(product_names[5], target="prod6")
display(f"P{menu['Cinammon Roll']:.2f}", target="price6")

display(product_names[6], target="prod7")
display(f"P{menu['Sticky Pecan Bun']:.2f}", target="price7")

display(product_names[7], target="prod8")
display(f"P{menu['Lemon Bar']:.2f}", target="price8")

display(product_names[8], target="prod9")
display(f"P{menu['Brioche Loaf']:.2f}", target="price9")

display(product_names[9], target="prod10")
display(f"P{menu['Panettone']:.2f}", target="price10")

display(product_names[10], target="prod11")
display(f"P{menu['Lemon Tart']:.2f}", target="price11")

display(product_names[11], target="prod12")
display(f"P{menu['Strawberry Tart']:.2f}", target="price12")

display(product_names[12], target="prod13")
display(f"P{menu['Mango Tart']:.2f}", target="price13")

display(product_names[13], target="prod14")
display(f"P{menu['Carrot Cake']:.2f}", target="price14")

display(product_names[14], target="prod15")
display(f"P{menu['Red Velvet Cupcakes']:.2f}", target="price15")

display(product_names[15], target="prod16")
display(f"P{menu['Madeleines']:.2f}", target="price16")

display(product_names[16], target="prod17")
display(f"P{menu['Chocolate Dream Cake']:.2f}", target="price17")

display(product_names[17], target="prod18")
display(f"P{menu['Strawberry Shortcake']:.2f}", target="price18")

display(product_names[18], target="prod19")
display(f"P{menu['Caramel Brownie']:.2f}", target="price19")

display(product_names[19], target="prod20")
display(f"P{menu['Chocolate Chip Cookie']:.2f}", target="price20")



  