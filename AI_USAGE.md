# AI Improvement Record

## Original Development

For my original working development, I created a program using PyCharm that can identify potential duplicate
member records within a CSV file based on certain member matching and scoring criteria. The original 
version was based solely on content learned in class. AI usage was very
minimal with only using it to create the csv file of dummy member record data. 

## AI Tools Used

ChatGPT

## Improvements Requested

For phase 2, I requested for ChatGPT to suggest improvements to the member matching logic as well as user experience.

## Changes Accepted

1. Creating a dictionary for common nicknames - This was something we learned in class and an easy change to apply 
2. Fuzzy name matching - I do have some prior programming experience and familiar with how the SequenceMatcher logic works. Since 
   it is simple and a built-in function in PyCharm, I used the enhancement to identify names similar names. 
3. Member Matching Enhancement - updated the code use to compare/match members and assign score based 
   on the new nickname enhancement and fuzzy name matching logic. 
4. Add fields that matched in the results and fields that need reviewed due to not matchings 
5. User Threshold - accepted change that allows user to enter minimum matching score 

## Changes Rejected or Revised

Changes I rejected were more advanced improvements such as letting users mark potential matches as 
confirmed, rejected, etc. 

There were also a few additional fuzzy matching logic that was more advanced than my current knowledge
that I rejected. 
## What I Learned
One of the biggest things I learned from using AI is the multiple ways to approach a problem in Python.
I learned more about how functions work together and how important it is to break a larger program
into smaller sections. Overall, the project helped me understand how useful AI can be, but it is still
important to understand the code being used. I need to be able to explain what each section does, test it, 
and make sure it works as intended. I also learned that improving an application is an ongoing process.