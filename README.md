# StockMaster

**StockMaster** is a warehouse inventory management web application built with Python and Flask.

The application provides a simple interface for managing products, tracking stock levels, and calculating inventory value.

## Features

- View all products in an inventory table.
- Add new products.
- Update product quantities.
- Remove products from stock.
- Delete product entries.
- Search products by name.
- Filter products by category.
- Calculate total inventory value.
- Display inventory statistics.
- Save inventory data locally.

## Technologies

- Python
- Flask
- HTML5
- CSS3
- Jinja2

## Project Structure

```text
StockMaster/
│
├── app.py
├── stockmaster.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation

Clone the repository:

```bash
git clone https://github.com/kalikali3301/StockMaster.git
```

Navigate to the project directory:

```bash
cd StockMaster
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python3 app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## Data Storage

StockMaster currently uses a local text file (`products.txt`) to store inventory data.

The application loads existing inventory data on startup and saves changes automatically.

## Project Status

Version: 1.0

The first functional version is complete.

## Author

Developed as a Python learning and portfolio project.
