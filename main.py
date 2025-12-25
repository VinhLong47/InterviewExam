from fastapi import FastAPI, Depends, HTTPException
from database import get_connection
from auth import get_current_user
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


@app.get("/landowners")
def get_landowners(user=Depends(get_current_user)):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM LandOwners")
    data = cursor.fetchall()
    conn.close()
    return data


class LandOwnerCreate(BaseModel):
    name: str
    phone: str
    email: str
    address: str
    note: str


@app.post("/landowners")
def create_landowner(
    landowner: LandOwnerCreate,
    user=Depends(get_current_user)
):
    if user["Role"] != "Admin":
        raise HTTPException(status_code=403, detail="Admin only")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO LandOwners (Name, Phone, Email, Address, Note)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            landowner.name,
            landowner.phone,
            landowner.email,
            landowner.address,
            landowner.note,
        )
    )

    conn.commit()
    cursor.close()
    conn.close()

    return {"message": "Landowner created successfully"}


class LandOwnerUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    note: Optional[str] = None


@app.put("/landowners/{landowner_id}")
def update_landowner(
    landowner_id: int,
    landowner: LandOwnerUpdate,
    user=Depends(get_current_user)
):
    if user["Role"] != "Admin":
        raise HTTPException(status_code=403, detail="Admin only")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE LandOwners
        SET
            Name = %s,
            Phone = %s,
            Email = %s,
            Address = %s,
            Note = %s
        WHERE Id = %s
        """,
        (
            landowner.name,
            landowner.phone,
            landowner.email,
            landowner.address,
            landowner.note,
            landowner_id,
        )
    )

    if cursor.rowcount == 0:
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Landowner not found")

    conn.commit()
    cursor.close()
    conn.close()

    return {"message": "Landowner updated successfully"}


@app.delete("/landowners/{landowner_id}")
def delete_landowner(
    landowner_id: int,
    user=Depends(get_current_user)
):
    if user["Role"] != "Admin":
        raise HTTPException(status_code=403, detail="Admin only")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM LandOwners WHERE Id = %s",
        (landowner_id,)
    )

    if cursor.rowcount == 0:
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Landowner not found")

    conn.commit()
    cursor.close()
    conn.close()

    return {"message": "Landowner deleted successfully"}


@app.get("/forestareas")
def get_forest_areas(user=Depends(get_current_user)):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT fa.*, lo.Name AS LandOwnerName
        FROM ForestAreas fa
        JOIN LandOwners lo ON fa.LandOwnerId = lo.Id
    """)
    data = cursor.fetchall()
    conn.close()
    return data
