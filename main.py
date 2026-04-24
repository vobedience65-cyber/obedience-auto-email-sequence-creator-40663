import json

class EmailSequenceCreator:
    def __init__(self, templates, leads):
        self.templates = templates
        self.leads = leads

    def generate_campaign(self):
        campaign_output = {}
        for lead in self.leads:
            lead_id = lead['id']
            campaign_output[lead_id] = []
            for day, template in self.templates.items():
                email_body = template.format(**lead)
                campaign_output[lead_id].append({
                    "day": day,
                    "content": email_body
                })
        return campaign_output

# Configuration
templates = {
    "Day 1": "Hi {name}, welcome to {product}! Let's get started.",
    "Day 3": "Hi {name}, did you see the latest feature in {product}?",
    "Day 7": "Last call {name}! Your trial for {product} expires soon."
}
leads = [
    {"id": 1, "name": "Alice", "product": "SaaS-X"},
    {"id": 2, "name": "Bob", "product": "DevTool-Y"}
]

creator = EmailSequenceCreator(templates, leads)
print(json.dumps(creator.generate_campaign(), indent=2))