from flask import flask
app = flask(__name__)
@app.route("/")
def home():
    return"""
    <html>
    <head>
        <title> my first app</title>
    </head>
    <boby>
        <H1> Welcome to docker App</H1>
        <H1> Hi how are you!!!</H1>
    </boby>
    </html>
    """
if __name__ == "_mani_":
    app.run(host = "0.0.0.00",port=5000)
