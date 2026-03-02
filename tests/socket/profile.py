from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class Item(Base):
    __tablename__ = 'items'
    id = Column(Integer, primary_key=True)
    name = Column(String)

# Create a database connection
engine = create_engine('sqlite:///a.db')
Session = sessionmaker(bind=engine)

# List of names to filter by
name_list = ["Item1", "Item2", "Item3"]

# Create a session
session = Session()

# Query items whose names are in the name_list
items = session.query(Item).filter(Item.name.in_(name_list)).all()

# Print the queried items
for item in items:
    print(item.name)

# Close the session
session.close()
