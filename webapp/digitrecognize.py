from fastapi import FastAPI
from fastapi import Request
from prediction_pipeline import predict_number
app = FastAPI()

@app.get("/")
async def read_root():
    return {'result':"hello world"}

@app.post("/predict")
async def post_value(request:Request):
    data =  await request.json()
    input_data = data.get("input_data")
    result = predict_number(input_data)
    return {"result":int(result)}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=8000)