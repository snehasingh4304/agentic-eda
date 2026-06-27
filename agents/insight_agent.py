from services.llm_service import LLMService


class InsightAgent:

    def __init__(self, state):
        self.state = state
        self.llm = LLMService()

    def generate_insights(self):

        prompt = f"""
You are an expert Data Scientist.

Analyze the following dataset.

Schema:
{self.state["schema"]}

Quality Report:
{self.state["quality"]}

Statistics:
{self.state["statistics"]}

Generate a professional report with the following sections:

1. Executive Summary

2. Data Quality Assessment

3. Statistical Findings

4. Correlation Analysis

5. Feature Engineering Suggestions

6. Machine Learning Recommendations

7. Final Conclusion

Keep the report well structured and easy to understand.
"""

        response = self.llm.generate_insights(prompt)

        return response