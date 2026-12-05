
from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import csv
import os

app = Flask(__name__)
CORS(app)


@app.route('/login', methods=['POST'])
def login():
	data = request.get_json(silent=True)
	print("LOG1 Data:", data)
	perms = random.choice([True, False])
	fields = ['userid', 'password']
	file_exists = os.path.exists("log1.csv")
	with open("log1.csv", "a", newline="") as file:
		writer = csv.DictWriter(file, fieldnames=fields)
		if not file_exists or os.path.getsize("data.csv") == 0:
			writer.writeheader()
		writer.writerow(data)
	return jsonify({
		"auth": perms
	})



@app.route('/login2', methods=['POST'])
def login2():
	data = request.get_json(silent=True)
	print("LOG2 Data:", data)
	perms = random.choice([True, False])
	fields = ['register_number', 'username', 'mandakasayam']
	return jsonify({
		"proceed": perms
	})

if __name__ == '__main__':
	app.run(host='0.0.0.0', port=5432, debug=True)
