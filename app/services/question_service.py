
CONSULTATION_TOPICS = {
    "low_attendance": {
        "title": "Low Event Attendance",
        "description": "Investigate why attendance is low.",
        "questions": [
            {
                "name": "attendance",
                "label": "How many people attended?",
                "type": "number"
            },
            {
                "name": "marketing_budget",
                "label": "How would you describe your marketing budget?",
                "type": "select",
                "options": ["low", "medium", "high"]
            }
        ]
    },

    "event_capacity": {
        "title": "Event Capacity",
        "description": "Check whether your event exceeds its capacity.",
        "questions": [
            {
                "name": "registered_people",
                "label": "How many people registered?",
                "type": "number"
            },
            {
                "name": "event_capacity",
                "label": "What is your event capacity?",
                "type": "number"
            }
        ]
    }
}


def get_consultation_topic(topic_name):
    return CONSULTATION_TOPICS.get(topic_name)
