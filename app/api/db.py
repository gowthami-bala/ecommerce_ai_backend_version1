from sqlalchemy import text

@app.get("/health")
def health_check():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))

        return {
            print("Database connection successful")
            "status": "success",
            "database": "connected"
        }

    except Exception as e:
        return {
            print("Database connection failed:", str(e))
            "status": "failed",
            "error": str(e)
        }

