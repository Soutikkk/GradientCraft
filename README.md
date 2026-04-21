# GradientCraft 🎨

GradientCraft is a clean, modern, and easy-to-use CSS Gradient Generator built with Python and Flask. This responsive web tool allows users to easily assemble, preview, and generate CSS code for customizable linear gradients.

## ✨ Features
- **Interactive Color Selection**: Easily pick start and end colors with native color pickers.
- **Direction Controls**: Customize the angle with an intuitive dropdown.
- **Live Preview Engine**: Visually inspect the generated gradient in real time without refreshing.
- **One-Click CSS Copy**: Instantly grab the CSS linear-gradient string for your projects.
- **Dynamic Randomizer**: Click the 🎲 Random button for instantaneous design inspiration.
- **Responsive Dark Theme UI**: A gorgeous front-end using the sleek Inter font, rounded containers, and modern styling.

## 🚀 Tech Stack
- **Backend:** Python, Flask
- **Frontend:** HTML5, Vanilla CSS3, minimal JS for live preview and copy functionalities

## 📂 Project Structure
```text
GradientCraft/
│
├── static/
│   └── style.css            # Custom styling and modern dark UI layout
│
├── templates/
│   └── index.html           # Main UI template containing markup and small preview script
│
├── app.py                   # Core logic resolving routing, templating, and random gen features
├── requirements.txt         # Project dependencies
└── README.md                # Documentation instructions
```

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Soutikkk/GradientCraft.git
   cd GradientCraft
   ```

2. **Install dependencies:**
   Make sure you have Python installed. You can install the required dependencies (Flask) manually:
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Application:**
   ```bash
   python app.py
   ```
4. **View your creation:**
   Open your preferred web browser and navigate to `http://127.0.0.1:5000/`.

## 🤝 Contribution
Pull requests, design suggestions, and feedback are always welcome! Feel free to raise an issue to improve the UI or add more advanced gradient tooling (such as radial gradients, multi-stops, etc.).
