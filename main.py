from fastapi import FastAPI


app = FastAPI(title="Ecommerce AI Backend")


@app.get("/")
def read_root():
    return {"message": "Ecommerce AI Backend is running"}
