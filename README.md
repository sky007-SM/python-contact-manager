# Python Contact Manager

A command-line contact management application written in Python that allows users to store, search, update, delete, sort, and manage contact records while maintaining data integrity and recovering valid entries from partially corrupted files.

## Features

* Add contact records
* Store contact names, phone numbers, and email addresses
* Automatic date tracking
* View saved contacts
* Sort contacts alphabetically
* Search contacts by name
* Search contacts by phone number
* Search contacts by email address
* Update existing contact records
* Delete specific contact records
* Duplicate contact detection
* Display matching record line numbers
* Erase all contacts
* Header validation and file repair
* Corrupted record detection
* Automatic recovery of valid contact entries
* Generator-based file reading
* Email format validation using regular expressions
* Phone number validation
* Menu-driven interface
* Type-safe implementation using `TypedDict`

## Concepts Used

* Functions
* Lists
* Dictionaries
* TypedDict
* Type Aliases
* Type Hinting
* Constants
* Strings
* File Handling
* Generators
* Iterators
* Loops
* Conditional Statements
* User Input Handling
* Input Validation
* Exception Handling
* Regular Expressions (`re.search`)
* Date and Time Handling with `datetime`
* List Operations (`append()`, `extend()`, `sort()`)
* String Processing (`split()`, `strip()`, `title()`)
* Tuple Packing and Unpacking
* Boolean Logic

## Run

```bash
python3 main.py
```

## Contact Record Format

```text
CONTACT_NAME : PHONE_NO : CONTACT_EMAIL : DATE
```

### Example

```text
John Doe : 9876543210 : john@example.com : 2026-06-10
Alice Smith : 1234567890 : alice@gmail.com : 2026-06-10
Bob Wilson : 5551234567 : bob@yahoo.com : 2026-06-10
```

## Menu Options

| Option | Description        |
| ------ | ------------------ |
| 1      | Add Contact        |
| 2      | View Contacts      |
| 3      | Sort Contacts      |
| 4      | Search Contact     |
| 5      | Update Contact     |
| 6      | Delete Contact     |
| 7      | Erase All Contacts |
| q      | Quit Application   |

## Search Capabilities

Contacts can be searched using:

* Contact Name
* Phone Number
* Email Address

Search results include:

* Matching contact records
* Line number of the record within the file
* Multiple matches when available

## Contact Management Features

### Update Contact

Existing contacts can be updated by searching with:

* Name
* Phone Number
* Email Address

The application displays both the original and updated contact information.

### Delete Contact

Contacts can be deleted by searching with:

* Name
* Phone Number
* Email Address

Deleted entries are permanently removed from the file.

### Duplicate Detection

The application automatically checks for duplicate contact records and reports:

* Duplicate contact entries
* Line numbers where duplicates are found

## File Structure

```text
file-manager/
└── text-files/
    └── contacts.txt
```

## Data Storage

The application stores contacts in a plain text file and automatically maintains the required header format:

```text
CONTACT_NAME | PHONE_NO | CONTACT_EMAIL | DATE
```

If the header is missing or corrupted, the application automatically restores it while preserving valid contact records.

## Data Integrity & Recovery

The application validates both contact records and file headers using regular expressions.

If the contact file is modified, partially corrupted, or contains invalid entries:

* Invalid records are ignored automatically
* Valid contact records are preserved
* The file header is restored if missing or corrupted
* Recoverable contact entries remain accessible
* Search, update, delete, and sort operations are performed only on valid records

This allows the application to recover usable contact information from a partially damaged or manually edited file while maintaining data integrity.

### Example

Corrupted file:

```text
CONTACT_NAME | PHONE_NO | CONTACT_EMAIL | DATE
John Doe : 9876543210 : john@example.com : 2026-06-10
CORRUPTED DATA HERE
Alice Smith : 1234567890 : alice@gmail.com : 2026-06-10
INVALID RECORD
```

Recovered records:

```text
John Doe : 9876543210 : john@example.com : 2026-06-10
Alice Smith : 1234567890 : alice@gmail.com : 2026-06-10
```

## Validation Rules

### Phone Numbers

* Must contain only digits
* Minimum length: 3 digits
* Maximum length: 15 digits

### Email Addresses

* Must follow a valid email format
* Validated using regular expressions

Examples:

```text
user@example.com
john.doe@gmail.com
contact123@yahoo.com
```

## Type Definitions

The project uses a custom `TypedDict` structure to organize search results:

```python
class ContactEntries(TypedDict):
    records_matched: list[str]
    records_line: list[int]
```

This improves readability, maintainability, and type safety throughout the application.
