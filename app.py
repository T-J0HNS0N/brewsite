"""
Created by: Torey Johnson

Provides the web routes for the BrewSite ICT362 lab project. The application serves multiple web pages, including a /brewery page featuring three embedded images.
Development Process & Fixes

    Environment & Virtual Environment: Created and activated a Python virtual environment (venv) inside ~/brewsite. 
    Installed Flask and Jinja2 to keep project dependencies isolated from the local Python environment.
    Root .gitignore 
    Configuration: Moved the .gitignore file from inside the venv/ directory to the root of the brewsite project. Added venv/ to the ignore list to prevent Git from tracking virtual environment files.
    GitHub Authentication & 403 Permission Fix: Configured GitHub HTTPS authentication using a Personal Access Token (PAT) instead of an account password. 
    Updated the token's repository access and permissions, including 
        Contents: Read and write, for T-J0HNS0N/brewsite to resolve a 403 permission error during git push.
        Multi-Branch Git Workflow: Created and pushed the development, staging, and production branches to the remote GitHub repository (origin). Established the branch structure for tracking development, staging, and production code, including remote files and commit histories.
        Flask Routes & Jinja2 Templates: Developed Flask routes for /home and /brewery, using Jinja2 to render templates/home.html and templates/brewery.html. Integrated three images stored in the static/images/ directory to enhance the website's content and presentation.
"""

from flask import Flask, render_template

# Initialize the Flask application instance.
# Flask automatically looks for HTML templates in ./templates and static assets
# (such as my 3 images for /home) under ./static.
app = Flask(__name__)


@app.route("/")
@app.route("/home")
def home():
    """
    Render the /home page with additional BrewSite information and 3 embedded
    images located inside static/images/.
    """
    # Pass image filenames to home.html so all 3 embedded images can be
    # rendered cleanly via url_for('static', filename='images/...').
    home_images = [
        "brew1.jpeg",
        "brew2.jpeg",
        "brew3.jpeg",
    ]
    return render_template("home.html", images=home_images)


@app.route("/brewery")
@app.route("/breweries")
def brewery():
    """
    Render the /brewery (and /breweries) page displaying brewery information.
    """
    # Keep brewery details structured and easy to display inside brewery.html.
    brewery_info = {
        "name": "BrewSite Craft & Taproom",
        "specialty": "Small-batch ales, lagers, and seasonal brews",
        "notes": "Crafted with balanced malt profiles, aromatic hops, and clean fermentation.",
    }
    return render_template("brewery.html", brewery=brewery_info)


if __name__ == "__main__":
    # Run the local development server inside the active (venv) environment.
    # Remember to also commit and push changes to development, staging, and
    # production on github.com/T-J0HNS0N/brewsite 
    app.run(debug=True)