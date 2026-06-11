# Python Contact Manager

#
from datetime import datetime  # Imported datetime to get date of entry
from typing import (
    Iterator,
    TypedDict,
)  # Imported Iterator and TypedDict for type hinting
from re import search  # Imported search from regular method for format validation


# Explicit type hinting via TypedDIct for contact_entries
class ContactEntries(TypedDict):
    records_matched: list[str]
    records_line: list[int]


type contact_entries = ContactEntries

# Constants for File Location, File Header and Data Format Specifiers
CONTACTS_FILE_NAME: str = "file-manager/text-files/contacts.txt"
CONTACTS_TRACKER_HEADER: str = "CONTACT_NAME | PHONE_NO | CONTACT_EMAIL | DATE\n"
EMAIL_FORMAT: str = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
FORMAT_TYPE_1: str = (
    rf"^[a-zA-Z0-9\s]+\s:\s\d{{3,15}}\s:\s{EMAIL_FORMAT.lstrip("^").rstrip("$")}\s:\s\d+\-\d+\-\d+$"
)
FORMAT_TYPE_2: str = r"^\w+\s\|\s\w+\s\|\s\w+\s\|\s\w+$"


# Function that deletes Contacts List
def clear_records() -> None:
    # File open in write mode erases entire file before writing
    with open(CONTACTS_FILE_NAME, "w") as file:
        file.write(CONTACTS_TRACKER_HEADER)
    print("Contacts List has been Erased ")


# Function that collects data and merges it to for an entry
def add_contact() -> str:
    contact_name: str = (
        input("Enter Name of Contact: ").strip().title()
    )  # Title case used for names
    # Loop that Ensures only digits are entered
    while True:
        contact_phone_no: str = input("Enter Phone No. of Contact:  ").strip()
        # Boolean operation ensures that format is valid
        format_match: bool = (
            contact_phone_no.isdigit()
            and len(contact_phone_no) <= 15
            and len(contact_phone_no) >= 3
        )
        if format_match:
            break
        print("Error: Invalid Input Enter a number")
    # Loop that ensures only valid email address is entered
    while True:
        contact_email: str = input("Enter email address of Contact: ").strip()
        # Boolean operation ensures that format is valid
        format_match: bool = search(
            EMAIL_FORMAT, contact_email
        )  # Format verifier using regex
        if format_match:
            break
        print("Error: Invalid format, enter a valid email address")
    now: datetime = datetime.now()  # Date time variable initialised
    entry_date: str = now.strftime("%Y-%m-%d")  # Date collected as string
    contact_entry: str = (
        f"{contact_name} : {contact_phone_no} : {contact_email} : {entry_date}\n"  # Ensures format is maintained
    )
    return contact_entry


# Function that adds the data entry to file
def add_contact_entry() -> None:
    # File open in append and read mode, does not erase contents but can write only at end of file
    with open(CONTACTS_FILE_NAME, "a+") as file:
        file.write(str(add_contact()))  # Invokes add item function
        print(f"Contact Successfully Added")


# Function that displays text file content
def view_contacts(counter: int) -> Iterator[str]:
    try:
        # File open in read mode for accessing data
        with open(CONTACTS_FILE_NAME, "r") as file:
            # Conditions for file format integrity preservation
            if counter == 0:
                line: str
                format_match: bool = False
                # Returns newline character as well with each line
                for line in file:
                    format_match = search(FORMAT_TYPE_1, line)
                    if counter > 0:
                        if format_match:
                            yield line  # Generator used for streaming file content
                    counter += (
                        1  # Used to eliminate and include Header in record produced
                    )
            else:
                line: str
                format_match: bool = False
                # Returns newline character as well with each line
                for line in file:
                    if counter == 1:
                        format_match = search(FORMAT_TYPE_2, line)
                    else:
                        format_match = search(FORMAT_TYPE_1, line)
                    if counter > 0:
                        if format_match:
                            yield line  # Generator used for streaming file content
                    counter += (
                        1  # Used to eliminate and include Header in record produced
                    )
    # Handles File not found error
    except FileNotFoundError:
        print(f"Sorry, the file {CONTACTS_FILE_NAME} does not exist")


