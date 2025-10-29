import pickle
from flask import Flask,request,jsonify,render_template
import numpy as np
import pandas as pd

application=Flask(__name__)
app=application

##import rifdge reg and scaler pickle

ridge_mode=pickle.load(open('ridge.pkl'),'rb')



@application.route("/")
def index():
    return render_template('index.html')

@application.route('/predictdata',method=['GET','POST'])
def predict_datapoint():
    if request.method=="POST":
        pass
    else:
        return render_template('home.html')

if __name__=="__main__":
    application.run(host="0.0.0.0")