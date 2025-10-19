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
    
if __name__ == '__main__':
    app.run(debug=True)