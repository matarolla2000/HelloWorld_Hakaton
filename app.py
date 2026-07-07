from flask import Flask, make_response, render_template, request

app = Flask(__name__)

@app.route("/")
def main():
    pass

@app.route("/register")
def register():
    pass
