grade_book ={
    "Aarav":88,
    "Diya": 95,
    "Rohan": 72,
    "Ananya": 91,
    "kuldeep": 64}
total_score = 0
for score in grade_book.values():
    total_score += score
class_average = total_score/len(grade_book)
print(f"Class average: {class_average:.2f}")
top_student = max(grade_book,key =grade_book.get)
hisghest_score = grade_book[top_student]
bottom_student = min(grade_book,key= grade_book.get)
lowest_score = grade_book[bottom_student]
print(f"Top scorer: {top_student} with {hisghest_score}")
print(f"Bottom scorer: {bottom_student} with {lowest_score}")
search_name = input("\nEnter a student's name to look up their grade:").strip().title()
result = grade_book.get(search_name)
if result is not None:
    print(f"{search_name}'s score is {result}.")
else:
    print(f"Sorry,'{search_name}' was not found in the grade book.")