# Function used to search by any record type
def choose_record_type(
    update_record: bool, delete_record: bool
) -> tuple[str, int, bool, str] | tuple[str, int]:
    print("======= Search Record By =======")
    print("1. Contact_Name")
    print("2. Contact_Phone_No.")
    print("3. Contact_email")
    search_type: str = input("\nEnter your choice (1,2 or 3): ").lower().strip()
    while search_type not in ["1", "2", "3"]:  # Handles Invalid choice input
        print("\nInvalid choice entry")
        search_type: str = input("Enter your choice (1,2 or 3): ").lower().strip()
    updated_entry: str = ""
    # Conditions that handle search, update, deletion case
    if update_record:
        if search_type == "1":
            record_value: str = (
                input("Enter name of contact: ").title().strip()
            )  # Title case used for names
        elif search_type == "2":
            while True:
                record_value: str = input("Enter Phone No. of Contact:  ").strip()
                # Boolean operation ensures that format is valid
                format_match: bool = (
                    record_value.isdigit()
                    and len(record_value) <= 15
                    and len(record_value) >= 3
                )
                if format_match:
                    break
                print("Error: Invalid Input Enter a number")
        elif search_type == "3":
            while True:
                record_value: str = input("Enter email address of Contact: ").strip()
                # Boolean operation ensures that format is valid
                format_match: bool = search(EMAIL_FORMAT, record_value)
                if format_match:
                    break
                print("Error: Invalid format, enter a valid email address")

        print("Enter Updated Contact Details")
        updated_entry = add_contact()
        return record_value, (int(search_type) - 1), False, updated_entry

    elif delete_record:
        if search_type == "1":
            record_value: str = (
                input("Enter name of contact: ").title().strip()
            )  # Title case used for names
        elif search_type == "2":
            while True:
                record_value: str = input("Enter Phone No. of Contact:  ").strip()
                # Boolean operation ensures that format is valid
                format_match: bool = (
                    record_value.isdigit()
                    and len(record_value) <= 15
                    and len(record_value) >= 3
                )
                if format_match:
                    break
                print("Error: Invalid Input Enter a number")
        elif search_type == "3":
            while True:
                record_value: str = input("Enter email address of Contact: ").strip()
                # Boolean operation ensures that format is valid
                format_match: bool = search(EMAIL_FORMAT, record_value)
                if format_match:
                    break
                print("Error: Invalid format, enter a valid email address")

        return record_value, (int(search_type) - 1), True, updated_entry

    else:
        if search_type == "1":
            record_value: str = (
                input("Enter name of contact: ").title().strip()
            )  # Title case used for names
        elif search_type == "2":
            while True:
                record_value: str = input("Enter Phone No. of Contact:  ").strip()
                # Boolean operation ensures that format is valid
                format_match: bool = (
                    record_value.isdigit()
                    and len(record_value) <= 15
                    and len(record_value) >= 3
                )
                if format_match:
                    break
                print("Error: Invalid Input Enter a number")
        elif search_type == "3":
            while True:
                record_value: str = input("Enter email address of Contact: ").strip()
                # Boolean operation ensures that format is valid
                format_match: bool = search(EMAIL_FORMAT, record_value)
                if format_match:
                    break
                print("Error: Invalid format, enter a valid email address")

        return record_value, (int(search_type) - 1)


# Function that searches for given contact records
def search_records(record_value: str, record_type: int) -> None:
    line_counter: int = 2
    entry_found: bool = False
    records_list: list[str] = list(
        view_contacts(0)
    )  # Invokes view contacts and use generator converted to list object
    search_results: contact_entries = {"records_matched": [], "records_line": []}
    record: str
    for record in records_list:
        details_list: list[str] = record.split(" : ")
        if details_list[record_type].startswith(
            record_value
        ):  # Ensures values that start with are also matched
            search_results["records_matched"].append(record)
            search_results["records_line"].append(line_counter)
            entry_found = True
        line_counter += 1
    if entry_found:
        record_entry: int
        for record_entry in range(len(search_results["records_matched"])):
            print(
                f"Entry matched with {record_value}: \n  {search_results['records_matched'][record_entry]} "
            )
            print(
                f"\nEntry Found at line {search_results['records_line'][record_entry]} of file"
            )
    else:
        print(f"No such contact Found")


# Function that can update or delete contacts from records
def modify_records(
    record_value: str, record_type: int, delete_entry: bool, updated_entry: str
) -> None:
    line_counter: int = 2
    records_list: list[str] = list(
        view_contacts(0)
    )  # Invokes view contacts and use generator converted to list object
    updated_entries: list[str] = []
    record: str
    for record in records_list:
        details_list: list[str] = record.split(
            " : "
        )  # Only exact matches are considered while modifying records
        if details_list[record_type] == record_value:
            if delete_entry:
                print(f"Deleted the entry: \n  {record}\nAt line {line_counter}")
            else:
                print(f"Entry at line {line_counter} Updated from: \n  {record}")
                print(f"To: \n  {updated_entry}")
                updated_entries.append(updated_entry)
            continue
        updated_entries.append(record)
        line_counter += 1
    # File open in write mode erases entire file before writing
    with open(CONTACTS_FILE_NAME, "w") as file:
        file.write(CONTACTS_TRACKER_HEADER)
        file.writelines(updated_entries)
    print("Contacts have been Modified")


