from app import create_app 
from extensions import db

app = create_app()

@app.cli.command("init-db")
def init_db():

    db.create_all()
    print("Database tables created.")


if __name__ == "__main__":
    app.run(debug=True)