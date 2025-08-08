from app.db.session import SessionLocal
from app.db.models.course import Course

def seed_courses():
    db = SessionLocal()
    titles = [
        "Python Dasturlash", "Web Dasturlash", "Mobil Ilovalar",
        "AI asoslari", "Ma'lumotlar Tahlili", "Django Framework",
        "FastAPI Kirish", "Telegram Bot Yaratish", "SQL Asoslari", "Git va GitHub"
    ]
    for title in titles:
        if not db.query(Course).filter(Course.title == title).first():
            db.add(Course(title=title, description="Tavsif mavjud emas"))
    db.commit()
    db.close()

if __name__ == "__main__":
    seed_courses()
