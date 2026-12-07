import csv

#stores members and matching results

members = []
results = []

#loads CSV file
def load_members():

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

    return name.lower()
#comparing members and giving a score based on match criteria

def member_score(a,b):

    score = 0

    if a["Social"] != "" and a["Social"] == b["Social"]:
        score += 40
    if a["Date of Birth"] != "" and a["Date of Birth"] == b["Date of Birth"]:
        score += 30
    if a["Last Name"] != "" and a["Last Name"] == b["Last Name"]:
        score += 15
    if a ["First Name"] != "" and a["First Name"] == b["First Name"]:
        score += 10
    if a ["Middle Name"] != "" and a["Middle Name"] == b["Middle Name"]:
        score += 5
    return score




#Assigning confidence levels based on score
def get_confidence(score):
    if score >= 85:
        return "high"
    elif score >= 60:
        return "medium"
    elif score >= 35:
        return "low confidence"
    else:
        return "no match"

def find_matches():

    global results
    results = []
## comparing records and appending matches
    for i in range(len(members)):
        for j in range(i + 1,len(members)):

            score = member_score(members[i],members[j])

            if score >= 35:

                confidence = get_confidence(score)

                result = {
                    "Member 1": members[i]["ID"],
                    "Member 2": members[j]["ID"],
                    "Score": score,
                    "Confidence": confidence,
                }

                results.append(result)

    print("Matching completed!")
    display_matches()

def display_matches():

    for result in results:
        print(result)
##Saving result to CSV File
def save_results():

    if len(results) == 0:
        print("No results to save!")
        return

    with open("matching_results.csv",'w', newline="") as file:

        fieldnames = ["Member 1","Member 2","Score","Confidence"]

        writer = csv.DictWriter(file,fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)

    print("Results saved!")



#Display menu and functions
def main():

    while True:

        print("Member Matching Application")
        print("1. Load Member Matching Data")
        print("2. Find Matches")
        print("3. Save Results")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                load_members()
            elif choice == 2:
                if len(members)== 0:
                    print("Please load members first.")
                else:
                    find_matches()
            elif choice == 3:
                save_results()
            elif choice == 4:
                print("Exiting...")
            else:
                print("Invalid choice!")
        except ValueError:
            print("Please enter a number!")

main()