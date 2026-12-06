SmartDocs Invoice Tool: Padma Priya

The problem, in my words

The council accounts team receives supplier invoices in PDF format. Manually checking invoice details and identifying duplicate invoices can take time and may lead to errors.

I built a simple web application that allows a user to upload a PDF invoice, extract its text and check whether its invoice number may be a duplicate. It also identifies invoices that need human review when an invoice number cannot be found.

Questions I asked (and the answers), and questions I’d still ask

Questions I would ask the council

* Which invoice formats do you receive from suppliers?
* Which invoice details are most important to extract?
* How should duplicate invoices be identified?
* What should happen when invoice information is missing or unclear?
* Should a clerk verify the invoice before it is approved for payment?
* Do you receive scanned invoices as well as digital PDFs?

These questions would help me understand the council’s actual requirements. I would confirm the answers with the accounts team before developing a complete solution.

Assumptions I made

* The application accepts PDF invoices.
* Invoice numbers are used for basic duplicate checking.
* If an invoice number cannot be identified, the invoice should be marked for human review.
* The application displays the extracted invoice text for the user to check.
* A clerk makes the final decision about invoice approval.
* This is a basic prototype that can be improved based on user feedback.

What I built and how to run it

I built a basic web application using Python and Flask.

Features

* Upload PDF invoices through a web page.
* Extract text from PDF files using PyPDF.
* Display the extracted invoice text.
* Identify invoice numbers using Python regular expressions.
* Check whether an invoice number has already been uploaded during the current application session.
* Display one of three statuses:
    * New Invoice
    * Possible Duplicate
    * Needs Human Review

Technologies used

* Python
* Flask
* PyPDF
* HTML
* Regular Expressions

How to run the application

1. Install the required packages

pip install flask pypdf

2. Run the application

python app.py

3. Open the application in your browser

http://127.0.0.1:5000/

4. Upload a PDF invoice

Select a PDF invoice and click the upload button to view the extracted text and invoice status.

How I checked it works

I tested the application using five invoice PDF files to check PDF text extraction, invoice number identification and duplicate detection.

Test 1: Normal invoice

* Uploaded a regular PDF invoice.
* Checked whether the application extracted the invoice text.
* Result: Invoice text was extracted successfully.

Test 2: Duplicate invoice

* Uploaded an invoice and then uploaded the same invoice again.
* Checked whether the application identified the previously uploaded invoice number.
* Result: The application displayed “Possible Duplicate”.

Test 3: Invoice without an identifiable invoice number

* Uploaded an invoice without an identifiable invoice number.
* Checked how the application handled the missing information.
* Result: The application displayed “Needs Human Review”.

Test 4: Invoice with a different layout

* Uploaded a PDF invoice with a different layout.
* Checked whether the application extracted the available text.
* Result: [Add the actual result from your test.]

Test 5: Invoice with unclear or incomplete information

* Uploaded an invoice containing unclear or incomplete information.
* Checked how the application handled the available text and invoice number.
* Result: [Add the actual result from your test.]

Testing summary

The five tests helped me check the basic PDF text extraction and invoice number checking features.

Further testing and improvements are needed for scanned invoices, different supplier formats and more complex invoice details.

Known limitations

* The application currently extracts text from readable PDFs. It does not include OCR for scanned invoices.
* It displays extracted text rather than extracting every invoice field separately.
* Duplicate records are stored in memory and are cleared when the application restarts.
* It does not automatically approve or process payments.
* Human verification is still required for unclear or incomplete information.

How I used AI tools

I used AI tools to understand technical concepts, explore possible approaches and troubleshoot errors while developing the application.

I reviewed the suggestions, made changes to the code and tested the application using five invoice PDF files. I checked the application outputs to understand whether the features were working as expected.

The current application uses Python, Flask, PyPDF and regular expressions for invoice processing. It does not use an AI model to extract invoice fields.

What I’d do next with more time

* Add OCR support to read scanned PDF invoices.
* Extract important invoice details separately, such as vendor name, invoice number, invoice date and total amount.
* Improve duplicate detection using additional invoice details.
* Store invoice records in a database so they remain available after restarting the application.
* Improve the user interface and display extracted information in a structured format.
* Add more test cases using different supplier invoice formats.
* Improve file validation and error handling.
* Add a clearer human-review process before invoice approval.

Demo: [Add your 3–5 minute demo video link here]
