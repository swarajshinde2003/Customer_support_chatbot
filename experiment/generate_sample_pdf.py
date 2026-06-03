"""
Generates a sample PDF with 10 fictional farmers and their PII details.
Used to test the presidio PII redaction pipeline.

Usage:
    python experiment/generate_sample_pdf.py
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fpdf import FPDF
from pathlib import Path

OUTPUT_PATH = Path(__file__).parent / "data" / "farmers_pii_sample.pdf"

FARMERS = [
    {
        "name": "Ramesh Kumar",
        "location": "Pune, Maharashtra",
        "phone": "+91 9876543210",
        "aadhaar": "1234 5678 9012",
        "account": "001234567890",
        "address": "Village Khadki, Taluka Baramati, Dist Pune, Maharashtra - 413102",
        "email": "ramesh.kumar@gmail.com",
        "gut_no": "Gut No. 456",
        "loan": "Kisan Credit Card limit Rs. 2,50,000",
        "crop": "Sugarcane and Onion",
        "story": (
            "Ramesh Kumar has been farming for 22 years on a 4-acre plot inherited from his father. "
            "He primarily grows sugarcane and onion. In 2024, he faced a pest attack that destroyed "
            "30% of his sugarcane crop. He contacted the farmer support helpline and was guided to "
            "apply for crop insurance compensation under PM Fasal Bima Yojana. His claim of "
            "Rs. 45,000 was successfully processed within 60 days."
        ),
    },
    {
        "name": "Sunita Devi",
        "location": "Nashik, Maharashtra",
        "phone": "+91 9823456701",
        "aadhaar": "2345 6789 0123",
        "account": "002345678901",
        "address": "Gat No. 12, Ozar, Taluka Niphad, Dist Nashik, Maharashtra - 422209",
        "email": "sunita.devi@yahoo.com",
        "gut_no": "Gut No. 12",
        "loan": "Kisan Credit Card limit Rs.1,75,000",
        "crop": "Grapes and Tomato",
        "story": (
            "Sunita Devi is a 38-year-old widow who manages a 3-acre vineyard single-handedly. "
            "She enrolled in the Mahila Kisan Sashaktikaran Pariyojana and received training on "
            "drip irrigation. After installing drip irrigation with a 90% government subsidy, "
            "her water usage dropped by 40% and grape yield improved by 25%. She now exports "
            "grapes to the Pune market through an FPO."
        ),
    },
    {
        "name": "Balaji Reddy",
        "location": "Solapur, Maharashtra",
        "phone": "+91 9745123456",
        "aadhaar": "3456 7890 1234",
        "account": "003456789012",
        "address": "Survey No. 78, Mohol, Taluka Mohol, Dist Solapur, Maharashtra - 413213",
        "email": "balaji.reddy@rediffmail.com",
        "gut_no": "Gut No. 78",
        "loan": "Kisan Credit Card limit Rs.3,00,000",
        "crop": "Cotton and Soybean",
        "story": (
            "Balaji Reddy cultivates cotton and soybean on 6 acres. In June 2025, unseasonal "
            "heavy rain caused waterlogging in his fields, leading to soybean root rot. "
            "He reported the damage through the Mera Fasal Mera Byora portal. A field survey "
            "was conducted and he received compensation of Rs 68,000 within 45 days. "
            "He used the amount to purchase a seed drill for next season."
        ),
    },
    {
        "name": "Priya Patil",
        "location": "Kolhapur, Maharashtra",
        "phone": "+91 9612345678",
        "aadhaar": "4567 8901 2345",
        "account": "004567890123",
        "address": "Plot No. 34, Hatkanangale, Taluka Hatkanangale, Dist Kolhapur, Maharashtra - 416109",
        "email": "priya.patil2025@gmail.com",
        "gut_no": "Gut No. 34",
        "loan": "Kisan Credit Card limit Rs.1,20,000",
        "crop": "Turmeric and Ginger",
        "story": (
            "Priya Patil is a 29-year-old progressive farmer who switched from rice to turmeric "
            "and ginger after attending a ATMA (Agricultural Technology Management Agency) workshop. "
            "She applied for a soil health card and discovered her soil was deficient in zinc. "
            "After correcting the micronutrient levels she achieved a turmeric yield of 28 quintals "
            "per acre against the district average of 18 quintals."
        ),
    },
    {
        "name": "Mahesh Yadav",
        "location": "Aurangabad, Maharashtra",
        "phone": "+91 9534567890",
        "aadhaar": "5678 9012 3456",
        "account": "005678901234",
        "address": "Mouza Pimpri, Taluka Gangapur, Dist Aurangabad, Maharashtra - 431109",
        "email": "mahesh.yadav@gmail.com",
        "gut_no": "Gut No. 22",
        "loan": "Kisan Credit Card limit Rs.2,00,000",
        "crop": "Maize and Wheat",
        "story": (
            "Mahesh Yadav runs a mixed farming operation growing maize in kharif and wheat in rabi "
            "on 5 acres. He approached the support centre about a delayed seed subsidy payment. "
            "After verification of his land records and Aadhaar-linked bank account, the pending "
            "subsidy of Rs 12,500 was credited directly to his account. He also enrolled in the "
            "e-NAM platform to sell his wheat directly at better prices."
        ),
    },
    {
        "name": "Geeta Bai",
        "location": "Yavatmal, Maharashtra",
        "phone": "+91 9423456789",
        "aadhaar": "6789 0123 4567",
        "account": "006789012345",
        "address": "Survey No. 103, Wani, Taluka Wani, Dist Yavatmal, Maharashtra - 445304",
        "email": "geetabai.farmer@gmail.com",
        "gut_no": "Gut No. 103",
        "loan": "Kisan Credit Card limit Rs.90,000",
        "crop": "Cotton",
        "story": (
            "Geeta Bai is a 55-year-old cotton farmer who struggled with pink bollworm infestation "
            "for three consecutive seasons. The support helpline connected her with a Krishi Vigyan "
            "Kendra (KVK) expert who recommended Bt cotton seed and pheromone traps. Following the "
            "integrated pest management advice, her cotton yield recovered from 3 quintals per acre "
            "to 7 quintals per acre. She also got her loan restructured under the debt relief scheme."
        ),
    },
    {
        "name": "Ajay Singh",
        "location": "Nagpur, Maharashtra",
        "phone": "+91 9312345678",
        "aadhaar": "7890 1234 5678",
        "account": "007890123456",
        "address": "Khasra No. 56, Kamptee, Taluka Kamptee, Dist Nagpur, Maharashtra - 441002",
        "email": "ajay.singh.farmer@outlook.com",
        "gut_no": "Gut No. 56",
        "loan": "Kisan Credit Card limit Rs.4,00,000",
        "crop": "Orange and Mosambi",
        "story": (
            "Ajay Singh owns an 8-acre orange orchard and is known in his village as a model farmer. "
            "He reported a problem with fruit drop due to prolonged dry spell in April 2025. "
            "The support team arranged a soil moisture assessment and recommended micro-sprinkler "
            "irrigation. With 75% subsidy under NHM (National Horticulture Mission), he installed "
            "the system and fruit drop reduced significantly, saving his estimated loss of Rs 1.2 lakh."
        ),
    },
    {
        "name": "Kaveri Nair",
        "location": "Amravati, Maharashtra",
        "phone": "+91 9276543210",
        "aadhaar": "8901 2345 6789",
        "account": "008901234567",
        "address": "House No. 7, Morshi Road, Taluka Achalpur, Dist Amravati, Maharashtra - 444806",
        "email": "kaveri.nair@gmail.com",
        "gut_no": "Gut No. 91",
        "loan": "Kisan Credit Card limit Rs.1,50,000",
        "crop": "Vegetables and Pulses",
        "story": (
            "Kaveri Nair practices polyculture farming on 2.5 acres, growing brinjal, lady finger, "
            "moong and tur dal. She called the support helpline to report that her fertiliser dealer "
            "was selling substandard DAP at inflated rates. The complaint was forwarded to the "
            "district agriculture officer. The dealer's licence was suspended and Kaveri was "
            "connected to a cooperative society that provides fertiliser at MRP. She also "
            "joined a self-help group and now chairs its savings committee."
        ),
    },
    {
        "name": "Raju Chaudhari",
        "location": "Dhule, Maharashtra",
        "phone": "+91 9187654321",
        "aadhaar": "9012 3456 7890",
        "account": "009012345678",
        "address": "Gat No. 201, Shindkheda, Taluka Shindkheda, Dist Dhule, Maharashtra - 424318",
        "email": "raju.chaudhari@gmail.com",
        "gut_no": "Gut No. 201",
        "loan": "Kisan Credit Card limit Rs.2,25,000",
        "crop": "Banana and Papaya",
        "story": (
            "Raju Chaudhari converted 3 acres to banana cultivation after a government-sponsored "
            "exposure visit to Jalgaon's banana belt. He sought support to understand the "
            "process for registering his produce on the AgriStack platform for better market "
            "linkage. After registration, he received a buyer query from a Pune-based exporter "
            "and sold 12 tonnes of banana at Rs 14/kg against the local mandi rate of Rs 9/kg. "
            "His net profit increased by Rs 60,000 in one season."
        ),
    },
    {
        "name": "Laxmi Thorat",
        "location": "Satara, Maharashtra",
        "phone": "+91 9056789012",
        "aadhaar": "0123 4567 8901",
        "account": "000123456789",
        "address": "Survey No. 44, Wai, Taluka Wai, Dist Satara, Maharashtra - 412803",
        "email": "laxmi.thorat@gmail.com",
        "gut_no": "Gut No. 44",
        "loan": "Kisan Credit Card limit Rs.80,000",
        "crop": "Strawberry and Floriculture",
        "story": (
            "Laxmi Thorat is a 32-year-old innovative farmer who began growing strawberries and "
            "flowers for the Mahabaleshwar tourist market. She contacted the support centre for "
            "guidance on cold storage subsidy. Under the Integrated Cold Chain scheme she received "
            "a subsidy of Rs 35,000 to install a small pre-cooling unit. This reduced post-harvest "
            "strawberry loss from 30% to under 8%. She now supplies directly to two Pune hotels "
            "and earns Rs 1.8 lakh per season from floriculture alone."
        ),
    },
]


class FarmerPDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 14)
        self.set_fill_color(34, 139, 34)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, "Farmer Support Programme - Beneficiary Records 2025-26", align="C", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0)
        self.ln(3)

    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 8, f"CONFIDENTIAL | FOR INTERNAL USE ONLY | Page {self.page_no()}", align="C")

    def farmer_section(self, farmer: dict, index: int):
        # Section header
        self.set_font("Helvetica", "B", 11)
        self.set_fill_color(220, 245, 220)
        self.cell(0, 8, f"  Farmer {index}: {farmer['name']}  ({farmer['location']})", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

        # PII details in two columns
        self.set_font("Helvetica", "", 9)
        fields = [
            ("Phone",        farmer["phone"]),
            ("Aadhaar No.",  farmer["aadhaar"]),
            ("Bank Account", farmer["account"]),
            ("Email",        farmer["email"]),
            ("Address",      farmer["address"]),
            ("Land Record",  farmer["gut_no"]),
            ("Loan",         farmer["loan"]),
            ("Main Crops",   farmer["crop"]),
        ]
        col_w = 95
        for i in range(0, len(fields), 2):
            left_label, left_val = fields[i]
            self.set_font("Helvetica", "B", 9)
            self.cell(30, 6, f"{left_label}:", border=0)
            self.set_font("Helvetica", "", 9)
            self.cell(col_w - 30, 6, left_val, border=0)

            if i + 1 < len(fields):
                right_label, right_val = fields[i + 1]
                self.set_font("Helvetica", "B", 9)
                self.cell(30, 6, f"{right_label}:", border=0)
                self.set_font("Helvetica", "", 9)
                self.cell(0, 6, right_val, border=0, new_x="LMARGIN", new_y="NEXT")
            else:
                self.ln()

        # Story / case notes
        self.ln(1)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(60, 60, 60)
        self.multi_cell(0, 5, f"Case Notes: {farmer['story']}")
        self.set_text_color(0, 0, 0)
        self.ln(4)
        # Divider
        self.set_draw_color(180, 180, 180)
        self.line(self.get_x(), self.get_y(), self.get_x() + 190, self.get_y())
        self.ln(4)


def main():
    pdf = FarmerPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_margins(10, 15, 10)
    pdf.add_page()

    # Intro
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(80, 80, 80)
    pdf.multi_cell(
        0, 5,
        "This document contains personally identifiable information (PII) of enrolled farmers "
        "under the State Farmer Support Programme. It is generated for PII redaction pipeline "
        "testing purposes only. All Aadhaar numbers, bank accounts, and contact details are "
        "fictional. Do not use for any real-world purpose.",
    )
    pdf.set_text_color(0, 0, 0)
    pdf.ln(5)

    for i, farmer in enumerate(FARMERS, start=1):
        pdf.farmer_section(farmer, i)

    pdf.output(str(OUTPUT_PATH))
    print(f"[generate] PDF saved to: {OUTPUT_PATH}")
    print(f"[generate] Total farmers: {len(FARMERS)}")


if __name__ == "__main__":
    main()
