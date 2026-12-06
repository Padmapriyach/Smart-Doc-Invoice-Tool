
from flask import Flask, request, render_template_string
from pypdf import PdfReader
import re
import sqlite3
import hashlib
from io import BytesIO
from decimal import Decimal
import pytesseract
import pypdfium2 as pdfium

app = Flask(__name__)

db = sqlite3.connect("invoices.db", check_same_thread=False)
db.execute("""
CREATE TABLE IF NOT EXISTS invoices
(file_hash TEXT UNIQUE, vendor TEXT, number TEXT)
""")
db.commit()


@app.route("/")
def home():
    return """
    <h1>SmartDocs Invoice Tool</h1>
    <form action="/upload" method="POST" enctype="multipart/form-data">
        <input type="file" name="invoice" accept=".pdf" required>
        <button>Upload Invoice</button>
    </form>
    """


@app.route("/upload", methods=["POST"])
def upload():
    try:
        file = request.files.get("invoice")

        if not file or not file.filename:
            return "Please select an invoice PDF."

        content = file.read()

        if not content:
            return "The uploaded file is empty."

        pdf_hash = hashlib.sha256(content).hexdigest()

        duplicate_pdf = db.execute(
            "SELECT * FROM invoices WHERE file_hash=?",
            (pdf_hash,)
        ).fetchone()

        if duplicate_pdf:
            return "Duplicate PDF detected. Human review required."

        # Read normal PDF text and use OCR for scanned pages
        pdf = PdfReader(BytesIO(content))
        text_parts = []

        for page in pdf.pages:
            page_text = page.extract_text() or ""

            if not page_text.strip():
                page_text = ""

            text_parts.append(page_text)

        # OCR scanned pages where normal text extraction failed
        if any(not part.strip() for part in text_parts):
            document = pdfium.PdfDocument(BytesIO(content))

            for i, part in enumerate(text_parts):
                if not part.strip():
                    image = document[i].render(scale=2).to_pil()
                    text_parts[i] = pytesseract.image_to_string(image)

        text = " ".join(text_parts)
        text = re.sub(r"\s+", " ", text)

        def get(pattern):
            match = re.search(pattern, text, re.I)
            return match.group(1).strip() if match else "Not found"

        vendor = get(
            r"Seller\s*:?\s*(.+?)(?=\s+Customer|\s+Invoice No)"
        )

        number = get(
            r"Invoice No\.?\s*:?\s*([A-Z0-9/-]+)"
        )

        # Avoid accidentally reading Due Date as Invoice Date
        date = get(
            r"(?:Invoice\s+Date|(?<!Due )Date)\s*:?\s*([\d/-]+)"
        )

        due = get(
            r"Due Date\s*:?\s*([\d/-]+)"
        )

        total = get(
            r"Total Amount\s*:?\s*₹?\s*([\d,]+)"
        )

        tax = get(
            r"GST\s*\(\d+%\)\s*:?\s*₹?\s*([\d,]+)"
        )

        # Extract line items
        items = re.findall(
            r"Product\s+Quantity\s+Price\s+(.+?)\s+(\d+)\s+₹?\s*([\d,]+)",
            text,
            re.I
        )

        subtotal = sum(
            int(qty) * int(price.replace(",", ""))
            for name, qty, price in items
        )

        # Check duplicate invoice number
        duplicate = None

        if vendor != "Not found" and number != "Not found":
            duplicate = db.execute(
                "SELECT * FROM invoices WHERE vendor=? AND number=?",
                (vendor, number)
            ).fetchone()

        # Check invoice total
        valid_total = False

        try:
            valid_total = (
                Decimal(subtotal)
                + Decimal(tax.replace(",", ""))
                == Decimal(total.replace(",", ""))
            )
        except Exception:
            pass

        required = [vendor, number, date, total, tax]

        if duplicate:
            status = "Duplicate Invoice - Human Review"

        elif "Not found" in required or not items:
            status = "Missing Details - Human Review"

        elif not valid_total:
            status = "Total Mismatch - Human Review"

        else:
            status = "Safe to Approve - Pending Clerk Confirmation"

        # Save invoice details for future duplicate checks
        if not duplicate and vendor != "Not found" and number != "Not found":
            db.execute(
                "INSERT OR IGNORE INTO invoices VALUES (?, ?, ?)",
                (pdf_hash, vendor, number)
            )
            db.commit()

        return render_template_string("""
        <h1>SmartDocs Invoice Results</h1>

        <h2>{{ status }}</h2>

        <p><b>Vendor:</b> {{ vendor }}</p>
        <p><b>Invoice Number:</b> {{ number }}</p>
        <p><b>Invoice Date:</b> {{ date }}</p>
        <p><b>Due Date:</b> {{ due }}</p>

        <h3>Line Items</h3>
        <pre>{{ items }}</pre>

        <p><b>Subtotal:</b> ₹{{ subtotal }}</p>
        <p><b>GST:</b> ₹{{ tax }}</p>
        <p><b>Total:</b> ₹{{ total }}</p>
        <p><b>Total Check:</b> {{ valid_total }}</p>

        <p>Please verify the invoice before making payment.</p>

        <a href="/">Upload Another Invoice</a>
        """,
        status=status,
        vendor=vendor,
        number=number,
        date=date,
        due=due,
        items=items,
        subtotal=subtotal,
        tax=tax,
        total=total,
        valid_total=valid_total
        )

    except Exception as e:
        return f"Unable to process invoice: {e}"


if __name__ == "__main__":
    app.run(debug=False)
