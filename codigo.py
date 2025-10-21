from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse
import qrcode
import io

app = FastAPI()

@app.get("/qr")
def generate_qr(data: str = Query(..., description="Texto o URL para generar el código QR")):
    
    qr = qrcode.make(data)

   
    buffer = io.BytesIO()
    qr.save(buffer, format="PNG")
    buffer.seek(0)

    
    return StreamingResponse(buffer, media_type="image/png")
