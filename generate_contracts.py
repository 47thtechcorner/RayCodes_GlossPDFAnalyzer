import os
from fpdf import FPDF

def create_contract(filename, title, content):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(40, 10, title)
    pdf.ln(20)
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, content)
    
    if not os.path.exists("contracts"):
        os.makedirs("contracts")
    
    output_path = os.path.join("contracts", filename)
    pdf.output(output_path)
    print(f"Created: {output_path}")

contracts = [
    {
        "filename": "service_agreement.pdf",
        "title": "Professional Services Agreement",
        "content": """This agreement is between Client X and Service Provider Y.
1. SERVICES: The provider will deliver software development services.
2. FEES: The flat fee for the project is $10,000.
3. LIABILITY: The provider's total liability for any claim shall not exceed the total fees paid ($10,000). The provider is not liable for indirect or consequential damages.
4. TERMINATION: Either party may terminate with 30 days notice."""
    },
    {
        "filename": "employment_contract.pdf",
        "title": "Employment Agreement",
        "content": """Employee Name: John Doe. Position: Senior Developer.
1. COMPENSATION: Annual salary of $120,000 plus performance bonuses.
2. CONFIDENTIALITY: The employee agrees not to disclose trade secrets.
3. NON-COMPETE: The employee shall not work for a direct competitor for 1 year after termination.
4. LIABILITY CLAUSE: The employer shall indemnify the employee against liabilities incurred during the performance of duties, provided the employee acted in good faith."""
    },
    {
        "filename": "lease_agreement.pdf",
        "title": "Commercial Lease Agreement",
        "content": """Landlord: Real Estate LTD. Tenant: Startup Inc.
1. PREMISES: Suite 101, Innovation Hub.
2. RENT: $2,500 per month payable on the 1st.
3. MAINTENANCE: The tenant is responsible for interior repairs.
4. LIABILITY: The tenant must maintain liability insurance of at least $1,000,000. The landlord is not liable for damage to tenant property due to leaks or power failures."""
    },
    {
        "filename": "nda.pdf",
        "title": "Non-Disclosure Agreement",
        "content": """Parties: Party A and Party B.
1. DEFINITION: Confidential information includes all technical and business data.
2. OBLIGATIONS: Receiving party must protect information with reasonable care.
3. EXCEPTIONS: Information in the public domain is not confidential.
4. LIABILITY: Breach of this agreement may result in liquidated damages of $50,000 per violation."""
    },
    {
        "filename": "license_agreement.pdf",
        "title": "Software License Agreement",
        "content": """Licensor: SoftCorp. Licensee: End User.
1. GRANT: Non-exclusive, non-transferable license to use the Software.
2. RESTRICTIONS: No reverse engineering or redistribution.
3. LIMITED WARRANTY: The software is provided 'as is' without warranty.
4. LIMITATION OF LIABILITY: Licensor's maximum liability for the software is limited to the price paid for the license. In no event shall SoftCorp be liable for data loss."""
    }
]

if __name__ == "__main__":
    for c in contracts:
        create_contract(c["filename"], c["title"], c["content"])
