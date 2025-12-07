from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from controller.auth_controller import router as auth_router
from controller.account_controller import router as account_router
from controller.employee_controller import router as employee_router
from controller.product_controller import router as product_router
from controller.table_controller import router as table_router
from controller.order_controller import router as order_router
from controller.dashboard_controller import router as dashboard_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(account_router)
app.include_router(employee_router)
app.include_router(product_router)
app.include_router(table_router)
app.include_router(order_router)
app.include_router(dashboard_router)
@app.get("/")
def root():
    return {"message": "Backend is running 🔥"}
