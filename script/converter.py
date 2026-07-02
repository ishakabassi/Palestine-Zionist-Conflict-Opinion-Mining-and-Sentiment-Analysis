import csv

# Specify the correct encoding (e.g., 'utf-8', 'latin-1', or 'iso-8859-1')
encoding = 'utf-8'

# Read the content of the text file
with open('./script/chat_feedback.txt', 'r', encoding=encoding) as file:
    lines = file.readlines()

# Prepare lists to hold IDs and feedbacks
ids = []
feedbacks = []

# Iterate over the lines to extract IDs and feedbacks
for i in range(0, len(lines), 2):
    id_line = lines[i].strip()
    feedback_line = lines[i + 1].strip()
    
    # print(i)
    # print(id_line)
    # print(feedback_line)

    id_value = id_line.split(":")[1].strip()
    feedback_value = feedback_line.split(":")[1].strip()
    
    ids.append(id_value)
    feedbacks.append(feedback_value)

print(ids)
print(feedbacks)
# Write the extracted data into a CSV file
with open('output-3.csv', 'w', newline='', encoding=encoding) as csvfile:
    csvwriter = csv.writer(csvfile)
    csvwriter.writerow(['id', 'feedback'])  # Write the header
    for id, feedback in zip(ids, feedbacks):
        csvwriter.writerow([id, feedback])  
