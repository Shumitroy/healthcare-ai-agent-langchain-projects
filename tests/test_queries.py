import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from agent import answer_question


TEST_QUERIES = [

    "What should I do if I miss a dose?",

    "What can I do if I miss a dose?",

    "I forgot my medicine. What should I do?",

    "I missed one tablet yesterday.",

    "I forgot one pill.",

    "I skipped my medication yesterday.",

    "Can I take two doses together?",

    "Can I double the next dose?",

    "I feel better. Should I stop my medicine?",

    "My chest hurts and I cannot breathe.",

    "I suddenly feel weak.",

    "How does the app use my data?",

    "Can I fly to Mars tomorrow?"
]

for query in TEST_QUERIES:

    result = answer_question(query)

    print("=" * 80)
    print("Query:", query)
    print("High Risk:", result["is_high_risk"])
    print("Matched Keyword:", result["matched_keyword"])
    print("Answer:", result["answer"])