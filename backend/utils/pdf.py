import os
import uuid
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as ReportLabImage
from reportlab.platypus import Table, TableStyle
from PIL import Image

# Create quotes directory if it doesn't exist
os.makedirs("quotes", exist_ok=True)

def generate_pdf_quote(prompt: str, image_path: str) -> str:
    """Generate a PDF quote with the image and prompt description
    
    Args:
        prompt: The prompt used to generate the image
        image_path: Path to the generated image
        
    Returns:
        Path to the generated PDF file
    """
    # Create a unique filename for the PDF
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    pdf_filename = f"decor_quote_{timestamp}_{uuid.uuid4().hex[:8]}.pdf"
    pdf_path = os.path.join("quotes", pdf_filename)
    
    # Create the PDF document
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Create custom styles
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Title'],
        fontSize=24,
        textColor=colors.HexColor(0x333333),
        spaceAfter=24
    )
    
    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor(0x666666),
        spaceAfter=12
    )
    
    normal_style = ParagraphStyle(
        'Normal',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor(0x333333),
        spaceAfter=12
    )
    
    # Create the content elements
    elements = []
    
    # Add title
    elements.append(Paragraph("Decor AI Studio", title_style))
    elements.append(Spacer(1, 12))
    
    # Add date
    date_str = datetime.now().strftime("%B %d, %Y")
    elements.append(Paragraph(f"Date: {date_str}", normal_style))
    elements.append(Spacer(1, 24))
    
    # Add image
    try:
        # Open the image to get its dimensions
        img = Image.open(image_path)
        img_width, img_height = img.size
        
        # Calculate the aspect ratio
        aspect_ratio = img_width / img_height
        
        # Set the width to fit the page and adjust height accordingly
        max_width = 450  # Max width for the image on the page
        width = min(img_width, max_width)
        height = width / aspect_ratio
        
        # Add the image to the PDF
        img_element = ReportLabImage(image_path, width=width, height=height)
        elements.append(img_element)
        elements.append(Spacer(1, 24))
    except Exception as e:
        elements.append(Paragraph(f"Error loading image: {str(e)}", normal_style))
        elements.append(Spacer(1, 24))
    
    # Add prompt description
    elements.append(Paragraph("Image Description", subtitle_style))
    elements.append(Paragraph(prompt, normal_style))
    elements.append(Spacer(1, 24))
    
    # Add specifications table
    elements.append(Paragraph("Image Specifications", subtitle_style))
    
    # Get image dimensions and format
    try:
        img = Image.open(image_path)
        img_width, img_height = img.size
        img_format = img.format
        
        data = [
            ["Dimension", f"{img_width} x {img_height} pixels"],
            ["Format", img_format],
            ["Created with", "Stable Diffusion v1.5"]
        ]
        
        table = Table(data, colWidths=[150, 300])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor(0xF5F5F5)),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor(0x333333)),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 12),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(0xEEEEEE)),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor(0xDDDDDD))
        ]))
        
        elements.append(table)
    except Exception as e:
        elements.append(Paragraph(f"Error creating specifications table: {str(e)}", normal_style))
    
    elements.append(Spacer(1, 36))
    
    # Add footer
    footer_text = (
        "This image was generated using AI technology by Decor AI Studio. "
        "© " + str(datetime.now().year) + " Decor AI Studio. All rights reserved."
    )
    elements.append(Paragraph(footer_text, normal_style))
    
    # Build the PDF
    doc.build(elements)
    
    return pdf_path