# Function that Finds existing duplicate records in the file
def find_duplicates() -> None:
    print("\n======= Duplicates Checker =======\n")
    records_list: list[str] = list(
        view_contacts(0)
    )  # Invokes view contacts and use generator converted to list object
    unique_records_list: list[str] = []
    duplicates_count: int = 0
    record: int
    for record in range(len(records_list)):
        if records_list[record] in unique_records_list:
            print(f"Duplicate of: \n {records_list[record]} found at line {record+2}")
            duplicates_count += 1
        else:
            unique_records_list.append(records_list[record])


# Function that provides menu interface
def menu() -> None:
    print(f"======= Python Contact Manager =======")
    while True:

        print(f"\n1. Add Contact")
        print(f"2. View Contacts")
        print(f"3. Sort COntacts")
        print(f"4. Search Contact")
        print(f"5. Update Contact")
        print(f"6. Delete Contact")
        print(f"7. Erase All Contacts")
        print(f"\n\n Quit -q\n")

        choice: str = (
            (input("Enter your choice (1, 2, 3, 4, 5, 6, 7 or q): ")).lower().strip()
        )

        while choice not in [
            "1",
            "2",
            "3",
            "4",
            "5",
            "6",
            "7",
            "q",
        ]:  # Handles Invalid choice input
            print("\nInvalid choice entry")
            choice = (
                input("Enter your choice (1, 2, 3, 4, 5, 6, 7 or q): ").lower().strip()
            )
        print("\n")
        if choice == "1":
            add_contact_entry()
        elif choice == "2":
            records: list[str] = list(
                view_contacts(1)
            )  # Invokes view contacts and use generator converted to list object
            if records:
                record: str
                record_sort: str = (
                    input("Do you want to sort by alphabetic order (y/n): ")
                    .lower()
                    .strip()
                )
                print("\n")
                while record_sort not in ["y", "n"]:  # Handles Invalid choice input
                    print("\nInvalid choice entry")
                    record_sort: str = (
                        input("Enter your choice (y/n): ").lower().strip()
                    )
                if record_sort == "y":
                    sorted_records: list[str] = []
                    sorted_records.append(records[0])
                    sorted_records.extend(sorted(records[1:]))
                    record: str
                    for record in sorted_records:
                        print(record)
                else:
                    record: str
                    for record in records:
                        print(record)
                print(f"Total Contacts Found: {len(records) - 1}")
            else:
                print("No Contacts have been found (File is empty)")
            find_duplicates()
        elif choice == "3":
            records: list[str] = list(view_contacts(0))
            records.sort()
            with open(CONTACTS_FILE_NAME, "w") as file:
                file.write(CONTACTS_TRACKER_HEADER)
                file.writelines(records)
            print("Contacts have been sorted")
        elif choice == "4":
            search_records(
                *choose_record_type(False, False)
            )  # Uses * operator to unpack tuple of returned values
        elif choice == "5":
            modify_records(
                *choose_record_type(True, False)
            )  # Uses * operator to unpack tuple of returned values
        elif choice == "6":
            modify_records(
                *choose_record_type(False, True)
            )  # Uses * operator to unpack tuple of returned values
        elif choice == "7":
            print(f"Warning: You cannot restore deleted records")
            confirm: str = (
                input("Are you sure you want to delete contact list (y/n): ")
                .lower()
                .strip()
            )
            while confirm not in ["y", "n"]:  # Handles Invalid choice input
                print("\nInvalid choice entry")
                confirm_retry: str = input("Enter your choice (y/n): ").lower().strip()
                confirm = confirm_retry
            if confirm == "y":
                clear_records()  # Invokes clear history function
            else:
                continue  # resumes back to menu without return to menu option
        elif choice == "q":
            break

        print(f"\nReturn to Menu -r\t\t2. Quit -q ")
        action: str = (input("Enter your choice (r/q): ")).lower().strip()
        while action not in ["r", "q"]:  # Handles Invalid choice input
            print("\nInvalid choice entry")
            action = input("Enter your choice (r/q): ").lower().strip()

        if action == "q":
            break


# The main function
def main() -> None:
    # File open in append and read mode, does not erase contents but can write only at end of file
    with open(CONTACTS_FILE_NAME, "a+") as file:
        title: str = ""
        file.seek(0)  # Used to set cursor at beginning
        line: str
        # Loop that checks if header exist
        for line in file:
            title = line
            break
        if (
            title != CONTACTS_TRACKER_HEADER
        ):  # Condition that adds header if not present
            record_list: list[str] = list(
                view_contacts(0)
            )  # Invokes view contacts and stores entire file in temporary list
            file.seek(0)
            file.truncate()  # Deletes all content via the file within currently opened instance
            file.write(CONTACTS_TRACKER_HEADER)
            if record_list:
                file.writelines(record_list)

    menu()


# Guard header in case imported
if __name__ == "__main__":
    main()
