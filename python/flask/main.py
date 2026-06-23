from flask import Flask, render_template

app = Flask(__name__)
@app.route('/')
def bye():
    return render_template('TABLE.html','index.html')
    # return "hello_world"
    
@app.route('/')
def hi():
    return render_template('index.htm')
    # return "hello_world"
@app.route('/products')
def product():
    return "this is xyz"

    
if __name__ == "__main__":
    app.run(debug=True,port=8000) 