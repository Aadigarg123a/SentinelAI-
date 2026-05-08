from fastapi import FastAPI
app=FastAPI(title='SentinelAI')

@app.get('/')
def root(): return {'message':'SentinelAI API running'}
