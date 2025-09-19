from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/whereami")
def whereami():
    return "My Page"

@app.route("/user/<username>")
def show_user_profile(username):
    return render_template("user_profile.html", user=username)

@app.route("/items")
def show_all_items():
    return render_template("all_items.html", items=api_data)

api_data = [

    {
       "id": 1,
       "name": "Apple",
       "description": "A fruit known for being crisp and sweet."
    },

    {
        "id": 2,
        "name": "Banana",
        "description": "A long yellow fruit that is soft and sweet."
    
    },

    {
        "id": 3,
        "name": "Cherry",
        "description": "A small, round fruit that is typically red or black."
    },

]

@app.route("/items")
def show_all_items():
    return render_template("all_items.html", items=api_data)



if __name__ == "__main__": 
    app.run(debug=True)