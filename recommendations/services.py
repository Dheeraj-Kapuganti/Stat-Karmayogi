
import os
import json
from groq import Groq


def generate_study_plan(topic_data):

    api_key = os.environ.get('GROQ_API_KEY')

    if not api_key:
        raise ValueError('Groq API key is not configured.')

    client = Groq(api_key=api_key)

    prompt = f"""
You are an expert learning and competency development assistant
for government statistical officers.

Create a personalized 7-day study plan using the learner's
competency analysis.

Learner competency data:
{json.dumps(topic_data, indent=2)}

Instructions:
1. Prioritize High Gap topics.
2. Give attention to Moderate Gap topics.
3. Give revision activities to Proficient topics.
4. Make the plan practical and suitable for statistical officers.
5. Include clear daily learning objectives.
6. Include 2 to 4 actionable activities per day.
7. Do not invent course names or claim that a learner has
   completed activities.
8. Keep the activities relevant to the supplied topics.
9. Return exactly 7 days.

Return valid JSON in this structure:
{{
    "title": "Personalized 7-Day Study Plan",
    "summary": "A short explanation of the learning strategy",
    "days": [
        {{
            "day": 1,
            "title": "Day title",
            "objective": "Learning objective",
            "activities": [
                "Activity one",
                "Activity two"
            ]
        }}
    ]
}}
"""

    try:
        response = client.chat.completions.create(
            model=os.environ.get(
                'GROQ_MODEL',
                'openai/gpt-oss-20b'
            ),
            messages=[
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
            response_format={'type': 'json_object'}
        )

        content = response.choices[0].message.content

        if not content:
            raise ValueError('Groq returned an empty response.')

        data = json.loads(content)

        days = data.get('days', [])

        if len(days) != 7:
            raise ValueError(
                'AI did not generate exactly 7 study days. Please try again.'
            )

        for index, day in enumerate(days, start=1):
            if not all(day.get(field) for field in [
                'title', 'objective', 'activities'
            ]):
                raise ValueError('Generated study plan has missing fields.')

            if not isinstance(day['activities'], list) or not day['activities']:
                raise ValueError('Generated activities are invalid.')

            day['day'] = index

        if not data.get('title') or not data.get('summary'):
            raise ValueError('Generated study plan is incomplete.')

        return data

    finally:
        client.close()
