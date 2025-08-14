from flask import Flask, render_template, request

my_app = Flask(__name__)

def track_profit(average_cost_per_unit, quantity, current_msrp):
    if average_cost_per_unit <= 0 or quantity <= 0 or current_msrp <= 0:
        return None
    
    total_cost = quantity * average_cost_per_unit
    current_value = quantity * current_msrp
    profit = round(current_value - total_cost, 2)
    percentage_gain = round((profit / total_cost) * 100, 2)
    return profit, percentage_gain

@my_app.route('/', methods=['GET', 'POST'])
def home():
    profit = None
    percentage_gain = None
    if request.method == 'POST':
        avg_cost = float(request.form['avg-cost'])
        quantity = float(request.form['quantity'])
        current_price = float(request.form['current-price'])
        result = track_profit(avg_cost, quantity, current_price)
        if result:
            profit, percentage_gain = result
    return render_template('index.html', profit=profit, percentage_gain=percentage_gain)

if __name__ == '__main__':
    my_app.run()

#Just my own notes to remember when I check on here, values from html forms return a string so it needs a float() to do the math here
#The if statement in track_profit is to make sure that 0/negatives  inputted as to bypass the required tag in the HTML