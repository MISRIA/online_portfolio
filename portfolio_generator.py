#!/usr/bin/env python3
"""
Online Portfolio Generator
A simple Python-based tool that generates a personal portfolio webpage
from user input.
"""

import os
from datetime import datetime


def get_user_input():
    """Collect user information for the portfolio."""
    print("\n" + "="*60)
    print("  ONLINE PORTFOLIO GENERATOR")
    print("="*60 + "\n")
    
    # Basic Information
    name = input("Enter your full name: ").strip()
    title = input("Enter your professional title (e.g., Software Developer): ").strip()
    bio = input("Enter a short bio about yourself: ").strip()
    
    # Skills
    print("\n--- Skills Section ---")
    print("Enter your skills (one per line, press Enter twice when done):")
    skills = []
    while True:
        skill = input("Skill: ").strip()
        if not skill:
            break
        skills.append(skill)
    
    # Projects
    print("\n--- Projects Section ---")
    projects = []
    while True:
        print(f"\nProject {len(projects) + 1}:")
        project_name = input("  Project name (or press Enter to finish): ").strip()
        if not project_name:
            break
        
        project_desc = input("  Project description: ").strip()
        project_link = input("  Project link/URL (optional): ").strip()
        
        projects.append({
            'name': project_name,
            'description': project_desc,
            'link': project_link
        })
    
    # Contact Information
    print("\n--- Contact Information ---")
    email = input("Enter your email: ").strip()
    phone = input("Enter your phone number (optional): ").strip()
    location = input("Enter your location (optional): ").strip()
    
    # Social Links (optional)
    print("\n--- Social Media Links (Optional) ---")
    github = input("GitHub URL (optional): ").strip()
    linkedin = input("LinkedIn URL (optional): ").strip()
    twitter = input("Twitter/X URL (optional): ").strip()
    website = input("Personal website URL (optional): ").strip()
    
    return {
        'name': name,
        'title': title,
        'bio': bio,
        'skills': skills,
        'projects': projects,
        'email': email,
        'phone': phone,
        'location': location,
        'github': github,
        'linkedin': linkedin,
        'twitter': twitter,
        'website': website
    }


