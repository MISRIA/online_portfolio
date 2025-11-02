from flask import Flask, render_template, request, send_file, session
from portfolio_generator import generate_html_template
from datetime import datetime
import os
import io

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Secret key for sessions


@app.route('/')
def index():
    """Render the main form page."""
    return render_template('form.html')


@app.route('/generate', methods=['POST'])
def generate_portfolio():
    """Generate portfolio from form data."""
    try:
        # Collect form data
        data = {
            'name': request.form.get('name', '').strip(),
            'title': request.form.get('title', '').strip(),
            'bio': request.form.get('bio', '').strip(),
            'skills': [s.strip() for s in request.form.get('skills', '').split('\n') if s.strip()],
            'projects': [],
            'email': request.form.get('email', '').strip(),
            'phone': request.form.get('phone', '').strip(),
            'location': request.form.get('location', '').strip(),
            'github': request.form.get('github', '').strip(),
            'linkedin': request.form.get('linkedin', '').strip(),
            'twitter': request.form.get('twitter', '').strip(),
            'website': request.form.get('website', '').strip()
        }
        
        # Collect projects
        project_names = request.form.getlist('project_name[]')
        project_descs = request.form.getlist('project_desc[]')
        project_links = request.form.getlist('project_link[]')
        
        for name, desc, link in zip(project_names, project_descs, project_links):
            if name.strip():
                data['projects'].append({
                    'name': name.strip(),
                    'description': desc.strip(),
                    'link': link.strip()
                })
        
        # Validate required fields
        if not data['name']:
            return render_template('form.html', error="Name is required!", data=request.form)
        
        # Generate HTML
        html_content = generate_html_template(data)
        
        # Store in session for preview/download
        session['portfolio_html'] = html_content
        session['portfolio_name'] = data['name']
        
        return render_template('preview.html', html_content=html_content, name=data['name'])
    
    except Exception as e:
        return render_template('form.html', error=f"An error occurred: {str(e)}", data=request.form)


@app.route('/download')
def download():
    """Download the generated portfolio HTML file."""
    if 'portfolio_html' in session:
        html_content = session['portfolio_html']
        filename = session.get('portfolio_name', 'portfolio').replace(' ', '_') + '.html'
        
        # Create a file-like object in memory
        mem = io.BytesIO()
        mem.write(html_content.encode('utf-8'))
        mem.seek(0)
        
        return send_file(
            mem,
            mimetype='text/html',
            as_attachment=True,
            download_name=filename
        )
    else:
        return render_template('form.html', error="No portfolio to download. Please generate one first.")


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

