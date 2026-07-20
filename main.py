from fastapi import FastAPI, UploadFile, File
from dotenv import load_dotenv
from tryon import virtual_tryon

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Virtual Try-On API is running 🚀"}


@app.post("/tryon/")
async def try_on(
    person: UploadFile = File(...),
    cloth: UploadFile = File(...)
):
    try:
        # Directly pass file objects (no saving)
        # result = virtual_tryon(person.file, cloth.file)
        person_bytes = await person.read()
        cloth_bytes = await cloth.read()

        result = virtual_tryon(person_bytes, cloth_bytes)

        if not result:
            return {"success": False, "error": "Try-on failed"}

        return {
            "success": True,
            "output": result
        }

    except Exception as e:
        return {"success": False, "error": str(e)}