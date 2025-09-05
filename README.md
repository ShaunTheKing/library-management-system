# Library Management System

A desktop application developed to override the problems prevailing in the practicing manual library system. This software is designed to eliminate and, in some cases, reduce the hardships faced by the existing manual system.

## Table of Contents

- [Problem Statement](#problem-statement)
- [Objective and Scope](#objective-and-scope)
- [Functionalities Provided](#functionalities-provided)
- [System Requirements](#system-requirements)
- [Usage](#usage)
- [Future Scope](#future-scope)

## Problem Statement

The current setup of many libraries is a manual, hand-written system which is prone to errors. Notebooks can be misplaced, lost, or tampered with, leading to data loss. Managing book indexing, student issues, returns, and fines is time-consuming and tedious. This project provides a simple solution by replacing the manual system with an efficient and easily manageable database.

## Objective and Scope

The main objective of this project is to manage the details of students, books, issues, and members. It is built as an administrative-end application to reduce the manual work for managing library data.

The key objectives are:
- To automate the generation of forms and manifests.
- To assist staff in capturing effort spent in their respective working areas.
- To utilize resources in an efficient manner by increasing productivity.
- To provide a user-friendly and easy-to-expand system.

## Functionalities Provided

*   Managing book inventory.
*   Searching facilities based on various factors like Student, Issue, etc.
*   Managing address details online.
*   Tracking all information of Books & Students.
*   Efficiently managing data through easy editing, adding, and updating of records.
*   Integration of all records of members.

## System Requirements

### Software Requirements

*   **Operating System:** Windows 7 and above, Linux, Ubuntu.
*   **IDE:** IDLE Python
*   **Database:** MySQL Server
*   **Front End:** Python 3.6 or above

### Hardware Requirements

*   **Processor:** Intel Core i3 4th Gen and above or AMD equivalent.
*   **RAM:** 4GB (minimum), 8GB (preferred).
*   **Storage:** At least 15GB free space.
*   **Display:** At least 800x600 resolution display.

## Usage

1.  Ensure you have a MySQL server running.
2.  Create a database named `CSProject`.
3.  Update the database connection details in `main.py` if they are different from the defaults.
4.  Run the application: `python main.py`

## Future Scope

- Integration with a printer for report generation.
- Hosting the platform on online servers to make it accessible worldwide.
- Implementing multiple load balances to distribute system load.
- Creating master and slave database structures to reduce the overload of database queries.
- Implementing a backup mechanism for the codebase and database.