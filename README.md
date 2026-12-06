# The Invoice That Almost Got Paid: Padma Priya Challa

## The problem, in my words

The council receives many supplier invoices in PDF and scanned formats. Manual data entry can cause mistakes and duplicate payments. I built a small tool to extract invoice details and highlight possible errors for human review.

## Questions I asked (and the answers), and questions I'd still ask

**Questions considered:**
- Which invoice details are needed? Vendor, invoice number, dates, line items and totals.
- How can duplicates be detected? By checking file hashes and invoice details.
- What happens when details are missing? Flag the invoice for human review.

**Questions I'd still ask:**
- Are there standard invoice formats?
- Which AI extraction service is approved?
- What supplier verification rules should be followed?

## Assumptions I made

- Invoices are uploaded as PDFs.
- Missing details and incorrect totals require human review.
- Duplicate invoices should be flagged.
- A clerk must verify information before payment.

## What I built and how to run it

I built a SmartDocs Invoice Tool using Python, Flask, PyPDF, Tesseract OCR, pypdfium2 and SQLite.

**Features:** PDF upload, text extraction, OCR support, invoice field extraction, duplicate detection and basic total validation.

**Setup:**

```bash
pip install -r requirements.txt
python app.py
```

Install Tesseract OCR separately for scanned PDF support.

Open `http://127.0.0.1:5000/` in your browser.

**Design choice:** I used regular expressions for field extraction, SHA-256 hashing for duplicate file detection and SQLite to store invoice records.

## How I checked it works

I developed and tested the application locally using Visual Studio Code on Windows.

**Verification log – five test invoices**

| Test | Invoice type | What to check |
|---|---|---|
| 1 | Normal digital PDF | Vendor, number, dates and totals |
| 2 | Duplicate PDF | Whether the repeated file is detected |
| 3 | Missing details | Whether missing fields are flagged |
| 4 | Incorrect total | Whether the total mismatch is detected |
| 5 | Scanned or unclear PDF | Whether OCR extracts the text correctly |

**What the tool got wrong:** Record any missing or incorrectly extracted fields for each invoice.

**How I checked:** Compare the extracted results with the original invoice PDF.

**Actual results:** Add the result for each test after running it. Do not mark untested cases as passed.

**Known limits:**
- Extraction depends on invoice layout.
- OCR accuracy depends on scan quality.
- Complex tax calculations may need additional validation.
- The current application uses rule-based extraction and OCR; it does not yet integrate an AI model.
- Human verification is still required.

## How I used AI tools

As a fresher, I used ChatGPT when I faced difficulties understanding the requirements, writing code and fixing errors. I asked for guidance, learnt from the suggestions and made changes to my project. I also used it to prepare the documentation. I tested the application myself using VS Code.

## What I'd do next with more time

- Integrate AI-based invoice extraction.
- Support more invoice formats.
- Improve duplicate detection and validation.
- Add confidence scores and supplier verification.
- Improve security and audit logs.

## Demo: <link to a 3–5 minute video>

Add the link to my screen recording demonstrating the working application.
