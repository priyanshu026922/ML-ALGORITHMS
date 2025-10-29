from flask import Flask,render_template,request,redirect, url_for
###WSGI Application
app=Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H1>Welcome to the flask course</H1></html>"

@app.route("/index",methods=['GET'])
def  index():
    return render_template('index.html')



@app.route('/form',methods=['GET','POST'])
def form():
    if request.method=='POST':
        name=request.form['name']
        return f'hello{name} are you!!!'
    return render_template('form.html')


@app.route('/successres/<int:score>')
def successres(score):
    res=""
    if score>=50:
        res="PASSED"
    else:
        res="FAILED"
    
    exp={'score':score,"res":res}

    return render_template('result1.html',results=exp)



@app.route('/success/<int:score>')
def success(score):
    # return f"marks is "+str(score)
    res=""
    if score>=50:
     res=100
    else:
        res=2

    return render_template('result.html',results=res)



@app.route('/submit',methods=['POST','GET'])
def submit():
   total_score=0
   if request.method=='POST':
       x=float(request.form['science'])
       y=float(request.form['maths'])
       z=float(request.form['datascience'])
       c=float(request.form['c'])
       total_score=(x+y+z+c)/4
       return redirect(url_for('successres',score=total_score))

   return render_template('getresult.html',score=None)
 
        

if __name__=="__main__":
    app.run(debug=True)
