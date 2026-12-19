# Contact Book

A menu-driven Contact Book application built with Python. It allows users to add, display, search, update, and delete contacts. Contact records are stored in a JSON file to ensure data persistence between program executions.

## Features

- Add new contacts with names and phone numbers.
- Display all saved contacts.
- Search contacts by name.
- Update existing phone numbers.
- Delete contacts.
- Prevent duplicate contact names.
- Case-insensitive contact searching.
- Validate contact names and ensure phone numbers are non-empty strings.
- Store contacts permanently using JSON.
- Handle missing files and invalid JSON data.
- Handle file-saving errors and restore changes if saving fails.
- Normalize contact names and phone numbers by removing unnecessary whitespace.

## Technologies Used

- **Python 3** – Application logic and functionality.
- **JSON** – Persistent storage of contact records.
- **Python Standard Library** – JSON handling and file operations.

No external packages are required.

## Installation and Usage

### Requirements

- Python 3.x

### Steps

1. Clone this repository:

   ```bash
   git clone https://github.com/itshafsaali/ContactBook.git
   ```

2. Open the project directory:

   ```bash
   cd ContactBook
   ```

3. Run the application:

   ```bash
   python ContactBook.py
   ```

The application will automatically create `contact_book.json` when contacts are first saved, if the file does not already exist.

### Available Operations

1. Add Contact
2. Display Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit

## Data Storage

- Contact records are stored locally in `contact_book.json`.
- The application loads saved contacts when it starts.
- Changes are saved automatically when contacts are added, updated, or deleted.
- The JSON file is excluded from Git tracking using `.gitignore` to protect user data.

The contact data file is created automatically when the first contact is saved.
