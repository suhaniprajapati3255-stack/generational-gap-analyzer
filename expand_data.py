import csv
import random

new_data = []

# --- GEN ALPHA sentences (2025 flavor) ---
alpha_terms = ['aura farming', 'brain rot', 'fanum tax', 'skibidi', 'sigma', 'ohio', 'mewing', 'mogging', 'looksmaxxing', 'locking in', 'unc', 'rizz', 'gyatt']
for _ in range(150):
    term = random.choice(alpha_terms)
    sentences = [
        f'stop {term} right now chat',
        f'he has unlimited {term} honestly',
        f'this is such a {term} moment',
        f'are you really {term} in 2025?',
        f'dont let him {term} he is cooked',
        f'pure {term} energy from the squad',
        f'he got the {term} points for that'
    ]
    new_data.append([random.choice(sentences), 'GenAlpha'])

# --- GEN Z sentences (Modern flavor) ---
z_terms = ['delulu', 'glaze', 'its giving', 'main character energy', 'opps', 'crash out', 'motion', 'periodt', 'bet', 'slay']
for _ in range(150):
    term = random.choice(z_terms)
    sentences = [
        f'you are being so {term} right now',
        f'honestly {term} mindset is the way',
        f'she really {term} that look',
        f'no way he is going to {term} like that',
        f'stop with the {term} it is annoying',
        f'total {term} vibes from this place',
        f'highkey {term} is my favorite thing'
    ]
    new_data.append([random.choice(sentences), 'GenZ'])

# --- MILLENNIAL sentences ---
m_terms = ['adulting', 'on fleek', 'squad goals', 'yolo', 'blessed', 'basic', 'extra', 'lit', 'fam']
for _ in range(100):
    term = random.choice(m_terms)
    sentences = [
        f'really feeling the {term} today',
        f'it is all about the {term} for me',
        f'just a {term} kind of morning',
        f'cant stop with the {term} honestly',
        f'everything is {term} and I am here for it',
        f'classic {term} behavior from the group'
    ]
    new_data.append([random.choice(sentences), 'Millennial'])

# --- GEN X sentences ---
x_terms = ['whatever', 'talk to the hand', 'da bomb', 'phat', 'wicked', 'rad', 'bogus', 'chill out']
for _ in range(100):
    term = random.choice(x_terms)
    sentences = [
        f'that is just totally {term} man',
        f'dont be so {term} about it',
        f'keep it {term} for the weekend',
        f'absolutely {term} and I love it',
        f'that sounds pretty {term} to me',
        f'just {term} and relax a bit'
    ]
    new_data.append([random.choice(sentences), 'GenX'])

# Append to the CSV
with open('generation_dataset_1000.csv', 'a', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerows(new_data)

print(f'Done! Added {len(new_data)} new data points to generation_dataset_1000.csv.')
