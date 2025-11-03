from flask import Flask, render_template, request, redirect, url_for

app=Flask(__name__)

pessoa={
 'nome':'Gabriel',
 'idade':26,
 'telefone':'1198288-2679' 
}
@app.route('/teste')
def index():
    return render_template('index3.html',pessoa=pessoa)


alunos=[]
@app.route('/',methods=['POST','GET'])
def casa():
    nome=request.form.get('nome')
    RG=request.form.get('RG')
    idade=request.form.get('idade')
    email=request.form.get('email')
    alunos.append({'nome':nome, 'RG':RG,'idade':idade,'email':email})
   
    return render_template('register.html',alunos=alunos)

app.run(debug=True)