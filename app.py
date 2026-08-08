from flask import Flask, render_template, request
import random

app = Flask(__name__)


def get_random_color():
    """Generate a random hex color code."""
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))


@app.route("/", methods=["GET", "POST"])
def index():
    # Default gradient values
    color1 = "#ff7eb3"
    color2 = "#ff758c"
    direction = "to right"

    if request.method == "POST":

        # Check if the Random button was clicked
        if "random" in request.form:
            color1 = get_random_color()
            color2 = get_random_color()

            directions = [
                "to right",
                "to left",
                "to bottom",
                "to top",
                "to bottom right",
                "to bottom left",
                "to top right",
                "to top left"
            ]

            direction = random.choice(directions)

        else:
            # Get values submitted from the form
            color1 = request.form.get("color1", color1)
            color2 = request.form.get("color2", color2)
            direction = request.form.get("direction", direction)

    # Create the CSS linear-gradient string
    gradient_css = f"linear-gradient({direction}, {color1}, {color2})"

    # Render the HTML template
    return render_template(
        "index.html",
        color1=color1,
        color2=color2,
        direction=direction,
        gradient_css=gradient_css
    )


if __name__ == "__main__":
    app.run(debug=True)
