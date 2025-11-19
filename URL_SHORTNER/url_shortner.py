from flask import Flask, request, render_template
import pyshorteners

app = Flask(__name__)

@app.route('/')
def home():
    shortened_url = ""
    original_url = ""

    # Check if a URL was actually submitted in the form
    if 'name' in request.args:
        original_url = request.args.get('name')
        
        # Make sure the URL is not empty
        if original_url:
            try:
                s = pyshorteners.Shortener()
                shortened_url = s.tinyurl.short(original_url)
            except Exception as e:
                # Basic error handling
                shortened_url = f"Error: Could not shorten URL. ({e})"

    # Pass the variables to the template, even if they are empty
    return render_template('home.html', 
                           shortened_url=shortened_url, 
                           original_url=original_url)

if __name__ == '__main__':
    app.run(debug=True)