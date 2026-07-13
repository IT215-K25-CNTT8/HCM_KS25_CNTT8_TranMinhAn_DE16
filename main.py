from fastapi import FastAPI

app = FastAPI()

@app.get("/heathy", tags:heathy[]):
def heathy {
    "messenger" : "API đang chạy"
}