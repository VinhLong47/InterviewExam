from fastapi import Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from database import get_connection

security = HTTPBasic()


def get_current_user(credentials: HTTPBasicCredentials = Depends(security)):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM Users WHERE UserName=%s AND Password=%s",
        (credentials.username, credentials.password)
    )
    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")

    return user
