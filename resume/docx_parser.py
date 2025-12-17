"""
DOCX parser that extracts resume content with formatting (bold, italic, headings).
Converts DOCX structure into a Python dictionary suitable for Django template rendering.
"""

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.text.paragraph import Paragraph
from docx.oxml.text.paragraph import CT_P
from docx.oxml.table import CT_Tbl
from docx.table import _Cell, Table
import re


class ResumeParser:
    """Parse DOCX resume and extract structured content with formatting."""
    
    def __init__(self, docx_path):
        self.doc = Document(docx_path)
        self.content = {
            'name': '',
            'contact': [],
            'sections': []
        }
    
    def parse(self):
        """Main parsing method."""
        paragraphs = []
        
        # Collect all paragraphs from document body
        for element in self.doc.element.body:
            if isinstance(element, CT_P):
                para = Paragraph(element, self.doc)
                paragraphs.append(para)
        
        if not paragraphs:
            return self.content
        
        # First paragraph is typically the name
        self.content['name'] = paragraphs[0].text.strip()
        
        # Second paragraph is typically contact info
        if len(paragraphs) > 1:
            contact_text = paragraphs[1].text.strip()
            self.content['contact'] = self._parse_contact(contact_text)
        
        # Parse remaining sections
        current_section = None
        current_items = []
        
        for i, para in enumerate(paragraphs[2:], start=2):
            text = para.text.strip()
            
            if not text:
                continue
            
            # Check if this is a section heading (all caps or styled as heading)
            if self._is_section_header(para, text):
                # Save previous section if exists
                if current_section:
                    self.content['sections'].append({
                        'title': current_section,
                        'items': current_items
                    })
                
                current_section = text
                current_items = []
            else:
                # Parse paragraph content with formatting
                formatted_content = self._parse_paragraph_formatting(para)
                if formatted_content:
                    current_items.append(formatted_content)
        
        # Add last section
        if current_section:
            self.content['sections'].append({
                'title': current_section,
                'items': current_items
            })
        
        return self.content
    
    def _parse_contact(self, contact_text):
        """Parse contact line into separate items."""
        # Split by common delimiters
        parts = re.split(r'\s*[|•]\s*', contact_text)
        return [p.strip() for p in parts if p.strip()]
    
    def _is_section_header(self, para, text):
        """Determine if paragraph is a section header."""
        # Check if all uppercase
        if text.isupper() and len(text) > 2:
            return True
        
        # Check style
        if para.style and para.style.name.startswith('Heading'):
            return True
        
        # Check if bold and shorter text
        if para.runs and len(para.runs) > 0:
            first_run = para.runs[0]
            if first_run.bold and len(text) < 50:
                all_bold = all(r.bold or not r.text.strip() for r in para.runs)
                if all_bold:
                    return True
        
        return False
    
    def _parse_paragraph_formatting(self, para):
        """Extract paragraph text with inline formatting."""
        if not para.runs:
            return {'type': 'text', 'content': [{'text': para.text, 'bold': False, 'italic': False}]}
        
        formatted_runs = []
        for run in para.runs:
            text = run.text
            if text:  # Skip empty runs
                formatted_runs.append({
                    'text': text,
                    'bold': run.bold or False,
                    'italic': run.italic or False
                })
        
        if not formatted_runs:
            return None
        
        # Determine paragraph type based on structure
        full_text = para.text.strip()
        
        # Check if it's a bullet point using Word's list formatting
        if self._is_bullet_point(para, full_text):
            return {'type': 'bullet', 'content': formatted_runs}
        
        # Check if it looks like a job/education header (contains dates)
        if self._contains_date_pattern(full_text):
            return {'type': 'header', 'content': formatted_runs}
        
        return {'type': 'text', 'content': formatted_runs}
    
    def _is_bullet_point(self, para, text):
        """Determine if paragraph is a bullet point."""
        # Check for explicit bullet characters
        if text.startswith('•') or text.startswith('-') or text.startswith('o') or text.startswith('◦'):
            return True
        
        # Check Word's numbering/list style
        if para.style and para.style.name.startswith('List'):
            return True
        
        # Check for list formatting in paragraph properties
        pPr = para._element.pPr
        if pPr is not None:
            numPr = pPr.numPr
            if numPr is not None:
                return True
        
        # Heuristic: starts with capital letter and is descriptive (not a header)
        # Typical for project bullet points that describe accomplishments
        if (text and 
            len(text) > 40 and 
            not self._contains_date_pattern(text) and
            not text.endswith(':') and
            text[0].isupper() and
            any(word in text.lower() for word in ['developed', 'designed', 'created', 'implemented', 'performed', 'built', 'configured', 'integrated', 'automated', 'managed', 'assisted', 'conducted', 'lead', 'trained', 'analyzed'])):
            return True
        
        return False
    
    def _contains_date_pattern(self, text):
        """Check if text contains date patterns like 'May 2025' or '2016-2021'."""
        date_patterns = [
            r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}',
            r'\b\d{4}\s*[-–—]\s*\d{4}',
            r'\b\d{4}\s*[-–—]\s*(?:Present|Current)',
        ]
        for pattern in date_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True
        return False


def parse_resume_docx(docx_path):
    """Convenience function to parse a DOCX resume."""
    parser = ResumeParser(docx_path)
    return parser.parse()
