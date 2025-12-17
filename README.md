# Django Resume to HTML

A Django web application that converts Aaron Bengochea's resume from DOCX format to a beautiful, print-ready HTML representation with preserved formatting (bold, italics, spacing).

## Features

- **DOCX Parsing**: Automatically extracts content and formatting from the source DOCX file
- **Semantic HTML**: Clean, accessible markup with proper heading hierarchy
- **PDF-like Styling**: Typography and layout closely match the original PDF
- **Print-Ready**: Optimized CSS for high-quality print/PDF export
- **Responsive**: Mobile-friendly design that maintains readability

## Tech Stack

- **Backend**: Django 6.0
- **Parser**: python-docx for DOCX format parsing
- **Styling**: Custom CSS with IBM Plex Sans font
- **Deployment**: Gunicorn + WhiteNoise for static files

## Local Development

### Prerequisites

- Python 3.13+ 
- pip

### Setup

1. **Clone the repository** (or use the existing directory):
   ```bash
   cd /Users/aaronbengo/Documents/github/cv2html
   ```

2. **Create and activate virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

5. **Open your browser** to `http://localhost:8000`

### Generate PDF

1. Open the resume in your browser
2. Press `Cmd+P` (macOS) or `Ctrl+P` (Windows/Linux)
3. Select "Save as PDF" as the destination
4. Adjust margins to "None" or "Minimum" for best results

## Deployment

### Deploy to Render

1. **Create a new Web Service** on [Render](https://render.com)
2. **Connect your GitHub repository**
3. **Configure the service**:
   - **Build Command**: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
   - **Start Command**: `gunicorn resume_site.wsgi:application`
   - **Environment Variables**:
     - `SECRET_KEY`: (generate a secure random key)
     - `DEBUG`: `False`

### Deploy to Fly.io

1. **Install Fly CLI**: `brew install flyctl` (macOS)
2. **Login**: `fly auth login`
3. **Create app**: `fly launch` (follow prompts)
4. **Deploy**: `fly deploy`

### Deploy to Railway

1. **Create a new project** on [Railway](https://railway.app)
2. **Connect your GitHub repository**
3. Railway will auto-detect Django and deploy
4. **Set environment variables**:
   - `SECRET_KEY`: (generate a secure random key)
   - `DEBUG`: `False`

## Project Structure

```
cv2html/
├── resume_site/          # Django project settings
│   ├── settings.py       # Configuration
│   ├── urls.py           # Root URL routing
│   └── wsgi.py           # WSGI entry point
├── resume/               # Resume app
│   ├── docx_parser.py    # DOCX parsing logic
│   ├── views.py          # View functions
│   ├── urls.py           # App URL routing
│   └── templates/
│       └── resume/
│           └── index.html # Resume template
├── static/
│   └── css/
│       └── resume.css    # Styling
├── Aaron Bengochea - CSv26.docx  # Source resume
├── requirements.txt      # Python dependencies
├── Procfile             # For deployment
└── runtime.txt          # Python version
```

## Customization

### Updating the Resume

1. Edit `Aaron Bengochea - CSv26.docx`
2. Refresh the browser page to see changes
3. The parser automatically detects:
   - Bold and italic text
   - Section headings (uppercase text)
   - Bullet points
   - Job/education headers (contains dates)

### Styling

Edit [static/css/resume.css](static/css/resume.css) to customize:
- Fonts and sizes
- Colors and spacing
- Print layout
- Responsive breakpoints

## License

Personal project - All rights reserved.
