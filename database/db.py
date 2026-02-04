import aiosqlite
from typing import Optional
from .models import User

DB_PATH = "users.db"


async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                city TEXT,
                gender TEXT,
                style TEXT DEFAULT 'practical',
                morning_notify INTEGER DEFAULT 0,
                notify_time TEXT DEFAULT '07:00'
            )
        """)
        await db.commit()


async def get_user(user_id: int) -> Optional[User]:
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ) as cursor:
            row = await cursor.fetchone()
            if row:
                return User(
                    user_id=row["user_id"],
                    city=row["city"],
                    gender=row["gender"],
                    style=row["style"],
                    morning_notify=bool(row["morning_notify"]),
                    notify_time=row["notify_time"]
                )
            return None


async def save_user(user: User):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT INTO users (user_id, city, gender, style, morning_notify, notify_time)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                city = excluded.city,
                gender = excluded.gender,
                style = excluded.style,
                morning_notify = excluded.morning_notify,
                notify_time = excluded.notify_time
        """, (user.user_id, user.city, user.gender, user.style, 
              int(user.morning_notify), user.notify_time))
        await db.commit()


async def update_user_field(user_id: int, field: str, value):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(f"UPDATE users SET {field} = ? WHERE user_id = ?", (value, user_id))
        await db.commit()


async def get_users_for_notification(time: str) -> list[User]:
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute(
            "SELECT * FROM users WHERE morning_notify = 1 AND notify_time = ? AND city IS NOT NULL",
            (time,)
        ) as cursor:
            rows = await cursor.fetchall()
            return [User(
                user_id=row["user_id"],
                city=row["city"],
                gender=row["gender"],
                style=row["style"],
                morning_notify=True,
                notify_time=row["notify_time"]
            ) for row in rows]