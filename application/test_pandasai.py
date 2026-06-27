import matplotlib
matplotlib.use('Agg')
import pandas as pd
from pandasai import SmartDataframe
from pandasai.llm.base import LLM
import google.generativeai as genai
import os
from dotenv import load_dotenv
import matplotlib.pyplot as plt

load_dotenv()

class CustomGemini(LLM):
    def __init__(self, api_key):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash')
        
    def call(self, instruction, context=None):
        prompt = instruction.to_string() + '\n\nCRITICAL: DO NOT use markdown. Return strictly executable python code. Define result = {"type": "plot", "value": plt.gcf()} at the end.'
        response = self.model.generate_content(prompt)
        code = response.text.replace('```python', '').replace('```', '').strip()
        return code

    @property
    def type(self) -> str:
        return 'custom-gemini'

try:
    llm = CustomGemini(api_key=os.getenv('GOOGLE_API_KEY'))
    df = pd.DataFrame({'a': [1, 2], 'b': [3, 4]})
    sdf = SmartDataframe(df, config={'llm': llm})
    print('Calling chart gen')
    res = sdf.chat('plot a bar chart of a vs b')
    print('RESULT TYPE:', type(res))
    print('RESULT:', res)
except Exception as e:
    print('ERROR:', e)
