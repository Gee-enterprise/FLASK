# import flask 
from flask import *

# initialize the app 
app=Flask(__name__)

# define route/endpoint
@app.route("/api/home")

# define your function 
def home():
    return "welcome home"


@app.route("/api/products")
def products():
    return "welcome to our products"


@app.route("/api/service")
def services():
    return "Welcome to our services"

@app.route("/api/contact")
def contacts():
    return "Please contact us here"

@app.route("/api/calc",methods=["POST"])
def calc():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int(num1)+int(num2)
    return jsonify({"Sum":answer})








# run the app 
app.run(debug=True)