from fastapi import FastAPI
import uvicorn
from starlette.responses import RedirectResponse

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from src.api.campaigns import router as campaigns_router

app = FastAPI()
app.include_router(campaigns_router)

@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", reload=True)
