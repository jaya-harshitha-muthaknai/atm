
from flask import Flask,request,redirect,url_for,render_template,make_response
from datetime import datetime
app=Flask(__name__)
userdata={}
statements={}
@app.route('/')
def home():
    return render_template("welcome.html")
@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        username=request.form.get('uname')
        userpassword=request.form.get('upassword')
        useremail=request.form.get('uemail')
        userpin=request.form.get('pin_no')
        if username not in userdata:
            userdata[username]={'password':userpassword,'email':useremail,'pinno':userpin,'Amount':0}

            if username not in statements:
                statements[username]={'deposit_statements':[],'withdraw_statements':[]}
            return redirect(url_for('login'))
        
        else:
            return f'username already existed'
    return render_template('register.html')
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        login_username=request.form.get('uname')
        login_password=request.form.get('upassword')
        if login_username in userdata:
            if userdata[login_username]['password']==login_password:
                resp=make_response(redirect(url_for('dashboard')))
                resp.set_cookie('userdata',login_username)
                return resp
            
            else:
                return 'password wrong'
        else:
            return 'username wrong'
    return render_template('login.html')
@app.route('/dashboard')
def dashboard():

    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        return render_template('dashboard.html',username=username)
    else:
        return redirect(url_for('login'))
@app.route('/deposit',methods=['GET','POST'])
def deposit():
    if request.cookies.get('userdata'):
        if request.method=='POST':
            username=request.cookies.get('userdata')
            deposit_amount=int(request.form.get('amount'))
            if deposit_amount>0:
                if deposit_amount<=50000:
                    if deposit_amount%100==0:

                        # userdata[username]['Amount'] += deposit_amount
                        userdata[username]['Amount']=userdata[username]['Amount']+deposit_amount
                        deposit_time=datetime.now()
                        deposit_data=(deposit_amount,deposit_time)
                        statements[username]['deposit_statements'].append(deposit_data)

                        
                        return redirect(url_for('balance'))
                    else:
                        return f'Amount is not a multiple of 100'
                else:
                    return f'amount exceeded than 50000'
            else :
                return f'{deposit_amount}Amount should be greater than 0'
        return render_template('deposit.html')
        
    else:
        return redirect(url_for('login'))
@app.route('/withdraw',methods=['GET','POST'])
def withdraw():
    if request.cookies.get('userdata'):
        if request.method=='POST':
            username=request.cookies.get('userdata')
            balance_amount=userdata[username]['Amount']
            withdraw_amount=int(request.form.get('amount'))
            if withdraw_amount>0:
                if withdraw_amount%100==0:
                    if withdraw_amount<=balance_amount:
                        userdata[username]['Amount']=balance_amount-withdraw_amount
                        withdraw_time=datetime.now()
                        withdraw_data=(withdraw_amount,withdraw_time)
                        statements[username]['withdraw_statements'].append(withdraw_data)
                        return redirect(url_for('balance'))
                    else:
                        return f'balance amount is insuffiecient'
                
                else:
                        return f'Amount is not a multiple of 100'
            else :
                return f'{withdraw_amount}Amount should be greater than 0'
        return render_template('withdraw.html')
    else:
        return redirect(url_for('login'))

@app.route('/balance')
def balance():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        stored_balance=userdata[username]['Amount']
        return render_template('balance.html', stored_balance=stored_balance)
    else:
        return redirect(url_for('login'))

@app.route('/user_statements')
def user_statements():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        deposit_statementsdata=statements[username]['deposit_statements']
        withdraw_statementsdata=statements[username]['withdraw_statements']
        return render_template('statements.html',deposit_statementsdata=deposit_statementsdata,withdraw_statementsdata=withdraw_statementsdata)
        
    else:
        return redirect(url_for('login'))   
        
@app.route('/delete_account')
def delete_account():
    if request.cookies.get("userdata"):
        username=request.cookies.get('userdata')
        if username in userdata:
            userdata.pop(username)             
            resp=make_response(redirect(url_for('home')))
            resp.delete_cookie('userdata')
            return resp
        else:
            return redirect(url_for('login'))
@app.route('/logout')
def logout():
    if request.cookies.get("userdata"):
        username=request.cookies.get('userdata')
        if username in userdata:           
            resp=make_response(redirect(url_for('login')))
            resp.delete_cookie('userdata')
            return resp
        else:
            return redirect(url_for('login'))
    
app.run(use_reloader=True,debug=True)

