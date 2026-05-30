from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from router.dashboard import router as dashboard_router
from router.investors import router as investors_router
from router.mutual_funds import router as mutual_funds_router
from router.transactions import router as transactions_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Mutual Fund Dashboard API",
    description="API for mutual fund transaction analytics",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard_router)
app.include_router(investors_router)
app.include_router(mutual_funds_router)
app.include_router(transactions_router)


@app.get("/", tags=["Root"])
def read_root():
    return {
        "message": "Mutual Fund Dashboard API",
        "docs": "/docs",
        "endpoints": {
            "investor_purchases": "/api/dashboard/investor-purchases",
            "fund_purchases": "/api/dashboard/fund-purchases",
            "investors": "/api/dashboard/investors",
            "funds_summary": "/api/dashboard/funds/summary",
        },
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}