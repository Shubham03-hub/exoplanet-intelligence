import os
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI
from sqlalchemy import create_engine
load_dotenv()
client = OpenAI(
api_key=os.getenv('OPENAI_API_KEY')
)
engine = create_engine(
'sqlite:///data/external/exoplanets.db'
)
SCHEMA = """
Table: planets
Columns:
pl_name,
hostname,
pl_rade,
pl_masse,
pl_eqt,
pl_insol,
st_teff,
esi_score,
habitable,
sy_dist
"""
def question_to_sql(question: str):
response = client.chat.completions.create(
model='gpt-4o-mini',
messages=[
{
'role': 'system',
'content': (
'Convert the user question into '
'a SQLite SELECT query. '
'Return only SQL. '
f'Schema: {SCHEMA}'
)
},
{
'role': 'user',
'content': question
}
],
temperature=0
)
return response.choices[0].message.content
def ask_question(question: str):
sql = question_to_sql(question)
print('Generated SQL:')
print(sql)
try:
results = pd.read_sql(sql, engine)
return results
except Exception as e:
return f'Error: {e}'
