from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    item = request.form['item']
    amount = int(request.form['amount'])
    category = request.form['category']

    regret = "Low"

    if category == "Entertainment" and amount > 2000:
        regret = "High"

    elif category == "Shopping" and amount > 3000:
        regret = "Medium"

    return render_template(
        'result.html',
        item=item,
        amount=amount,
        category=category,
        regret=regret
    )

if __name__ == '__main__':
    app.run(debug=True)
