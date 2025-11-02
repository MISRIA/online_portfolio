# Online Portfolio Generator

A simple Python-based project that automatically creates a personal portfolio webpage. It collects user details such as name, skills, projects, and contact information and inserts them into a predefined HTML template. **Now available as both a web application and a console-based tool!**

## Features

- ✨ **Easy to Use**: Both web-based interface and console input options
- 🎨 **Beautiful Design**: Modern, responsive design with gradient styling
- 📱 **Mobile Friendly**: Responsive layout that works on all devices
- 🌐 **Web Application**: User-friendly web interface for creating portfolios
- 📝 **Flexible**: Add multiple skills, projects, and social links
- 💾 **Download**: Download your generated portfolio as an HTML file

## Requirements

- Python 3.6 or higher
- Flask 3.0.0 (for web application version)

## Installation

1. **Clone or download this repository**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Option 1: Web Application (Recommended) 🌐

1. **Start the Flask web server:**
   ```bash
   python app.py
   ```

2. **Open your web browser and navigate to:**
   ```
   http://localhost:5000
   ```

3. **Fill out the form:**
   - Enter your personal information (name, title, bio)
   - Add your skills (one per line)
   - Add multiple projects with descriptions and links
   - Enter contact information and social media links

4. **Generate and preview:**
   - Click "Generate Portfolio" to see a live preview
   - Click "Download Portfolio" to save the HTML file

### Option 2: Console Application 💻

1. **Run the Python script:**
   ```bash
   python portfolio_generator.py
   ```

2. **Follow the prompts:**
   - Enter your full name
   - Enter your professional title
   - Write a short bio
   - Add your skills (one per line, press Enter twice when done)
   - Add your projects (name, description, and optional link)
   - Enter contact information (email, phone, location)
   - Add social media links (GitHub, LinkedIn, Twitter, Website - all optional)

3. **Open the generated file:**
   - The script will generate `portfolio.html` in the same directory
   - Double-click the file or open it in any web browser to view your portfolio

## Example

```
Enter your full name: John Doe
Enter your professional title: Software Developer
Enter a short bio: Passionate developer with 5 years of experience...

--- Skills Section ---
Skill: Python
Skill: JavaScript
Skill: (press Enter twice when done)

--- Projects Section ---
Project 1:
  Project name: E-Commerce Website
  Project description: A full-stack e-commerce platform
  Project link/URL (optional): https://example.com

... (continue adding projects or press Enter to finish)

--- Contact Information ---
Enter your email: john.doe@example.com
...
```

## Output

The script generates a beautifully styled HTML file (`portfolio.html`) with:
- Header section with your name, title, and bio
- Skills section with styled badges
- Projects section with card layout
- Contact information section
- Social media links (if provided)

## Customization

You can customize the design by editing the CSS styles within the `generate_html_template()` function in `portfolio_generator.py`. The template uses:
- Modern gradient colors (purple/blue theme)
- Responsive grid layouts
- Smooth hover effects
- Professional typography

## Project Structure

```
portfolio/
│
├── app.py                    # Flask web application
├── portfolio_generator.py    # Console-based Python script
├── requirements.txt          # Python dependencies
├── templates/
│   ├── form.html            # Web form for input
│   └── preview.html         # Preview page for generated portfolio
├── portfolio.html           # Generated HTML file (created after running)
└── README.md                # This file
```

## Tips

- Fill in as much information as possible for a complete portfolio
- Add project links to showcase your work
- Include relevant social media profiles
- Review the generated HTML file and adjust the Python script if you want to customize the design further

## License

This project is open source and available for personal and educational use.

## Contributing

Feel free to fork this project and customize it to your needs!

