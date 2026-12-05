from flask import Flask, request
from pypdf import PdfReader
app = Flask(__name__)
upload_invoices = set()

@app.route("/")
def home():
    return """
    <h1>SmartDocs Invoice Tool</h1>
    <p>Upload your invoice below.</p>

    <form action="/upload" method="POST" enctype="multipart/form-data">
        <input type="file" name="invoice" accept=".pdf,.png,.jpg,.jpeg" required>
        <button type="submit">Upload Invoice</button>
    </form>
    """

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["invoice"]
    pdf = PdfReader(file)
    text = ""

    for page in pdf.pages:
        text += page.extract_text() or ""
        import re
        match = re.search(r"Invoice No\s*:?\s*(\w+)", text)
        if match:
            invoice_number = match.group(1)
        else:
            invoice_number = None

        if invoice_number in uploaded_invoices:
            status = "Possible Duplicate"
        else:
            uploaded_invoices.add(invoice_number)
            status = "New Invoice"
        return """
        <h1> uploaded </h1>
        <h2>invoice status: {status}</h2>
                """
    return f"""
          <h1>Invoice Uploaded!</h1>
          <h2>Extracted Invoice Text:</h2>
          <pre>{text}</pre>
          <a href="/">Upload another invoice</a>
"""

if __name__ == "__main__":
    app.run(debug=True)