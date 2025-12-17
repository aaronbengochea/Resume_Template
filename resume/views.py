from django.shortcuts import render
from pathlib import Path
from .docx_parser import parse_resume_docx


def resume_view(request):
    """Render the resume page."""
    # Path to the DOCX file
    base_dir = Path(__file__).resolve().parent.parent
    docx_path = base_dir / "Aaron Bengochea - CSv26.docx"
    
    # Parse the resume
    resume_data = parse_resume_docx(str(docx_path))
    
    return render(request, 'resume/index.html', {'resume': resume_data})
