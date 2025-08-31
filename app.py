import uvicorn 
from fastapi import FastAPI


app = FastAPI()

@app.get('/')
async def main():
    return '123'

if __name__ == '__main__':
    uvicorn.run(app=app,host='0.0.0.0',port=8081)