# SheetScan

A scanner app for Android that turns photos of documents, books and music sheets into clean, small PDFs.

**Status:** just started. There is no app to install yet.

## What it will do
- Find the edges of a page and straighten it
- Remove shadows and yellow paper while keeping pale print
- Keep staff lines, dots and small words readable on music sheets
- Split a photo of two open pages into two pages
- Save many pages as one small PDF

Scans are processed on the phone. There is no account, no advert and no watermark.

## In this repo
- `reference/clean_page.py`: the page cleaning method in Python, used as the model for the Android version

## Branches
- `staging`: work in progress
- `main`: released versions
