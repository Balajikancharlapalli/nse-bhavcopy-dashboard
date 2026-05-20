This project is a Django REST Framework based NSE Bhavcopy Dashboard application that automatically downloads the last 7 days NSE equity bhavcopy ZIP files, extracts and stores stock market data into a database, and provides APIs to view the records with filtering and pagination support. The project also includes a frontend dashboard where users can search stock symbols, filter records between dates, and view NSE stock data in a user-friendly interface.

# Features

- Download NSE Bhavcopy ZIP files
- Extract CSV data
- Store stock data in SQLite database
- Upsert logic using update_or_create
- REST APIs using Django REST Framework
- Pagination support
- Filter by symbol
- Filter by date
- Filter between two dates
- Dashboard UI with HTML/CSS/JavaScript

 # Set-Up Instructions

 - Open Project Folder : Cd Trying_project
 - Create a Virtual Environment : python -m venv venv
 - Activate Virtual Environment : venv\Scripts\activate
 - Install Dependencies : pip install -r requirements.txt
 - Run Database Migrations : python manage.py migrate
 - Start Django Server : python manage.py runserver
   Now the Server is Run at : http://127.0.0.1:8000/

***How to Trigger the Ingestion API***

The ingestion API downloads NSE Bhavcopy ZIP files for the last 7 days, extracts CSV data, and stores records into the database.
API Endpoint is : POST /api/bhavcopy/ingest/

After Server is run Browser this url its downloads the Bhavcopy data : http://127.0.0.1:8000/api/bhavcopy/ingest/

***How to Call the Listing API***
The listing API returns stored Bhavcopy records from the database.

http://127.0.0.1:8000/api/bhavcopy/

Filter by Date : http://127.0.0.1:8000/api/bhavcopy/?date=2026-05-19

Pagination : http://127.0.0.1:8000/api/bhavcopy/?page=2

I create a Dashboard UI for easily access the Data: http://127.0.0.1:8000/


# Tech Stack

- Python
- Django
- Django REST Framework
- SQLite
- Pandas
- HTML
- CSS
- JavaScript

