import numpy as np
import joblib
import os
from flask import Flask, request, render_template

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(BASE_DIR, 'models', 'model.pkl'))
scale = joblib.load(os.path.join(BASE_DIR, 'models', 'scaler.pkl'))


@app.route('/')  # rendering the html template
def home():
    return render_template('home.html')


@app.route('/predict', methods=["POST", "GET"])  # rendering the html template
def predict():
    return render_template('predict.html')


@app.route('/submit', methods=["POST", "GET"])  # route to show the predictions in a web UI
def submit():
    try:
        input_feature = [float(value) for value in request.form.values()]
    except ValueError:
        return render_template("submit.html", error="Please complete every field with a valid number.")

    input_feature = np.array(input_feature).reshape(1, -1)
    data_scaled = scale.transform(input_feature)
    prediction = model.predict(data_scaled)
    prediction = int(prediction[0])

    applicant_income = input_feature[0][5]
    coapplicant_income = input_feature[0][6]
    loan_amount = input_feature[0][7] * 1000
    credit_history = input_feature[0][9]
    self_employed = input_feature[0][4]

    review_items = []
    if credit_history == 0:
        review_items.append("Verify repayment history with an approved credit bureau or supporting records.")
    if loan_amount > (applicant_income + coapplicant_income) * 12 * 0.45:
        review_items.append("Confirm affordability with current income and liability documents before progressing.")
    if self_employed == 1:
        review_items.append("Request business-income continuity documents for a manual underwriter review.")
    if not review_items:
        review_items.append("Verify the declared income and identity evidence before any lending decision.")

    model_signal = "positive" if prediction == 1 else "cautious"
    result = "Eligible for human review" if prediction == 1 else "Needs additional verification"
    return render_template(
        "submit.html",
        result=result,
        model_signal=model_signal,
        review_items=review_items,
        income=int(applicant_income + coapplicant_income),
        loan_amount=int(loan_amount),
    )


if __name__ == "__main__":
    port = int(os.environ.get('PORT', 7860))
    app.run(host='0.0.0.0', port=port, debug=False)
