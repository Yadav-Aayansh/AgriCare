# AgriCare/server/utils/otp.py

from email.message import EmailMessage
import random, string
from server.utils.redis import redis
from fastapi import BackgroundTasks, HTTPException
from server.config import Config
import aiosmtplib

def generate_otp(length: int = 6) -> str:
    return ''.join(random.choices(string.digits, k=length))

async def check_rate_limit(email: str) -> str:
    # Rate Limit
    otp_key = f"otp:{email}"
    count_key = f"otp_count:{email}"
    print("ye")
    otp_count = await redis.get(count_key)

    if otp_count and int(otp_count) >= 3:
        ttl = await redis.ttl(count_key)
        raise HTTPException(status_code=429, detail=f"OTP limit exceeded. Try again in {ttl // 60} minutes.")
    
    # OTP Logic
    otp = generate_otp()
    await redis.setex(otp_key, 3600, otp)

    await redis.incr(count_key)
    if otp_count is None:
        await redis.expire(count_key, 3600)

    return otp

async def send_otp_to_email(email: str, otp: str):
    message = EmailMessage()
    message["From"] = f"{Config.EMAIL_NAME} <{Config.EMAIL_USERNAME}>"
    message["To"] = email
    message["Subject"] = "Your AgriCare OTP"
    message.set_content(f"Your OTP is: {otp}. It will expire in 1 hour.")

    await aiosmtplib.send(
        message,
        hostname=Config.SMTP_HOST,
        port=Config.SMTP_PORT,
        # start_tls=True,
        username=Config.EMAIL_USERNAME,
        password=Config.EMAIL_PASSWORD
    )


async def verify_email_otp(email: str, otp: str) -> bool:
    otp_key = f"otp:{email}"
    saved_otp = await redis.get(otp_key)

    if saved_otp is None:
        return False
    
    if saved_otp == otp:
        await redis.delete(otp_key)
        return True
    
    return False