def generate_html_template(data):
    """Generate HTML portfolio from template."""
    
    # Generate skills HTML
    skills_html = ""
    if data['skills']:
        skills_html = '<ul class="skills-list">'
        for skill in data['skills']:
            skills_html += f'<li>{skill}</li>'
        skills_html += '</ul>'
    
    # Generate projects HTML
    projects_html = ""
    if data['projects']:
        for project in data['projects']:
            project_link_html = ""
            if project['link']:
                project_link_html = f'<a href="{project["link"]}" target="_blank" class="project-link">View Project →</a>'
            
            projects_html += f'''
            <div class="project-card">
                <h3>{project['name']}</h3>
                <p>{project['description']}</p>
                {project_link_html}
            </div>
            '''
    
    # Generate social links HTML
    social_html = ""
    if data['github']:
        social_html += f'<a href="{data["github"]}" target="_blank" class="social-link">GitHub</a>'
    if data['linkedin']:
        social_html += f'<a href="{data["linkedin"]}" target="_blank" class="social-link">LinkedIn</a>'
    if data['twitter']:
        social_html += f'<a href="{data["twitter"]}" target="_blank" class="social-link">Twitter</a>'
    if data['website']:
        social_html += f'<a href="{data["website"]}" target="_blank" class="social-link">Website</a>'
    
    # Generate contact info HTML
    contact_html = ""
    if data['email']:
        contact_html += f'<p><strong>Email:</strong> <a href="mailto:{data["email"]}">{data["email"]}</a></p>'
    if data['phone']:
        contact_html += f'<p><strong>Phone:</strong> {data["phone"]}</p>'
    if data['location']:
        contact_html += f'<p><strong>Location:</strong> {data["location"]}</p>'
    
    html_template = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{data['name']} - Portfolio</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }}

        header {{
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            margin-bottom: 30px;
            text-align: center;
        }}

        header h1 {{
            color: #667eea;
            font-size: 2.5em;
            margin-bottom: 10px;
        }}

        header .title {{
            color: #764ba2;
            font-size: 1.3em;
            margin-bottom: 20px;
            font-weight: 300;
        }}

        header .bio {{
            color: #666;
            font-size: 1.1em;
            max-width: 800px;
            margin: 0 auto;
            line-height: 1.8;
        }}

        section {{
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }}

        section h2 {{
            color: #667eea;
            font-size: 2em;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #764ba2;
        }}

        .skills-list {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            list-style: none;
            padding: 0;
        }}

        .skills-list li {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 10px 20px;
            border-radius: 25px;
            font-weight: 500;
            box-shadow: 0 3px 10px rgba(102, 126, 234, 0.3);
            transition: transform 0.3s ease;
        }}

        .skills-list li:hover {{
            transform: translateY(-3px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }}

        .projects-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }}

        .project-card {{
            background: #f8f9fa;
            padding: 25px;
            border-radius: 10px;
            border-left: 4px solid #667eea;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }}

        .project-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}

        .project-card h3 {{
            color: #667eea;
            margin-bottom: 10px;
            font-size: 1.5em;
        }}

        .project-card p {{
            color: #666;
            margin-bottom: 15px;
            line-height: 1.6;
        }}

        .project-link {{
            display: inline-block;
            color: #764ba2;
            text-decoration: none;
            font-weight: 600;
            transition: color 0.3s ease;
        }}

        .project-link:hover {{
            color: #667eea;
        }}

        .contact-info {{
            font-size: 1.1em;
        }}

        .contact-info p {{
            margin-bottom: 15px;
            color: #666;
        }}

        .contact-info a {{
            color: #667eea;
            text-decoration: none;
            transition: color 0.3s ease;
        }}

        .contact-info a:hover {{
            color: #764ba2;
            text-decoration: underline;
        }}

        .social-links {{
            display: flex;
            flex-wrap: wrap;
            gap: 15px;
            margin-top: 20px;
        }}

        .social-link {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 12px 25px;
            border-radius: 25px;
            text-decoration: none;
            font-weight: 600;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            box-shadow: 0 3px 10px rgba(102, 126, 234, 0.3);
        }}

        .social-link:hover {{
            transform: translateY(-3px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }}

        footer {{
            text-align: center;
            color: white;
            padding: 20px;
            margin-top: 30px;
        }}

        @media (max-width: 768px) {{
            header h1 {{
                font-size: 2em;
            }}

            section {{
                padding: 20px;
            }}

            .projects-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>{data['name']}</h1>
            <div class="title">{data['title']}</div>
            <div class="bio">{data['bio']}</div>
        </header>

        {f'<section><h2>Skills</h2>{skills_html}</section>' if data['skills'] else ''}

        {f'<section><h2>Projects</h2><div class="projects-grid">{projects_html}</div></section>' if data['projects'] else ''}

        <section>
            <h2>Contact</h2>
            <div class="contact-info">
                {contact_html if contact_html else '<p>Contact information not provided.</p>'}
            </div>
            {f'<div class="social-links">{social_html}</div>' if social_html else ''}
        </section>
    </div>

    <footer>
        <p>Portfolio generated on {datetime.now().strftime("%B %d, %Y")}</p>
    </footer>
</body>
</html>'''
    
    return html_template


def save_portfolio(html_content, filename="portfolio.html"):
    """Save the generated HTML to a file."""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        return True
    except Exception as e:
        print(f"\nError saving file: {e}")
        return False


def main():
    """Main function to run the portfolio generator."""
    try:
        # Collect user input
        user_data = get_user_input()
        
        # Validate required fields
        if not user_data['name']:
            print("\nError: Name is required!")
            return
        
        # Generate HTML
        print("\n" + "="*60)
        print("Generating your portfolio...")
        print("="*60 + "\n")
        
        html_content = generate_html_template(user_data)
        
        # Save to file
        filename = "portfolio.html"
        if save_portfolio(html_content, filename):
            print(f"✓ Success! Your portfolio has been generated!")
            print(f"✓ File saved as: {filename}")
            print(f"\nOpen '{filename}' in your web browser to view your portfolio.")
        else:
            print("✗ Failed to save portfolio file.")
    
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")


if __name__ == "__main__":
    main()

