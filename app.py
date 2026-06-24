# import flask module
from flask import *
import pymysql
# pymysql is apython module that enables you create a connection to the mysql database.

# create an app
app = Flask(__name__)


# define the signup/register url endpiont
@app.route("/api/signup", methods=["POST"])
def signup():
    if request.method == "POST":
        # get the detials passed from the postman
        username = request.form["username"]
        password = request.form["password"]
        email = request.form["email"]
        phone = request.form["phone"]

        # create a connection to my myspl databse by the use of my sql module
        connection = pymysql.connect(host="localhost", password="", user="root", database="sokogarden")

        # create a cursor
        cursor = connection.cursor()

        # structure the sql query for insert
        # %s it stands for pre-prepared statment. It is a placeholderthat wil replace actual values
        sql = "insert into users(username, password, email, phone) values (%s, %s, %s, %s)"

        # create a tuple  to hold all your data available on the variables
        data = (username, password, email, phone)

        # by use of the cursor, execure the sql query as you replace the placeholders with the actual valus
        cursor.execute(sql, data)

        # commit the changes to the databse
        connection.commit()

        #give a rensponse to the users
        return jsonify({"message" : "user registed successfully"})



app.run(debug=True)