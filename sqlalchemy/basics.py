from sqlalchemy import create_engine, text

engine = create_engine('sqlite:///mydb.db', echo=True)

conn = engine.connect()
conn.execute(text("CREATE TABLE IF NOT EXISTS people (name str, age int)"))
conn.commit()


from sqlalchemy.orm import Session 

session = Session(engine)
session.execute(text('INSERT INTO people (name, age) VALUES ("Pritam", 23)'))
session.commit()

