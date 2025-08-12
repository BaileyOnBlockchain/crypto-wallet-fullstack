from flask import Flask, jsonify, request

app = Flask(__name__)
wallet = {'balance': 100.0, 'transactions': []}

@app.route('/')
def index():
    return open('index.html').read()

@app.route('/balance', methods=['GET'])
def get_balance():
    return jsonify({'balance': wallet['balance']})

@app.route('/send', methods=['POST'])
def send():
    data = request.json
    amount = data['amount']
    if amount <= wallet['balance']:
        wallet['balance'] -= amount
        wallet['transactions'].append(f'Sent {amount} BTC')
        return jsonify({'success': True})
    return jsonify({'success': False}), 400

if __name__ == '__main__':
    app.run(debug=True)