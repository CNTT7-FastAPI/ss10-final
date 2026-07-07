from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
# Cấu hình kết nối database
# Tải pip3 install sqlalchemy
# 1: Connection string
# Tạo biến lưu trữ đường dẫn chỉ vào MYSQL
DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/school_db"

# 2: Cấu hình engine -> Bộ điều phối kết nối vật lý (Connection Pool)
engine = create_engine(DATABASE_URL)

# 3: khởi tạo các đối tượng Database Session riêng biệt cho từng request.
SessionLocal = sessionmaker(
    autoflush=False,
    bind=engine,
    autocommit = False,
)
# Khai bao base class de dinh nghia model
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()