from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import csv
import os
import time

app = Flask(__name__)
CORS(app)
count={}
count2={}

@app.route('/login', methods=['POST'])
def login():
	global count
	data = request.get_json(silent=True)
	data['time'] = int(time.time())
	print("LOG1 Data:", data)
	perms = random.choice([True, False])
	fields = ['userid', 'password', 'time']
	file_exists = os.path.exists("log1.csv")
	with open("log1.csv", "a", newline="") as file:
		writer = csv.DictWriter(file, fieldnames=fields)
		if not file_exists or os.path.getsize("log1.csv") == 0:
			writer.writeheader()
		writer.writerow(data)
	try:
		count[data['userid']]+=1
	except:
		count[data['userid']]=1
	finally:
		print(count[data['userid']])
		perms=count[data['userid']]>3
	return jsonify({
		"auth": perms
	})



@app.route('/login2', methods=['POST'])
def login2():
	global count2
	data = request.get_json(silent=True)
	print("LOG2 Data:", data)
	# perms = random.choice([True, False])
	fields = ['register_number', 'username', 'mandakasayam']
	file_exists = os.path.exists("log2.csv")
	with open("log2.csv", "a", newline="") as file:
		writer = csv.DictWriter(file, fieldnames=fields)
		if not file_exists or os.path.getsize("log2.csv") == 0:
			writer.writeheader()
		writer.writerow(data)
	try:
		count2[data['register_number']]+=1
	except KeyError:
		count2[data['register_number']]=1
	finally:
		print(count2[data['register_number']])
		perms=count2[data['register_number']]>3
	return jsonify({
		"proceed": perms
	})

if __name__ == '__main__':
	app.run(host='0.0.0.0', port=5432, debug=True)
