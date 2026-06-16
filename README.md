# 📞 Contact Book CLI Application

A lightweight, robust Command Line Interface **(CLI)** application built with Python for tracking and managing business or personal contacts. This system utilizes persistent JSON serialization to ensure your data stays safe and structured even after restarting the program.

---

## ✨ Features

* **Data Normalization:** Automatically sanitizes user input (e.g., converts `"tester_bro"` to title case `"Tester_Bro"` and emails to lower-case).
* **Persistent Storage:** Instantly reads from and saves to a local `contacts.json` flat-file database using formatting blocks.
* **Smart Search:** Search fluidly across either names or phone numbers using quick partial-string matching.
* **Duplicate Prevention:** Protects against unintentional data overwrites when trying to add a matching pre-existing entry.
* **Graceful Empty States:** Explicit visual layouts handled cleanly when no records exist.

---

## 🛠️ Data Architecture

The tool is split into two interconnected Object-Oriented classes:

1. **`Contact`**: A structural data object that handles text sanitization, runtime dictionary mappings (`to_dict()`), and customizable visual string formatting configurations (`__str__`).
2. **`ContactBook`**: The main driver managing operational logic (CRUD operations) and direct localized file synchronization routines.

### Local Storage Structure example (`contacts.json`)
```json
[
  {
    "name": "Tester_Bro",
    "phone": "9876543210",
    "email": "test_bro@example.com"
  }
]
```
---
## 🚀 Running the App

### Prerequisites
* Python 3.x installed.

### Execution
1. Save the code as `contact_book.py`.
2. Open your terminal workspace and launch the interface:

```bash
python contact_book.py
```
---
## 🕹️ User Guide & Operations Matrix
When the engine executes, an interactive terminal dashboard is deployed:
```
╔══════════════════════════════╗
║        CONTACT BOOK CLI      ║
╠══════════════════════════════╣
║  1. Add contact              ║
║  2. Search contact           ║
║  3. Update contact           ║
║  4. Delete contact           ║
║  5. List all contacts        ║
║  6. Exit                     ║
╚══════════════════════════════╝
```
---
| Input Code | Operation | Behaviour Specification |
| :--- | :-- | :-- |
| 1 | Add Contact |Requests Name, Phone, and optional Email. Rejects matching unique records. |
| 2 | Search Contact |Evaluates query keywords over keys dynamically and updates lists. |
| 3 | Update Contact |Alters targeted records selectively (leave fields blank to skip modifications). |
| 4 | Delete Contact |Removes the record from the hash registry and updates the tracking database. |
| 5 | List All |Iterates over items sorted alphabetically by contact names. |
| 6 | Exit |Terminates loop workflows smoothly. |
---
## 💡 System Design Highlights
* **Case Insensitivity**: File searching and duplicate identification keys are always mapped directly using lower-case strings internally, neutralizing input capitalization errors.
* **Sorted Display Output**: The indexing lookup tree utilizes efficient dictionary hashing maps internally while running quick, temporary Lambda sort functions `(lambda x: x.name)` on-demand when outputting records visually to users.