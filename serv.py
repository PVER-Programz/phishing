
from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import csv
import os
import time

app = Flask(__name__)
CORS(app)
count={}

@app.route('/login', methods=['POST'])
def login():
	data = request.get_json(silent=True)
	print("LOG1 Data:", data)
	perms = random.choice([True, False])
	fields = ['userid', 'password', 'time']
	file_exists = os.path.exists("log1.csv")
	with open("log1.csv", "a", newline="") as file:
		writer = csv.DictWriter(file, fieldnames=fields)
		if not file_exists or os.path.getsize("log1.csv") == 0:
			writer.writeheader()
		writer.writerow(data)
	return jsonify({
		"auth": False
	})



@app.route('/login2', methods=['POST'])
def login2():
	global count
	data = request.get_json(silent=True)
	print("LOG2 Data:", data)
	# perms = random.choice([True, False])
	fields = ['register_number', 'username', 'password']
	file_exists = os.path.exists("log2.csv")
	with open("log2.csv", "a", newline="") as file:
		writer = csv.DictWriter(file, fieldnames=fields)
		if not file_exists or os.path.getsize("log2.csv") == 0:
			writer.writeheader()
		writer.writerow(data)
	try:
		count[userid]+=1
	except KeyError:
		count[userid]=1
	# if 
	return jsonify({
		"proceed": False
	})

if __name__ == '__main__':
	app.run(host='0.0.0.0', port=5432, debug=True)
