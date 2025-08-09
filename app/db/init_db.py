import logging
from tenacity import after_log, before_log, retry, stop_after_attempt, wait_fixed
from sqlalchemy import text

from app import crud
from app.schemas import role as role_schema
from app.schemas import employee as employee_schema
from app.core.config import settings

from app.db.session import SessionLocal, engine
from app.db import base

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

max_tries = 60 * 5  # 5 minutes
wait_seconds = 1

@retry(
    stop=stop_after_attempt(max_tries),
    wait=wait_fixed(wait_seconds),
    before=before_log(logger, logging.INFO),
    after=after_log(logger, logging.WARN),
)
def check_db_connection(db: SessionLocal) -> None:
    try:
        db.execute(text("SELECT 1"))
    except Exception as e:
        logger.error(e)
        raise e

def create_tables():
    logger.info("Creating tables...")
    try:
        base.Base.metadata.create_all(bind=engine)
        logger.info("Tables created successfully.")
    except Exception as e:
        logger.error(f"Table creation failed: {e}")
        raise

def init_initial_data() -> None:
    db = SessionLocal()
    
    logger.info("Waiting for database to be available...")
    check_db_connection(db)
    logger.info("Database is available.")

    create_tables()

    logger.info("Creating initial data...")
    admin_role = crud.role.get_by_name(db, name="Admin")
    if not admin_role:
        role_in = role_schema.RoleCreate(role_name="Admin", description="Full access administrator")
        admin_role = crud.role.create(db, obj_in=role_in)
        logger.info("Created Admin role")

    user = crud.employee.get_by_email(db, email=settings.FIRST_SUPERUSER_EMAIL)
    if not user:
        user_in = employee_schema.EmployeeCreate(
            email=settings.FIRST_SUPERUSER_EMAIL,
            password=settings.FIRST_SUPERUSER_PASSWORD,
            first_name="Admin",
            last_name="User",
            role_id=admin_role.id
        )
        user = crud.employee.create(db, obj_in=user_in)
        logger.info("Created first superuser")
    else:
        logger.info("Superuser already exists, skipping creation")
    
    logger.info("Initial data creation complete.")
    db.close()