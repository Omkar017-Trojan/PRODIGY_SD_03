# Contact Management System

A Python GUI application for managing contact information with persistent storage.

## Features

- **Add Contacts**: Enter name, phone number, and email address
- **View Contacts**: Display all contacts in a sortable table
- **Edit Contacts**: Update existing contact information
- **Delete Contacts**: Remove contacts from the list
- **Clear Form**: Clear all input fields
- **Persistent Storage**: Save contacts to JSON file
- **Input Validation**: Phone and email format validation
- **Double-Click Edit**: Quick edit by double-clicking a contact

## Requirements

- Python 3.6+
- Tkinter (included with standard Python)

## Usage

```bash
python contact_manager.py
```

## GUI Layout

```
┌────────────────────────────────────────────┐
│  Contact Management System               │
├────────────────────────────────────────────┤
│  Name:     [_____________]                │
│  Phone:    [_____________]                │
│  Email:    [_____________]                  │
│                                             │
│  [ ADD ] [ EDIT ] [ DELETE ] [ CLEAR ]   │
├────────────────────────────────────────────┤
│  CONTACT LIST                              │
│  ┌─────────────────────────────────────┐   │
│  │ Name       Phone      Email        │   │
│  │ John       123456789  j@test.com   │   │
│  │ Jane       987654321  jane@test.com│   │
│  └─────────────────────────────────────┘   │
└────────────────────────────────────────────┘
```

## How to Use

1. **Add a Contact**: Fill in all fields and click ADD
2. **Edit a Contact**: Select a contact, modify fields, click EDIT
3. **Delete a Contact**: Select a contact, click DELETE
4. **Clear Form**: Click CLEAR to reset all input fields
5. **Quick Edit**: Double-click any contact to populate form

## Data Storage

- Contacts saved to `contacts.json` in the application directory
- Format: List of dictionaries with id, name, phone, email
- Automatically loads on startup

## Validation Rules

- **Name**: Required, cannot be empty
- **Phone**: Required, digits, spaces, dashes, parentheses, + allowed
- **Email**: Required, must match standard email format

## File Structure

```
contact_manager.py
├── JSON_FILE = "contacts.json"
├── Window constants (size, title)
├── ContactManagerGUI Class
│   ├── __init__()          - Initialize, load from JSON
│   ├── create_widgets()    - Forms, buttons, Treeview
│   ├── validate_input()    - Validate form data
│   ├── add_contact()       - Create new contact
│   ├── edit_contact()      - Update contact
│   ├── delete_contact()    - Remove contact
│   ├── clear_form()        - Clear all input fields
│   ├── save_contacts()     - Write to JSON
│   ├── load_contacts()     - Read from JSON
│   ├── refresh_contact_list() - Update display
│   └── populate_form_from_selection() - Form population
├── main()                  - Application entry
└── contacts.json           - Persistent data storage
```

## Example Contact JSON

```json
[
  {
    "id": 1,
    "name": "John Doe",
    "phone": "123-456-7890",
    "email": "john@example.com"
  }
]
```

## Keyboard Shortcuts

- **Enter**: Submit form (ADD/EDIT)
- **Delete**: Remove selected contact (after confirmation)

## License

Built as part of Prodigy Infotech internship tasks.