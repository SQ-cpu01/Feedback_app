from flask import Flask, request, render_template
from flask_sqlalchemy import SQLAlchemy
#render_template -> loads html files
#request -> reads data from the browser

ENV = 'dev' #variable ENV which is set in development mode
app = Flask(__name__)

#if we are running in the development mode, do this
if ENV == 'dev': 
    app.debug = True #detailed error pages, auto reload when code changes, debugging console
#without debug you'd see "500 Internal Server Error"
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:Pass1@localhost/feedback_app'
else:
    app.debug = False
    app.config['SQLALCHEMY_DATABASE_URI'] = ''

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#storing SQLAlchemy object in a db variable
#everything related to this database will be accessed through db
db = SQLAlchemy(app) 

#creating a model (since SQL stores data in tables, we must explain it which data goes where)
class Feedback(db.Model):
    __tablename__ = 'feedback'
    id = db.Column(db.Integer, primary_key = True)
    customer = db.Column(db.String, unique = True)
    dealer = db.Column(db.String(200))
    rating = db.Column(db.Integer)
    comments = db.Column(db.Text())

    #creating a constructor
    #__init__ means initializing new field for the table
    #self = object being entered
    def __init__(self, customer, dealer, rating, comments):
        self.customer = customer
        self.dealer = dealer
        self.rating = rating
        self.comments = comments




@app.route('/') #route
def index(): #method
    return render_template("index.html")

@app.route("/submit", methods=['POST']) #if someone sends data to /submit, run this function
def submit():
    if request.method == 'POST':
        customer = request.form['customer']
        dealer = request.form['dealer']
        rating = request.form['rating']
        comments = request.form['comments']

        #print(customer, dealer, rating, comments)

        if customer == '' or dealer == '': #If the user left blank these two fields
            return render_template("index.html", message='Please enter the required fields!')

        if db.session.query(Feedback).filter(Feedback.customer == customer).count() == 0:
            data = Feedback(customer, dealer, rating,comments)
            db.session.add(data)
            db.session.commit()

            return render_template('success.html')
        else:
            return render_template("index.html", message='You have already submitted feedback!')



if __name__ == "__main__":
    app.debug = True
    app.run()



