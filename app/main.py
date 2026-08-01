from  fastapi import FastAPI
app = FastAPI(
    title="Account Management SAAS",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Welcome to the Account Management SAAS API!"}