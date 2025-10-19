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



from pyscript import document, display

def create_order(e):
    item1 = document.getElementById("item1")
    item2 = document.getElementById("item2")
    item3 = document.getElementById("item3")
    item4 = document.getElementById("item4")
    item5 = document.getElementById("item5")
    item6 = document.getElementById("item6")
    item7 = document.getElementById("item7")
    item8 = document.getElementById("item8")
    item9 = document.getElementById("item9")
    item10 = document.getElementById("item10")
    item11 = document.getElementById("item11")
    item12 = document.getElementById("item12")
    item13 = document.getElementById("item13")
    item14 = document.getElementById("item14")
    item15 = document.getElementById("item15")
    item16 = document.getElementById("item16")
    item17 = document.getElementById("item17")
    item18 = document.getElementById("item18")
    item19 = document.getElementById("item19")
    item20 = document.getElementById("item20")
    
    total = (float(item1.value) * item1.checked + 
            float(item2.value) * item2.checked + 
            float(item3.value) * item3.checked + 
            float(item4.value) * item4.checked + 
            float(item5.value) * item5.checked + 
            float(item6.value) * item6.checked + 
            float(item7.value) * item7.checked + 
            float(item8.value) * item8.checked + 
            float(item9.value) * item9.checked + 
            float(item10.value) * item10.checked + 
            float(item11.value) * item11.checked + 
            float(item12.value) * item12.checked + 
            float(item13.value) * item13.checked + 
            float(item14.value) * item14.checked + 
            float(item15.value) * item15.checked + 
            float(item16.value) * item16.checked + 
            float(item17.value) * item17.checked + 
            float(item18.value) * item18.checked + 
            float(item19.value) * item19.checked + 
            float(item20.value) * item20.checked)
    
    customer_name = document.getElementById("customer").value
    customer_address = document.getElementById("address").value
    contact_number = document.getElementById("contact_number").value
        
    display(f"Order for {customer_name}", target="order_output1")
    display(f"Address: {customer_address}", target="order_output2")
    display(f"Contact number: {contact_number}", target="order_output3")
    display(f"Total: ₱ {total:.2f} ", target="show")

    #Citation:
    #item1: Puff pastry apple turnovers with apple pie filling | Recipe in 2025 | Apple puff pastry, Apple turnovers, Apple pies filling. (2025, August 1). Pinterest. https://ph.pinterest.com/pin/5066618330694699/
    #item2: Rossio, E. (2025, February 6). Bakery Photo Ideas. Pinterest. https://ph.pinterest.com/pin/3659243440553063/
    #item3: Bell, L. (2025, February 8). Bear Paws Pastry. Pinterest. https://ph.pinterest.com/pin/67483694411435772/
    #item4: Raspberry Rhubarb toaster Strudel | Delicious breakfast recipe. (2024, April 23). Pinterest. https://ph.pinterest.com/pin/50243352085546664/
    #item5: Henry, C. K. (2025, April 23). Wild Blueberry Coffee Cake Danishes - BRIGHT MOMENT CO. Pinterest. https://ph.pinterest.com/pin/1618549864059451/
    #item6: Lf, F. (2025, June 22). Чистое Питание. Pinterest. https://ph.pinterest.com/pin/422281211784427/
    #item7: Big Fat Pecan Sticky Buns | Recipe | Sticky buns recipes, Breakfast sweets, Sweet recipes. (2022, November 7). Pinterest. https://ph.pinterest.com/pin/211174978475990/
    #item8: Lemon Crumb Bars — One Pot Pia | Recipe in 2025 | Lemon recipes, Dessert bars, Baking. (2025, April 21). Pinterest. https://ph.pinterest.com/pin/17310779813992713/
    #item9: Brioche Bread | Recipe | Brioche bread, Bread recipes sweet, Bread recipes homemade. (2024, March 9). Pinterest. https://ph.pinterest.com/pin/420382946489548857/
    #item10: Panettone al pistacchio a lievitazione naturale. (n.d.). Pinterest. https://ph.pinterest.com/pin/22166223157666173/
    #item11: Michelle. (2025, August 1). Lemon Tart Aesthetic. Pinterest. https://ph.pinterest.com/pin/296182113015145700/
    #item12: Patricia. (2025, February 10). Sweet Cafe. Pinterest. https://ph.pinterest.com/pin/83246293106314213/
    #item13: Evelyn. (2025, October 5). #호의집 비와 더위 그리고 망고로 가득했던 지난 주의 기록🥭😋 모두 월요팅입니다!💪🏻 - 2025. Pinterest. https://ph.pinterest.com/pin/735142339217207673/
    #item14: Falcon, C. (2024, May 21). Pretty Carrot Cake. Pinterest. https://ph.pinterest.com/pin/1266706139705067/
    #item15: Maki, S. (2024, October 6). diy floral cupcakes. Pinterest. https://ph.pinterest.com/pin/4503668372412702/
    #item16: Linton, A. (2025, August 30). madeleines 🩷. Pinterest. https://ph.pinterest.com/pin/8655424281861160/
    #item17: Reed, K. (2024, November 12). fig cake 🍰. Pinterest. https://ph.pinterest.com/pin/492649953411459/
    #item18: Sithole, P. (2025, July 27). Pretty Dessert. Pinterest. https://ph.pinterest.com/pin/9640586697858992/
    #item19: Sea Salt Caramel Brownies - Kitchen-by-the-Sea | Recipe in 2025 | Caramel brownies, Salted caramel brownies, Salted caramel brownie recipe. (2025, February 25). Pinterest. https://ph.pinterest.com/pin/844493675812545/
    #item20: Chocolate Chip Cookies with Peanut Butter Topping. (2020, September 14). Pinterest. https://ph.pinterest.com/pin/337347828357103119/
    