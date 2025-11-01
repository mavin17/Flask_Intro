from flask import Flask, render_template, request, redirect, url_for
from LinkedList import Playlist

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

playlist = Playlist() 
# Route for the Playlist Manager
@app.route('/playlist-manager', methods=['GET', 'POST'])
def playlist_manager():
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'add_end':
            # Insert O(n)
            title = request.form['title']
            artist = request.form['artist']
            playlist.insert_at_end({'title': title, 'artist': artist})
            
        elif action == 'add_index':
            # Insert at Index O(n)
            # Ensure these names match the HTML's 'name' attributes
            title = request.form['title_index']        # Reads 'title_index'
            artist = request.form['artist_index']      # Reads 'artist_index'
            index = int(request.form['index_position']) # Reads 'index_position'
            
            try:
                # We use index - 1 to convert 1-based user input to 0-based Python index
                playlist.insert_at({'title': title, 'artist': artist}, index - 1) 
            except IndexError:
                # If index is bad, the list remains unchanged
                pass
        
        elif action == 'play_next':
            # Remove Head O(1)
            playlist.remove_at_beginning() 
        
        elif action == 'remove_title':
            # Remove by data O(n)
            title_to_remove = request.form['remove_title']
            playlist.remove_at(title_to_remove)

        # Redirect/Get pattern
        return redirect(url_for('playlist_manager'))
        
    # GET: Display the current playlist
    return render_template(
        'playlistmanager.html', 
        songs=playlist.to_list()
    )
    
@app.route('/infix-postfix', methods=['GET', 'POST'])
def infix_postfix_converter():
    """Handles the Infix-to-Postfix conversion page."""
    
    infix_expression = ""
    postfix_result = ""
    
    if request.method == 'POST':
        # Get data from the form
        infix_expression = request.form['infix_expression']
        if infix_expression:
            # Call our Python function
            postfix_result = infix_to_postfix(infix_expression)
            
    # Re-render the same page, passing in the result
    return render_template(
        'infix_postfix.html', 
        result=postfix_result,
        infix=infix_expression  # Pass back the original input
    )
def infix_to_postfix(expression):
    """Converts an infix expression to postfix using the Shunting Yard Algorithm."""
    
    # Operator precedence mapping
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    
    operator_stack = []
    postfix_output = []
    
    # Clean up expression: add spaces around operators to make tokenizing easy
    spaced_expression = ""
    for char in expression:
        if char in "+-*/^()":
            spaced_expression += f" {char} "
        else:
            spaced_expression += char
            
    tokens = spaced_expression.split()
    
    for token in tokens:
        if token.isalnum():  # Operand (e.g., A, B, 10, 5)
            postfix_output.append(token)
            
        elif token == '(':  # Left parenthesis
            operator_stack.append(token)
            
        elif token == ')':  # Right parenthesis
            while operator_stack and operator_stack[-1] != '(':
                postfix_output.append(operator_stack.pop())
            operator_stack.pop()  # Discard the '('
            
        else:  # Operator
            while (operator_stack and 
                   operator_stack[-1] != '(' and
                   precedence.get(operator_stack[-1], 0) >= precedence.get(token, 0)):
                postfix_output.append(operator_stack.pop())
            operator_stack.append(token)
            
    # Pop remaining operators from stack
    while operator_stack:
        postfix_output.append(operator_stack.pop())
        
    return " ".join(postfix_output)


if __name__ == '__main__':
    app.run(debug=True)