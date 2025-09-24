import pandas as pd

df = pd.read_csv('AI-based Career Recommendation System.csv')

# Extract unique skills
skills = set()
for skill_list in df['Skills'].dropna():
    for skill in skill_list.split(';'):
        skills.add(skill.strip())
skills = sorted(skills)

# Extract unique interests
interests = set()
for interest_list in df['Interests'].dropna():
    for interest in interest_list.split(';'):
        interests.add(interest.strip())
interests = sorted(interests)

print('SKILLS:')
print(skills)
print('\nINTERESTS:')
print(interests)
