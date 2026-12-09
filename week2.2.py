import numpy as np

scores = np.array([
[55, 62, 71, 68],
[78, 85, 88, 90],
[45, 50, 48, 52],
[90, 92, 94, 96],
[60, 65, 70, 75]
])

print(scores.shape)
print("Number of students:", scores.shape[0])
print("Number of assessments:", scores.shape[1])

student_avg = np.mean(scores, axis=1)
print(student_avg)

assessment_avg = np.mean(scores, axis=0)
print(assessment_avg)

pass_mark = 40
Check_pass = np.all(scores >= pass_mark, axis=1)

print("Students who passed all assessments:", Check_pass)

count_passed_students = np.sum(Check_pass)
print(count_passed_students)

distinction = student_avg >= 70
print("Students achieving distinction:", distinction)
distinction_avg = student_avg[distinction]
print(distinction_avg)

#Normalisation
min_score = np.min(scores)
max_score = np.max(scores)

# Apply min-max normalisation to scale scores between 0 and 1
normalised_scores = (scores - min_score) / (max_score - min_score)
print(normalised_scores)


#Extraction
overall_mean = np.mean(scores)
print("Overall mean:", overall_mean)

# Extract all scores above the overall mean
above_mean = scores[scores > overall_mean]
print("Scores above the overall mean:", above_mean)

count = len(above_mean)
print("Number of students who scored overall mean:", count)