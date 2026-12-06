# The Invoice That Almost Got Paid: Padma Priya Challa

## The problem, in my words

The city council's accounts team receives many supplier invoices every week in PDF format. Manually entering invoice details can lead to mistakes, missing information and duplicate payments.

I built a small web application called **SmartDocs Invoice Tool** to help clerks extract important invoice information and identify possible problems before processing payments.

The application extracts vendor details, invoice numbers, invoice dates, due dates, line items, GST and invoice totals. It also checks for duplicate invoices and compares the calculated amount with the invoice total.

The aim is to reduce manual data entry and help clerks identify invoices that require further verification.

## Questions I asked (and the answers), and questions I'd still ask

### Questions I would ask the council

1. What invoice formats do suppliers normally submit?
2. Are invoices mostly digital PDFs or scanned documents?
3. Which invoice fields are mandatory before an invoice can be processed?
4. How should duplicate invoices be identified?
5. Should invoices with missing information automatically go for human review?
6. Are there any specific security or data privacy requirements?
7. Who has the final authority to approve an invoice?

### Answers and information available

The challenge explains that the council receives PDF invoices and scans, that manual data entry causes mistakes, and that duplicate payments are a concern.

However, it does not specify exact invoice formats, approval rules or security requirements.

### Questions I would still ask

I would clarify the accepted invoice formats, supported currencies, tax rules, duplicate detection requirements and the council's approval process before using the tool in a real payment workflow.

## Assumptions I made

1. The application accepts PDF invoices.
2. Invoices contain identifiable fields such as vendor name, invoice number, dates and totals.
3. Different invoices may have different layouts.
4. Duplicate invoices should be flagged for human review.
5. Missing information or incorrect totals should not be treated as safe.
6. A clerk must verify the extracted information before payment.
7. OCR can help read scanned PDF documents, but extracted information may still contain errors.
8. The current version uses rule-based extraction and OCR rather than a dedicated AI extraction model.

## What I built and how to run it

### Technologies used

- Python
- Flask
- PyPDF
- SQLite
- Regular Expressions
- Pytesseract
- Pypdfium2
- Tesseract OCR

### Features implemented

- PDF invoice upload.
- Vendor name extraction.
- Invoice number extraction.
- Invoice date and due date extraction.
- Line-item extraction for supported invoice layouts.
- Subtotal calculation.
- GST and total extraction.
- Invoice total validation.
- Duplicate PDF detection using SHA-256 hashing.
- Duplicate invoice number checking using SQLite.
- Human review status for missing details, duplicate invoices and total mismatches.
- OCR support for scanned PDF pages.

### How to run the application

**Step 1: Install the required Python packages**

```bash
pip install flask pypdf pytesseract pypdfium2
```

**Step 2: Install Tesseract OCR**

Install the Tesseract OCR application separately and ensure it is available in the system PATH.

**Step 3: Run the application**

Save the Python code as `app.py` and run:

```bash
python app.py
```

**Step 4: Open the application**

Visit:

```text
http://127.0.0.1:5000
```

Upload a PDF invoice to view the extracted information and validation results.

### Design choices

I used Flask because it provides a simple way to create a small web application.

SQLite stores invoice information for basic duplicate checking. SHA-256 hashing helps identify identical PDF files.

PyPDF extracts text from digital PDFs, while Tesseract OCR is used for scanned pages where normal text extraction does not work.

Regular expressions are used to identify invoice fields and line items in supported layouts.

### Known limitations

- The current version uses rule-based extraction rather than an AI extraction model.
- OCR results may contain mistakes and require verification.
- Different invoice layouts may not be recognised correctly.
- Line-item extraction currently supports a limited format.
- Complex tax calculations, discounts and additional charges are not fully supported.
- The application does not automatically approve or pay invoices.
- A clerk must verify invoice details before payment.

## How I checked it works

I tested the application using more than five invoice PDFs, including different invoice layouts.

I checked the following:

- Whether the PDF uploaded successfully.
- Whether the vendor and invoice number were extracted.
- Whether invoice dates and due dates were identified.
- Whether line items were displayed.
- Whether subtotal, GST and total were calculated.
- Whether duplicate invoices were detected.
- Whether missing information and total mismatches were flagged.
- Whether scanned PDFs could be processed using OCR.

### Verification log

I recorded the results of my tests separately, including extraction errors and cases requiring manual verification.

| Test | Invoice type | What I checked |
|---|---|---|
| 1 | Digital PDF | Field extraction |
| 2 | Different PDF layout | Date and line-item extraction |
| 3 | Additional invoice | Total calculation |
| 4 | Duplicate invoice | Duplicate detection |
| 5 | Scanned PDF | OCR extraction |
| 6 | Additional test invoice | Missing details and validation |

The actual results and any errors observed should be recorded in the verification notes.

## How I used AI tools

I used ChatGPT as a coding assistant to help understand the requirements, develop the Flask application, review the code and troubleshoot implementation issues.

I reviewed and tested the generated code before using it.

The current application does not use an external AI API or an AI model for invoice extraction. It uses regular expressions, PDF text extraction and OCR.

## What I'd do next with more time

- Integrate an AI-based invoice extraction model.
- Improve support for different invoice layouts.
- Improve OCR accuracy for low-quality scanned documents.
- Add confidence scores for extracted fields.
- Improve duplicate detection using vendor, invoice number and invoice amount.
- Add a clearer clerk review and confirmation workflow.
- Improve security and validation for real-world use.
- Deploy the application using a suitable free hosting service.

## Demo: <link to a 3–5 minute video>

[Add your GitHub repository link here]

[Add your 3–5 minute demo video link here]
