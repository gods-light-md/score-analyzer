# Task: Write two Python functions
# 1. calculate_average(scores)
# ●	Accepts a list of numerical scores.
# ●	Calculates and returns the average score.
# ●	Raises a ValueError if the list is empty.

# Pseudocode:
# Define function calculate_average(scores):
#     If scores is empty:
#         Raise ValueError("The list of scores is empty.")
#     Calculate the average by dividing the sum by the length of scores.
#     Return the average.


def calculated_average(scores):
    """
    Calculate the average of a list of numerical scores.
    args: get some numbers
        return: average of the sum of the numbers
        return condition if list is empty
    """
    for score in user_data:
        average_score = score/len(score[user_data])
        print(average_score)
    if not scores:
        raise ValueError("The list of scores is empty.")
    else:
        try:
            return sum(scores)/len(scores)
        except Exception as e:
            print(f"An error occurred: {e}")
            return None

calculated_average([90, 80, 70, 60, 50])
calculated_average([35, 25, 13, 56, 80])
calculated_average([])
calculated_average([20, 50, 35, 75, 15])
calculated_average([65, 15, 85, 25, 40])
calculated_average([24, 76, 23, 12, 89])
calculated_average([67, 23, 28, 37, 34])


# Assignment 2
# 2. analyze_dataset(records)
# ●	Accepts a list of dictionaries containing a person's score and score.
# ●	Calculates the average score (using your first function above).
# ●	Counts the total number of records.
# ●	Identifies records with scores of 50 or higher.
# ●	Returns the results in a dictionary.


# Pseudocode:
# Define a list of dic with key as scores and words as sccores
# define a variable that calculate the average of the scores
# print(lens(scores))
# print(scores>=50)
# print(dict(scores))

user_data = {
"David": 55, "Grace": 65,
"Nelson": 95, "Lateef": 45,
"Linda": 60, "Waris": 70,
"Kingdavid": 30, "Moris": 40,
"Ade": 25, "Glady": 35
}
def score(scores):
    """
    Iterating through the values of the dictionary to 
    print out the scores
    """
    for score in user_data.values():
        average_score = score
        print (average_score)
        # print (sum(user_data.values()))
        # print(sum(values) for values in user_data.values())
score(user_data)


# Testing Requirements
# ●	Test with at least five records.
# ●	Include a record with a score of exactly 50.
# ●	Verify the average and record count.
# ●	Verify that records with scores of 50 or higher are correctly identified.
# ●	Test how your functions handle an empty list.

# Submission: Submit your Python file containing both functions and their test cases
