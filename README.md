SmartDocs Invoice Tool: Padma Priya

The problem, in my words

The accounts team receives many supplier invoices and manually enters invoice details. This can cause mistakes and duplicate payments.

I built a simple web application that allows users to upload PDF invoices, extract their text and check for possible duplicate invoice numbers.

Questions I asked (and the answers), and questions I’d still ask

Questions I would ask the council:

* Which invoice formats do you receive?
* Which invoice details are most important?
* How should duplicate invoices be identified?
* What should happen when invoice information is missing?
* Should a clerk verify invoices before payment approval?

These questions need confirmation from the council.

Assumptions I made

* The application currently accepts readable PDF invoices.
* Invoice numbers are used for basic duplicate checking.
* Missing or unclear information should be checked by a human.
* A clerk makes the final payment approval decision.

What I built and how to run it

I built a basic web application using Python and Flask.

Features

* Upload PDF invoices.
* Extract text from PDF files using PyPDF.
* Display the extracted invoice text.
* Identify possible duplicate invoice numbers using basic Python logic.

Technologies used

* Python
* Flask
* PyPDF
* HTML

How to run the application

Install the required packages:

pip install flask pypdf

Run the application:

python app.py

Open this address in your browser:

http://127.0.0.1:5000

How I checked it works

* Created a sample invoice PDF.
* Uploaded the PDF through the application.
* Checked whether the invoice text was extracted.
* Checked whether invoice details appeared in the extracted text.
* Further testing is needed for duplicate detection and different invoice formats.

Known limitations

* Currently supports readable PDF files only.
* Scanned image invoices are not supported yet.
* Extracted text is displayed, but all invoice fields are not yet automatically organised into separate fields.
* Duplicate records are stored temporarily in memory and are cleared when the application restarts.
* The application does not automatically approve payments.

How I used AI tools

I used ChatGPT to understand Python and Flask concepts, learn how PDF text extraction works, fix coding errors and implement basic duplicate invoice checking.

I also used AI assistance to understand the project requirements and test the application during development.

What I’d do next with more time

* Learn and implement OCR to read scanned invoices and images.
* Improve invoice detail extraction.
* Add database storage for invoice records.
* Improve duplicate invoice detection.
* Add total amount validation.
* Add a human verification and approval process.

Demo: To be added
