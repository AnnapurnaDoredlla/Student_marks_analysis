import pandas as pd

# Loading the dataset
df = pd.read_csv("student_marks.csv")

# Calculating the total marks
df['total'] = (
    df['maths'] +
    df['science'] +
    df['english'] +
    df['social'] +
    df['computer'] +
    df['telugu']
)

# Calculate the percentage
df['percentage'] = (df['total'] / 600) * 100

# Finding top performer
top_student = df[df['percentage'] == df['percentage'].max()]
print("Top Performer:")
print(top_student[['name', 'percentage']])
#find min performancer
weak_student = df[df['percentage'] == df['percentage'].min()]
print("weak Performer:")
print(weak_student[['name', 'percentage']])


# Average marks for each subject
print("\nAverage Marks:")
print("Maths:", df['maths'].mean())
print("Science:", df['science'].mean())
print("English:", df['english'].mean())
print("Social:", df['social'].mean())
print("Computer:", df['computer'].mean())
print("Telugu:", df['telugu'].mean())

# Pass or fail (pass mark = 40 in each subject)
df['result'] = "Pass"
df.loc[
    (df['maths'] < 40) |
    (df['science'] < 40) |
    (df['english'] < 40) |
    (df['social'] < 40) |
    (df['computer'] < 40) |
    (df['telugu'] < 40),
    'result'
] = "Fail"

# count of pass or fail people
print("\nPass / Fail Count:")
print(df['result'].value_counts())

# printing the final dataset
print("\nFinal Student Data:")
print(df)
