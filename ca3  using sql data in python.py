#Taranpreet Kaur, 12506996
import psycopg2, pandas as pd
conn = psycopg2.connect(
   host="localhost", port="5432",
   dbname="postgres", user="postgres", password="12345678")
df = pd.read_sql("SELECT * FROM public.idbi_c;", conn)
print(df)
conn.close()