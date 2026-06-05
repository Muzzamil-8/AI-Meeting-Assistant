import re

def extract_action_items(transcript):

    action_items = []

    patterns = [
        r"(\w+)\s+will\s+(.*?)(?:by\s+(.*?))?\.",
        r"(\w+)\s+shall\s+(.*?)(?:by\s+(.*?))?\."
    ]

    for pattern in patterns:

        matches = re.findall(pattern, transcript, re.IGNORECASE)

        for match in matches:

            person = match[0]

            task = match[1].strip()

            deadline = match[2].strip() if len(match) > 2 and match[2] else "Not specified"

            action_items.append({
                "Person": person,
                "Task": task,
                "Deadline": deadline
            })

    return action_items