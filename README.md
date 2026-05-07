# SQL Injection Vulnerability Showcase

After completing most of the SQL injection labs on PortSwigger Web Security Academy,
I wanted to see what it looks like from the backend. This curiosity drove me to build
this demo app to bridge that gap.

This app demonstrates the difference between secure and insecure database interactions
in two common functionalities — user login and product search — and shows how poor
coding practices can lead to account takeover and sensitive data disclosure.

Clone it, run it, throw any SQL payload at it and satisfy your curiosity.

![Demo](sqli-showcase.gif)

## What it demonstrates

- **Insecure Login** — vulnerable to SQL injection, allowing authentication bypass
- **Secure Login** — uses parameterized queries and bcrypt password verification
- **Insecure Product Search** — vulnerable to SQL injection, allowing full database dump
- **Secure Product Search** — uses parameterized queries to prevent injection

## Tech Stack

- Python / Flask
- SQLite
- Bootstrap 5
- bcrypt
- python-dotenv

## Running it locally

### Prerequisites
Make sure you have Python and Poetry installed.

### Steps

1. Clone the repository
   ```
   git clone https://github.com/babs-pentest/sql-injection-showcase.git
   cd <repo-folder>
   ```

2. Install dependencies
   ```
   poetry install
   ```

3. Set up your environment variables
   ```
   cp .env.example .env
   ```
   Then fill in the values in `.env`

4. Run the app
   ```
   poetry run flask run
   ```

5. Visit `http://127.0.0.1:5000` in your browser

## SQL Injection Payloads to try

### Login bypass (insecure endpoint)
Enter this as the username with any password:
```
admin' OR '1'='1'--
```
This bypasses authentication entirely and logs you in as admin.

### Product search dump (insecure endpoint)
Enter this in the search field:
```
%' OR '1'='1'--
```
This dumps the entire products table regardless of the search term.

## What prevents it on the secure endpoints

- Parameterized queries with `?` placeholders — user input is never interpolated
  directly into SQL strings
- bcrypt password verification happens in Python, not in SQL

## Disclaimer

This app is for educational purposes only. Do not use these techniques on systems
you do not own or have explicit permission to test.