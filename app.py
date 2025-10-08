from flask import Flask, render_template

app = Flask(__name__)

# Route for the main portfolio page (index.html)
@app.route('/')
def index():
    return render_template('index.html')

# Route for the String Uppercase Converter
@app.route('/string-uppercase')
def string_uppercase():
    return render_template('stringuppercase.html')

# Route for the Area of a Triangle Calculator
@app.route('/area-triangle')
def area_triangle():
    return render_template('areaoftriangle.html')

# Route for the Area of a Circle Calculator
@app.route('/area-circle')
def area_circle():
    return render_template('areaofcircle.html')

if __name__ == '__main__':
    app.run(debug=True)