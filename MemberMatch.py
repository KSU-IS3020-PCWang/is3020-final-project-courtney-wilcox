import csv
from difflib import SequenceMatcher

#stores members and matching results

members = []
results = []

#adds dictionary for common nicknames
nicknames = {
    "ben": "benjamin",
    "mike": "michael",
    "nick": "nicholas",
    "liz": "elizabeth",
    "kate": "katherine",
    "jon": "johnathan",
    "chris": "christopher",
    "matt": "matthew",
    "will": "william",
    "wes": "wesley",
    "sam": "samantha"
}

#loads CSV file
def load_members():
    """load members from cvs file"""
    global members

    try:
        with open('dummy_member_matching_data_final.csv',"r") as file:
            reader = csv.DictReader(file)
            members = list(reader)

        print("Members loaded successfully!")
        print("Total members:",len(members))
#Gives error if data not found
    except FileNotFoundError:
        print("No member data found!")

#accounts for upper/lowercase differences
def normalize_name(name):
    """convert names to lowercase"""
    return name.strip().lower()
#add in fuzzy name matching that checks whether names are similar in spelling
def fuzzy_name_match(name1,name2):
    """fuzzy name match to check if two names are similar if spelling """
    if name1 == "" or name2 == "":
        return False

    similarity = SequenceMatcher(None, name1, name2).ratio()

    if similarity > 0.85:
        return True
    else:
        return False

# Return name based on nickname dictionary
def standardize_nickname(name):
    """converting nickname to full name"""
    name = normalize_name(name)

    if name in nicknames:
        return nicknames[name]
    return name

##Compare members and calculate scores
def member_score(a, b):
    """Compare two members and return score, reasons, and review flags."""

    score = 0
    reasons = []
    review_flags = []

    # Compare Social values
    social1 = a["Social"].strip()
    social2 = b["Social"].strip()

    if social1 != "" and social1 == social2:
        score += 40
        reasons.append("Exact Social match")

    elif social1 != "" and social2 != "" and social1 != social2:
        review_flags.append("Conflicting Social values")

    # Compare dates of birth
    dob1 = a["Date of Birth"].strip()
    dob2 = b["Date of Birth"].strip()

    if dob1 != "" and dob1 == dob2:
        score += 30
        reasons.append("Exact DOB match")

    elif dob1 != "" and dob2 != "" and dob1 != dob2:
        review_flags.append("Different DOB values")
##using the fuzzy matching logic to check for similar names based on the weighted score
    # Compare last names
    last1 = normalize_name(a["Last Name"])
    last2 = normalize_name(b["Last Name"])

    if last1 != "" and last2 != "":

        if last1 == last2:
            score += 15
            reasons.append("Exact last name match")

        elif fuzzy_name_match(last1, last2):
            score += 10
            reasons.append("Similar last names")

    # Compare first names, including nicknames
    first1 = standardize_nickname(a["First Name"])
    first2 = standardize_nickname(b["First Name"])

    if first1 != "" and first2 != "":

        if first1 == first2:
            score += 10
            reasons.append("First name match (including nickname variations)")

        elif fuzzy_name_match(first1, first2):
            score += 7
            reasons.append("Similar first names")

    # Compare middle names
    middle1 = normalize_name(a["Middle Name"])
    middle2 = normalize_name(b["Middle Name"])

    if middle1 != "" and middle2 != "":

        if middle1 == middle2:
            score += 5
            reasons.append("Exact middle name match")

        elif middle1[0] == middle2[0]:
            score += 3
            reasons.append("Middle name initial match")

    return score, reasons, review_flags


##assign a confidence level
def get_confidence(score, review_flags):
    """assign confidence based on score """
    if review_flags:
        return "Review Required"

    if score >= 85:
        return "High"
    elif score >= 60:
        return "Medium"
    elif score >= 35:
        return "Low"
    else:
        return "No Match"


## find potential matches
def find_matches(minimum_score):
    """compare records and identify matches"""
    global results
    results = []

    # Compare records and identifying potential matches
    for i in range(len(members)):
        for j in range(i + 1, len(members)):

            score, reasons, review_flags = member_score(
                members[i], members[j]
            )

            if score >= minimum_score:

                confidence = get_confidence(score, review_flags)

                result = {
                    "Member 1": members[i]["ID"],
                    "Member 2": members[j]["ID"],
                    "Score": score,
                    "Confidence": confidence,
                    "Matching Reasons": "; ".join(reasons),
                    "Review Flags": "; ".join(review_flags)
                }

                results.append(result)

    print("\nMatching completed!")
    print("Potential matches found:", len(results))

    display_matches()

##displaying the matches
def display_matches():
    """display matches and their match reasons,scores, and confidence levels"""
    if len(results) == 0:
        print("No potential matches found.")
        return

    for result in results:
        print("\n-----------------------------")
        print("Member 1:", result["Member 1"])
        print("Member 2:", result["Member 2"])
        print("Score:", result["Score"])
        print("Confidence:", result["Confidence"])
        print("Matching Reasons:", result["Matching Reasons"])
        print("Review Flags:", result["Review Flags"])

##Saving results
def save_results():
    """save results into csv file """
    if len(results) == 0:
        print("No results to save!")
        return

    try:
        with open("matching_results.csv", "w", newline="") as file:

            fieldnames = [
                "Member 1", "Member 2", "Score",
                "Confidence", "Matching Reasons", "Review Flags"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(results)

        print("Results saved successfully!")

    except PermissionError:
        print("Please close matching_results.csv before saving again.")

##Creating main menu
def main():
    """display the menu and run the selected functions"""
    while True:

        print("\n===== MEMBER MATCHING APPLICATION =====")
        print("1. Load Member Data")
        print("2. Find Potential Matches")
        print("3. View Matching Results")
        print("4. Save Results")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                load_members()

            elif choice == 2:

                if len(members) == 0:
                    print("Please load members first.")
##including option for user to enter a certain matching level threshold
                else:
                    try:
                        threshold_input = input(
                            "Enter minimum matching score (default 35): "
                        )

                        if threshold_input.strip() == "":
                            minimum_score = 35
                        else:
                            minimum_score = int(threshold_input)

                        if minimum_score < 0 or minimum_score > 100:
                            print("Please enter a score between 0 and 100.")
                        else:
                            find_matches(minimum_score)

                    except ValueError:
                        print("Please enter a valid number.")

            elif choice == 3:
                display_matches()

            elif choice == 4:
                save_results()

            elif choice == 5:
                print("Exiting application...")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid menu number!")


# Start application
main()

