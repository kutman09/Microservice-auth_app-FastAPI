from fastapi import FastAPI
from mysite.api import users, auth
import uvicorn
from mysite.admin.setup import setup_admin

auth_app = FastAPI(title='Auth service')
auth_app.include_router(users.user_router)
auth_app.include_router(auth.auth_router)
setup_admin(auth_app)

if __name__ == '__main__':
    uvicorn.run(auth_app, host='127.0.0.1', port=8000)