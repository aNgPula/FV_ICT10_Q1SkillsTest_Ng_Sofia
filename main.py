from pyscript import document, display

def send_order(event):
    n = document.getElementById("name").value #To get the name for the summary message.
    a = document.getElementById("address").value #To get the address for the summary message.
    c = document.getElementById("contact").value  #To get the contact information for the summary message.

    Prices = {
    "Chicken Barbeque": "Php 200", 
    "Beef Caldereta": "Php 350", 
    "Lumpia": "Php 150", 
    "Leche Flan": "Php 75", 
    "Green Mango Shake": "Php 90"
    } #For the calculations in the price summary.

    FoodOpt = f'''ORDER SUMMARY \nName: {n} \nAddress: {a} \nContact-info: {c}
     ''' #What the summary message will say.
    display(FoodOpt, target="FoodOpt") #To display the summary message.

checkboxes = document.querySelectorAll("input[type=checkbox]") #To match the items
SelectItems = []
total = 0 

for checkbox in checkboxes:
    if checkbox.checked: #For the website to know what options are checked.
      label = document.querySelector(f"label[for='{checkbox.id}']") #To match the id.

      iname = label.textContent.split(' - ')[0]

      iprice = int(checkbox.value)

      order_items.append(f"{iname} (₱{iprice}.00)")

      total_price += iprice

strItms = "/n".join(SelectItems) #To make it appear on the price summary.
display(strItms, target="SumF")
