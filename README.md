# Library Management System

A Python command-line application for managing books, members, and loans.

## Run locally

Use Python 3. From the repository root:

```sh
cd LMS_application
python3 -m app.main
```

Choose a menu option to add books and members, search the catalog, or borrow and return books. Data is stored in memory and resets when the program exits.

## Run tests

From `LMS_application`:

```sh
python3 -m unittest discover -s tests
```
