from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/library"
# DATABASE_URL ="postgresql+psycopg2://library_management_uc46_user:qZ0Bg8MQBcFLOsiR7XKUfCAR00JZMkSI@dpg-dcce1tuq1p3s73fs6tdg-a.oregon-postgres.render.com/student_management_uc46"
engine = create_engine(DATABASE_URL)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


