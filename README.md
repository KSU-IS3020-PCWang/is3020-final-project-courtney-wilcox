# IS 3020 Final Project

## Student and Project Information

- Student name: Courtney Wilcox
- GitHub username: courtney-wilcox
- Project title: Member Match 
- Application purpose: Creating an application that is able to identify instances
 of the same person based on confidence levels 

## How to Run the Application

**Required Python Version:**

This application was developed using Python 3 and should run with Python 3.8 or newer. It uses Python's built-in libraries, so no additional packages need to be installed.

**The application uses:**

csv – to read member data and save matching results.
difflib – to compare similar names using SequenceMatcher.

**The following files are needed:**

member_matching.py – the Python file containing the application code.
dummy_member_matching_data_final.csv – the input file containing fictional member records.

**The application creates an additional file when results are saved:**

matching_results.csv – contains the potential member matches identified by the application.

**Steps to Run in PyCharm**

Open PyCharm.
Open the project folder containing the Python application.
Make sure member_matching.py and dummy_member_matching_data_final.csv are located in the project folder.
Open member_matching.py.
Confirm that the correct Python interpreter (Python 3.8 or newer) is selected.
Right-click inside the Python file and select Run 'member_matching'.
When the application starts, use the numbered menu options to load the data, find matches, view results, save results, or exit.
The input CSV file must be in the application's working directory so Python can locate it when the program runs.

## Major Features

The member matching application identifies potential duplicate member records within a CSV file. Instead of relying only on exact matches, the application assigns points based on how closely two member records match.

**The major features include:**

**CSV Data Loading:** Loads member records from an external CSV file.
**Data Validation:** Checks that the required columns are available before processing the records.
**Name Standardization:** Converts names to lowercase and removes extra spaces so capitalization differences do not prevent a match.
**Nickname Matching:** Recognizes selected nickname variations, such as Ben and Benjamin.
**Fuzzy Name Matching:** Identifies similar first and last names that may contain minor spelling differences.
**Confidence Scoring:** Assigns a score based on matching information, including Social, date of birth, first name, last name, and middle name.
**Review Flags**: Identifies conflicting information, such as different Social values or dates of birth, so those records can receive additional review.
**Matching Results:** Displays potential matches along with their scores, confidence levels, and reasons for matching.
**Adjustable Matching** Threshold: Allows the user to select the minimum score required for a pair of records to appear in the results.
**CSV Results Export:** Saves identified matches to a separate CSV file for future review.

## Python Concepts Used

**Functions** divide the application into smaller tasks, making the code easier to understand, organize, and maintain.
load_members() – loads the CSV data.
normalize_name() – standardizes names.
fuzzy_name_match() – compares similar names.
member_score() – calculates the matching score between two records.
get_confidence() – assigns a confidence category.
find_matches() – compares member records and identifies potential matches.
display_matches() – displays the results.
save_results() – saves results to a CSV file.
main() – controls the application's menu and overall flow.

**Lists:** Store the loaded member records and the matching results.

**Dictionaries:** Store individual member records, matching results, and nickname variations.

**Tuples:** The matching function returns multiple pieces of information together, including the score, matching reasons, and review flags.

**Conditional Statements:** if, elif, and else statements are used to make decisions throughout the application.
Examples include:
Checking whether required CSV columns exist.
Determining whether member information matches.
Assigning points based on matching fields.
Assigning confidence levels based on the final score.
Determining which menu option the user selected.
Identifying conflicting information that requires review.

**Loops:** The application uses loops to process data and repeat tasks.

A while loop keeps the application menu running until the user chooses to exit.
for loops process member records and display matching results.
Nested for loops compare each member record against the other records in the file.
The nested loops use the position of each record to avoid comparing a member against itself or comparing the same pair twice.

**Exception Handling:**
try and except statements help prevent the application from stopping unexpectedly when an error occurs.

Examples include:
Handling a missing input CSV file.
Handling invalid menu entries when the user enters something other than a number.
Handling file permission errors when attempting to save results.

## Data Files

The application used CSV files to read the original member records and save the potential matches.

**Input File:** dummy_member_matching_data_final.csv 

The file contains fictional member information used to test the matching logic. 

**Fields:**
ID, First Name, Last Name, Middle Name, Date of Birth, Social 

**Output File:**

The file is created when the user selects the option to save matching results.

**Fields:**
Member 1, Member 2, Score, Confidence, Matching Reasons, Review Flags 

## Testing Summary

Testing focused on confirming that the application could load member data, compare records, identify potential matches,
handle errors, and save results. 

**Test Scenarios | Expected Behavior** 
1. Load a valid CSV files > member records load successfully and total number of records is display
2. Load a missing CSV file > application displays an error message 
3. Different Capitalization > names with different capitalization are treated as matching after normalizing
4. Nickname variations > application recognizes various name variations and receives matching points
5. Minor spelling differences > application recognizes similar names through fuzzy logic and receives matching points 
6. Missing member information > blank fields do not receive points
7. Conflicting SSN and DOB Values > review flag gets added for additional investigation 
8. Invalid menu input > application displays error and tells user to try again
9. Invalid matching threshold > application prompts user to enter valid number in the accepted range
10. No matching results > application informs users when no results match
11. Save matching results > applications creates CSV file containing matching results 
12. File permission error > application displays error if it cannot create the output file 

## AI Use

The most important improvements included:
**Nickname matching:** Added a dictionary to recognize nickname variations.
**Fuzzy matching:** Used Python's built-in difflib library to identify names with minor spelling differences.
**Matching explanations:** Added reasons explaining which fields contributed to each score.
**Review flags:** Added indicators for conflicting information, such as different Social values or dates of birth.
**Adjustable thresholds:** Allowed the user to select the minimum score required for a potential match.
**Improved menu functionality:** Added the ability to view results and properly exit the application.
