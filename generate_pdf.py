from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT

def create_questionnaire_pdf(filename):
    doc = SimpleDocTemplate(filename, pagesize=letter,
                            rightMargin=50, leftMargin=50,
                            topMargin=50, bottomMargin=30)
    Story = []
    
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='Question', parent=styles['Normal'], fontSize=11, leading=14, spaceAfter=4))
    styles.add(ParagraphStyle(name='Option', parent=styles['Normal'], fontSize=10, leading=12, leftIndent=15))
    
    # Title
    title = "Website Requirements Questionnaire: Tax Consultant"
    Story.append(Paragraph(title, styles["Title"]))
    Story.append(Spacer(1, 12))
    
    intro_text = """
    Please complete this form to the best of your ability. Your responses will guide the design and technical development of your new website.
    """
    Story.append(Paragraph(intro_text, styles["Italic"]))
    Story.append(Spacer(1, 18))

    # Helper: Checkbox character
    CHECKBOX = "<b>[   ]</b>" 

    def add_question(data):
        # q_text
        q_text = f"<b>{data['id']}. {data['title']}</b>"
        if 'desc' in data:
            q_text += f"<br/><font size=9 color=grey><i>({data['desc']})</i></font>"
        
        Story.append(Paragraph(q_text, styles["Question"]))
        
        # Check if it has options (Checkboxes)
        if 'options' in data:
            for opt in data['options']:
                Story.append(Paragraph(f"{CHECKBOX} {opt}", styles["Option"]))
                Story.append(Spacer(1, 3))
            
            # If specifically asked for "Other" line in options
            if data.get('has_other', False):
                Story.append(Paragraph(f"{CHECKBOX} Other: _________________________________", styles["Option"]))
        
        # Add writing space?
        # If 'lines' is specified, add that many lines. Default is 0 for checkbox only, or 2 for text.
        num_lines = data.get('lines', 0)
        if num_lines > 0:
            line_str = "_" * 90
            for _ in range(num_lines):
                Story.append(Paragraph(line_str, styles["Normal"]))
                Story.append(Spacer(1, 4))
        
        Story.append(Spacer(1, 12))

    def add_section_header(title):
        Story.append(Paragraph(title, styles["Heading2"]))
        Story.append(Spacer(1, 6))
        # Horizontal rule
        Story.append(Paragraph("_" * 65, styles["Normal"])) 
        Story.append(Spacer(1, 12))

    # --- CONTENT DEFINITION ---

    # SECTION 1
    add_section_header("1. Client Profile & Brand Vision")
    
    q_data = [
        {
            "id": "1.1",
            "title": "Bio & Qualifications",
            "desc": "Detail your background, degrees (CA, CPA), and experience.",
            "lines": 3
        },
        {
            "id": "1.2",
            "title": "Target Audience",
            "desc": "Who are you trying to attract?",
            "options": [
                "Salaried Individuals (ITR)",
                "Small Business Owners / SMEs",
                "Corporate Clients",
                "NRIs / Expats",
                "Startups (Incorporation, etc.)"
            ],
            "has_other": True,
            "lines": 1
        },
        {
            "id": "1.3",
            "title": "Core Brand Message", 
            "desc": "What feeling should the site convey?",
            "options": [
                "Trustworthy & Traditional",
                "Modern & Tech-Savvy",
                "Corporate & Professional",
                "Friendly & Approachable"
            ],
            "lines": 1
        }
    ]
    for q in q_data: add_question(q)

    # SECTION 2
    add_section_header("2. Services & Products (E-commerce)")
    
    q_data_2 = [
        {
            "id": "2.1",
            "title": "Services to be Sold Online",
            "options": [
                "ITR Filing",
                "GST Registration / Filing",
                "Company Incorporation (Pvt Ltd, LLP)",
                "Tax Consultation Calls",
                "Accounting / Bookkeeping",
                "Trademark / IP Services"
            ],
            "has_other": True,
            "lines": 1
        },
        {
            "id": "2.2",
            "title": "Pricing Model",
            "options": [
                "Fixed Price (e.g., ₹1500 for ITR)",
                "Tiered Packages (Basic, Standard, Premium)",
                "Hybrid (Fixed for some, 'Get Quote' for complex work)"
            ],
            "lines": 1
        },
        {
            "id": "2.3",
            "title": "Customer Deliverables",
            "desc": "What does the user get after payment?",
            "options": [
                "Auto-generated PDF Report",
                "Receipt + Manual Filing Confirmation",
                "Scheduled Video/Audio Call"
            ],
            "lines": 1
        },
        {
            "id": "2.4",
            "title": "Documentation",
            "desc": "List key documents users usually need to upload.",
            "lines": 2
        }
    ]
    for q in q_data_2: add_question(q)

    Story.append(PageBreak())

    # SECTION 3
    add_section_header("3. Website Features")
    
    q_data_3 = [
        {
            "id": "3.1",
            "title": "User Account Features",
            "options": [
                "Client Dashboard (View status, history)",
                "Document Locker (Upload/Download safe)",
                "No Accounts (Guest checkout only)"
            ],
            "lines": 0
        },
        {
            "id": "3.2",
            "title": "Payment Gateway Preference",
            "options": [
                "Razorpay",
                "PhonePe",
                "Paytm",
                "Stripe (International)",
                "Direct Bank Transfer / UPI QR"
            ],
            "lines": 0
        },
        {
            "id": "3.3",
            "title": "Language & Localization",
            "options": [
                "English Only",
                "Bilingual (English + Hindi)",
                "Multi-lingual (Pan-India Regional)"
            ],
            "lines": 0
        },
        {
            "id": "3.4",
            "title": "Engagement Tools",
            "options": [
                "WhatsApp Chat Button",
                "Live Chat System",
                "Blog / News Section",
                "Newsletter Signup",
                "Appointment Booking System"
            ],
            "lines": 0
        },
        {
            "id": "3.5",
            "title": "Pages / Sitemap Structure",
            "desc": "Which pages do you need?",
            "options": [
                "Home / Index Page",
                "About Us / Profile",
                "Services Listing Page",
                "Contact Us",
                "Blog / Knowledge Base",
                "Testimonials / Reviews",
                "FAQ Section",
                "Legal (Privacy Policy, Terms)",
                "Careers / Team"
            ],
            "has_other": True,
            "lines": 1
        }
    ]
    for q in q_data_3: add_question(q)

    # SECTION 4
    add_section_header("4. Design & Aesthetics")
    
    q_data_4 = [
        {
            "id": "4.1",
            "title": "Visual Style Preference",
            "options": [
                "Minimalist (Clean, lots of white space)",
                "Corporate (Blue/Grey, structured)",
                "Vibrant (Bold colors, modern)",
                "Luxury (Gold/Black, premium feel)"
            ],
            "lines": 0
        },
        {
            "id": "4.2",
            "title": "Preferred Colors",
            "desc": "Do you have specific brand colors? If not, list preferences.",
            "lines": 1
        },
        {
            "id": "4.3",
            "title": "Reference Websites",
            "desc": "List 2-3 websites you like.",
            "lines": 2
        }
    ]
    for q in q_data_4: add_question(q)

    # SECTION 5
    add_section_header("5. Technical Details")
    
    q_data_5 = [
        {
            "id": "5.1",
            "title": "Domain Name",
            "desc": "Do you own one? What is the preferred name?",
            "lines": 1
        },
        {
            "id": "5.2",
            "title": "Hosting Preferences",
            "desc": "Critical for e-commerce performance.",
            "options": [
                "Shared Hosting (Budget-friendly, lower traffic)",
                "Cloud VPS (AWS/DigitalOcean - Faster, Scalable)",
                "Managed Hosting (GoDaddy/Hostinger)",
                "I don't know, please recommend"
            ],
            "lines": 1
        },
        {
            "id": "5.3",
            "title": "Launch Timeline",
            "options": [
                "Urgent (Within 2 weeks)",
                "Standard (1 Month)",
                "Flexible"
            ],
            "lines": 0
        }
    ]
    for q in q_data_5: add_question(q)


    doc.build(Story)

if __name__ == "__main__":
    pdf_filename = "Tax_Consultant_Website_Questionnaire.pdf"
    create_questionnaire_pdf(pdf_filename)
