# AgriCare/server/utils/firebase.py

import os
import firebase_admin
from firebase_admin import auth
from fastapi import HTTPException


if not firebase_admin._apps:
    firebase_admin.initialize_app()


def create_firebase_custom_token(uid: str) -> str:
    try:
        custom_token = auth.create_custom_token(uid)
        return custom_token
    except Exception as e:
       raise HTTPException(status_code=500, detail=f"Error creating firebase token{e}")
