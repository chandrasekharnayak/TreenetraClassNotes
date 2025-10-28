from flask import Flask, request, redirect, url_for, render_template,session,jsonify
import csv,os

app = Flask(__name__)
app.secret_key = "supersecretkey"
CSV_FILE='data.csv'

#Ensure csv exist

if not os.path.exists(CSV_FILE): # agar csv file ess path mein nehi hai
    with open(CSV_FILE,'w',newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["emp_id","name","email","phone","address","batch","password"])

#Read csv
def read_user():
    with open(CSV_FILE,"r") as f:
        reader = csv.DictReader(f)
        return list(reader)

#wrire csv
def write_users(users):
    with open(CSV_FILE,"w",newline="") as f:
        fieldnames = ["emp_id","name","email","phone","address","batch","password"]
        writer = csv.DictWriter(f,fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(users)



#--------------------------signup------------------------------------
@app.route("/signup",methods=['GET','POST'])
def signup():
    if request.method == 'POST':
        users = read_user()
        emp_id = len(users)+1
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        address = request.form["address"]
        batch = request.form["batch"]
        password = request.form["password"]
        confirm_password = request.form["confirm pass"]

        if password != confirm_password:
            return "Password missmatched"

        #save user
        users.append({
            "emp_id":emp_id,
            "name":name,
            "email":email,
            "phone":phone,
            "address":address,
            "batch":batch,
            "password":password
            })
        write_users(users)
        return redirect("login")
    return render_template("signup.html")

#-----------------------------------Login--------------------------------------
@app.route("/login",methods=['GET','POST'])
def login():
    if request.method =="POST":
        email = request.form["email"]
        password = request.form["password"]

        users = read_user()
        for user in users:
            if user["email"] == email and user["password"] == password:
                session["user"]=user
                return redirect(url_for("dashboard"))

        return "Invalid credential"
    return render_template("login.html")


#----------------dashboard---------------------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    users = read_user()
    return render_template("dashboard.html",user=session["user"],users = users)


#-------------------------------Logout----------------
@app.route("/logout")
def logout():
    session.pop("user",None)
    return redirect(url_for("login"))


#---------------------------Backend CRUD API------------------

@app.route("/api/users",methods=["GET"])
def get_users():
    return jsonify(read_user())

@app.route("/api/users/<int:emp_id>",methods=['GET'])
def get_user(emp_id):
    users = read_user()
    for i in users:
        if int(i['emp_id'])==emp_id:
            return jsonify(i)
        return jsonify({"error:users not found"}),404

@app.route("/api/users",methods=["POST"])
def create_user():
    users = read_user()
    new_id = len(users)+1
    data = request.json
    data['emp_id']=new_id
    users.append(data)
    write_users(users)
    return jsonify(data),201

@app.route("/api/users/<int:emp_id>",methods=["PUT","PATCH"])
def update_user(emp_id):
    users = read_user()
    for user in users:
        if int(user["emp_id"])==emp_id:
            user.update(request.json)
            write_users(users)
            return jsonify(users)
    return jsonify({"error":"user is not avl"})

@app.route("/api/users/<int:emp_id>",methods=["DELETE"])
def delete_user(emp_id):
    users = read_user()
    for user in users:
        if int(user["emp_id"])==emp_id:
            users.remove(user)
            write_users(users)
            return jsonify({"message:deleted"})
    return jsonify({"error":"user not avl"})


if __name__ == '__main__':
    app.run(debug=True)