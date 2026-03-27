from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/solve", methods=["POST"])
def solve():
    data = request.get_json()
    if data["v0"] == "" :
        return str(float(data["v"]) - float(data["a"]) * float(data["t"]))
    elif data["v"] == "":
        return str(float(data["v0"]) + float(data["a"]) * float(data["t"]))
    elif data["a"] == "":
        return str((float(data["v"]) - float(data["v0"]))/float(data["t"]))
    elif data["t"] == "":
        return str((float(data["v"]) - float(data["v0"]))/float(data["a"]))
    

if __name__ == "__main__":
    app.run(debug=True)