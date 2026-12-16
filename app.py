from fastapi import FastAPI
app=FastAPI(title='build')
@app.get('/api/health')
def h(): return {'status':'ok','node':'build'}
