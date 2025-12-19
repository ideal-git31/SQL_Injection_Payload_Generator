# SQL INJECTION PAYLOAD GENERATOR AND SCANNER

It is a Python-based Command-line tool that can be used by seccurity analysts, students, or developers to check the vulnerabilities of their applications.

## Project Overview

This is a lightweight offesive tool that can:

    -> Generate the SQL payloads
    -> Injects them to the given url
    -> Alerts, if the application looks vulnerable

## Features

    1. Takes a url with GET parameters.
    2. Generate multile injection payloads.
    3. Injects Payload into each parameter.
    4. Detects: SQL error messages.

## Working

1. Baseline request:

       We fetch the normal page to measure its content length.

2. Payload injection:

       For each parameter, we replace its value with a sql payload

3. Detection logic

    A payload is considered suspicious if:

       -> It contains SQL error messages OR
       -> Page content size changes massively (> 40%)

   This helps detects:

       -> Error-based sql injetion
       -> Boolean-based sql injection

## How to run

   1. Clone the project from the directory.
   2. Install all the required dependencies.

          pip3 install -r requirement.txt
          OR
          install the required dependecies one by one mentioned in the requirements.txt using pip3

   3. Run

          python3 main.py "https://example.com/product.php?id=1"

## Project Structure

       SQL_Injection_Payload_Generator/
       |
       |--- src/
       |    |--- colors.py      # CLI utilities
       |    |--- detector.py    # Detect sql error or page size changes
       |    |--- injector.py    # Create modified urls and performs HTTP testing
       |    |--- payload.py     # Store payloads
       |
       |--- main.py             # Uses argparse to run scanner 
       |--- requirements.txt
       |--- README.md

## Future Improvements

   1. Post form auto-detection using BeautifulSoup.
   2. Cookies and session handling.
   3. Time based detection.
   4. Add CLI flags like:

          --verbose
          --post
          --out
      
      to make it more professional tool.
