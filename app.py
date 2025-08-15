from flask import Flask, render_template, request, redirect, url_for, flash
import smtplib

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for flashing messages

# Replace these values with your email details
EMAIL_ADDRESS = 'restaurant.order05@gmail.com'
EMAIL_PASSWORD = 'feec moly mgxu ihrg'  # Use your generated App Password here

# Dummy data for restaurants, their prices, and email addresses
restaurants = {
    "Pizza Place": {
        "email": "siddharthaghosh2004@gmail.com",
        "menu": {
            "Margherita Pizza": 10,
            "Pepperoni Pizza": 12,
            "Veggie Pizza": 9
        }
    },
    "Burger Joint": {
        "email": "xiib53.siddharthaghosh@gmail.com",
        "menu": {
            "Cheeseburger": 8,
            "Veggie Burger": 7,
            "Double Burger": 10
        }
    },
    "Sushi Spot": {
        "email": "sanjibgsh100@gmail.com",
        "menu": {
            "California Roll": 12,
            "Nigiri": 15,
            "Sashimi": 18
        }
    },
}

@app.route('/')
def index():
    return render_template('index.html')  # Ensure this renders the correct index page

@app.route('/abc')
def abc():
    return render_template('abc.html')

@app.route('/nutrients')
def nutrients():
    return render_template('nutrients.html')

@app.route('/aboutus')
def aboutus():
    return render_template('aboutus.html')

@app.route('/content')
def content():
    return render_template('content.html')

@app.route('/customer')
def customer():
    return render_template('customer.html')

@app.route('/manual')
def manual():
    return render_template('manual.html')

@app.route('/order')
def order():
    return render_template('order.html', restaurants=restaurants)

@app.route('/place_order', methods=['POST'])
def place_order():
    restaurant_name = request.form.get('restaurant')
    food_item = request.form.get('food_item')
    quantity = int(request.form.get('quantity'))
    health_concern = request.form.get('health_concern')  # Get selected health concern

    # Error handling if restaurant or food item is not found
    if restaurant_name not in restaurants or food_item not in restaurants[restaurant_name]['menu']:
        flash('Invalid restaurant or food item selected.')
        return redirect(url_for('index'))

    price = restaurants[restaurant_name]['menu'][food_item]
    total_price = price * quantity

    # Email the order to the respective restaurant
    email_sent = send_email(
        restaurant_name,
        food_item,
        quantity,
        total_price,
        restaurants[restaurant_name]['email'],
        health_concern
    )

    if email_sent:
        flash(f'Order placed successfully! Total amount to be paid: ${total_price:.2f}\n\nEmail sent successfully!!')
    else:
        flash('Failed to send the email. Please try again later.')

    return redirect(url_for('order'))

def send_email(restaurant_name, food_item, quantity, total_price, restaurant_email, health_concern):
    subject = f"New Order from {restaurant_name}"
    body = (
        f"An Order through Eatwise\n"
        f"You have a new order!\n\n"
        f"Restaurant: {restaurant_name}\n"
        f"Food Item: {food_item}\n"
        f"Quantity: {quantity}\n"
        f"Total Price: ${total_price:.2f}\n"
    )

    # Include health instructions based on health concern
    if health_concern == "cholesterol":
        body += "Note: Customer has cholesterol concerns. Please use less than 7ml of oil and less than half a teaspoon of butter.\n"
    elif health_concern == "influenza":
        body += "Note: Customer has influenza concerns. Please use less spicy food and limit dairy to less than 200ml of milk or yogurt.\n"

    try:
        # Using Gmail's SMTP server
        with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
            smtp.starttls()  # Start TLS encryption
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)  # Log in using your App Password
            msg = f'Subject: {subject}\n\n{body}'
            smtp.sendmail(EMAIL_ADDRESS, restaurant_email, msg)  # Send email to the restaurant's email
        return True  # Return True if email sent successfully
    except Exception as e:
        print(f"An error occurred: {e}")  # Log the error
        return False  # Return False if there was an error

if __name__ == '__main__':
    app.run(debug=True)
