# import flask module
from flask import *
import pymysql
# pymysql is apython module that enables you create a connection to the mysql database.
import os



# create an app
app = Flask(__name__)

# below we configure where the product image shall be saved
app.config['UPLOAD_FOLDER'] ='static/images'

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

         # Check if email already exists
        check_sql = "SELECT * FROM users WHERE email = %s"
        cursor.execute(check_sql, (email,))
        user = cursor.fetchone()


        if user:
            return jsonify({
                "message": "user already registered"
            })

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
    
import pymysql.cursors 
# below is the sign in api endpiont
@app.route("/api/signin", methods = ["POST"])
def signin():
    if request.method == "POST":
        # extract data from postman
        email = request.form["email"]
        password = request.form["password"]

        # create a connection to the DB
        connection = pymysql.connect(host="localhost", password="", user="root", database="sokogarden")

        # create a cursor
        cursor= connection.cursor(pymysql.cursors.DictCursor)

        # structure the sql query to check whether the person trying to lpogin already has an account
        sql = "select * from users where email = %s and password = %s"

        # create a tupleto hold your detials
        data = (email, password)

        # by use of the cursor, execute the query
        cursor.execute(sql, data)

        # check how many rows are retured when the query get executed.
        count = cursor.rowcount

        if count == 0:
            return jsonify({"message" : "Login Failed. Please check on the detials entered."})
        else:
            # if the user is there take the detials of the user and store them onto a variable and return a message to the user
            user = cursor.fetchone()

            return jsonify({"message" : "Login success", "user" : user})

# create a route below that is able toadd the product
@app.route("/api/addproduct", methods = ["POST"])
def products():
    if request.method == "POST":
        # Replace the extraction lines inside your route with this:
        product_name = request.form["product_name"]
        product_description = request.form["product_description"]
        product_cost = request.form["product_cost"]
        product_photo = request.files["product_photo"]
        product_category = request.form("product_category")

       


        # since the product is atype of afile ,we shall extract the nam,e of the product and that name shall be store into the database while the photo of the product shall be store into the static/imagesfolder.

        filename = product_photo.filename

        # specify where the image will be saved
        photo_path = os.path.jion(app.config["UPLOAD_FOLDER"], filename)

        # save the image
        product_photo.save(photo_path)

        connection = pymysql.connect(host="localhost", password="", user="root", database="sokogarden")

        cursor = connection.cursor(pymysql.cursors.DictCursor)

        sql = "INSERT INTO products (product_name, product_description, product_cost, product_photo, product_category) VALUES (%s, %s, %s, %s, %s)"

        data = (product_name,product_description,product_cost,filename,product_category)

        cursor.execute(sql, data)

        connection.commit()

        return jsonify({"message": "Product added successfully"})
    

# below is the get product route
@app.route("/api/getproducts", methods=["GET"])
def get_product_detials():
    if request.method == "GET":
        # creare a connection to the DB
        connection = pymysql.connect(host='localhost', user='root', password='', database="sokogarden")

        # below is our cursor
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        # structure the sql query for fetcxhing all the product
        sql = "select * from products"

        # by use of the cursor execute the query
        cursor.execute(sql)

        # create avariable that will hold all those products
        product = cursor.fetchall()

        # close the connection
        connection.close()

        # return the products as the responce
        return jsonify(product)

    

app.run(debug=True)