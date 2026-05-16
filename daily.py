from datetime import datetime, timedelta

DAILY_REWARDS = [10, 20, 30, 40, 50, 60, 70]

async def claim_daily(user_id):

    async with aiosqlite.connect("starpin.db") as db:

        user = await db.execute_fetchone(
            "SELECT last_daily, daily_day FROM users WHERE user_id = ?",
            (user_id,)
        )

        last_daily = user[0]
        day = user[1]

        now = datetime.now()

        if last_daily:
            last_daily = datetime.fromisoformat(last_daily)

            if now - last_daily < timedelta(days=1):
                return None

        reward = DAILY_REWARDS[day]

        next_day = day + 1

        if next_day >= 7:
            next_day = 0

        await db.execute(
            "UPDATE users SET coins = coins + ?, daily_day = ?, last_daily = ? WHERE user_id = ?",
            (reward, next_day, now.isoformat(), user_id)
        )

        await db.commit()

        return reward
