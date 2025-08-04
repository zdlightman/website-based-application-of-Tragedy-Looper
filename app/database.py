from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, ForeignKey, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

# Create database engine
DATABASE_URL = "sqlite:///tragedy_looper.db"
engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class Character(Base):
    """Character table to store character card information"""
    __tablename__ = "characters"
    
    id = Column(Integer, primary_key=True, index=True)
    character_number = Column(Integer, unique=True, nullable=False)  # 1-38
    english_name = Column(String(100), nullable=False)
    chinese_name = Column(String(100), nullable=False)
    front_image_path = Column(String(255), nullable=False)
    back_image_path = Column(String(255), nullable=False)
    character_ability = Column(Text, nullable=True)  # Will be filled later
    character_description = Column(Text, nullable=True)  # Will be filled later
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    attributes = relationship("CharacterAttribute", back_populates="character")
    abilities = relationship("CharacterAbility", back_populates="character")

class CharacterAttribute(Base):
    """Character attributes table for flexible attribute storage"""
    __tablename__ = "character_attributes"
    
    id = Column(Integer, primary_key=True, index=True)
    character_id = Column(Integer, ForeignKey("characters.id"), nullable=False)
    attribute_name = Column(String(100), nullable=False)  # e.g., "role", "location", "status"
    attribute_value = Column(Text, nullable=False)  # The actual value
    attribute_type = Column(String(50), default="string")  # string, integer, boolean, json
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    character = relationship("Character", back_populates="attributes")

class CharacterAbility(Base):
    """Character abilities table for detailed ability information"""
    __tablename__ = "character_abilities"
    
    id = Column(Integer, primary_key=True, index=True)
    character_id = Column(Integer, ForeignKey("characters.id"), nullable=False)
    ability_name = Column(String(100), nullable=False)  # e.g., "investigation", "protection"
    ability_description = Column(Text, nullable=False)
    ability_cost = Column(String(50), nullable=True)  # e.g., "1 goodwill", "free"
    ability_type = Column(String(50), nullable=True)  # e.g., "action", "passive", "once_per_loop"
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    character = relationship("Character", back_populates="abilities")

# Create all tables
def create_tables():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)

# Database session dependency
def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Initialize database with character data
def initialize_character_database():
    """Initialize the database with character data from the renamed files"""
    db = SessionLocal()
    
    try:
        # Check if characters already exist
        existing_count = db.query(Character).count()
        if existing_count > 0:
            print(f"Database already contains {existing_count} characters. Skipping initialization.")
            return
        
        characters_dir = "download/pic/Images/characters"
        if not os.path.exists(characters_dir):
            print(f"Characters directory not found: {characters_dir}")
            return
        
        # Get all character files
        character_files = [f for f in os.listdir(characters_dir) if f.endswith('.png')]
        character_files.sort()
        
        # Group by character number
        character_groups = {}
        for filename in character_files:
            # Parse filename: "1. AI front.png" -> number=1, name="AI", side="front"
            parts = filename.replace('.png', '').split('. ')
            if len(parts) == 2:
                number_part, rest = parts
                try:
                    character_number = int(number_part)
                    name_side = rest.split(' ')
                    if len(name_side) >= 2:
                        english_name = ' '.join(name_side[:-1])  # Everything except last part
                        side = name_side[-1]  # Last part is "front" or "back"
                        
                        if character_number not in character_groups:
                            character_groups[character_number] = {}
                        
                        character_groups[character_number][side] = filename
                except ValueError:
                    continue
        
        # Create character records
        for character_number, files in character_groups.items():
            if 'front' in files and 'back' in files:
                front_file = files['front']
                back_file = files['back']
                
                # Extract English name from front file
                english_name = front_file.split('. ')[1].split(' front')[0]
                
                # Create character record
                character = Character(
                    character_number=character_number,
                    english_name=english_name,
                    chinese_name="",  # Will be filled later if needed
                    front_image_path=f"static/images/characters/{front_file}",
                    back_image_path=f"static/images/characters/{back_file}",
                    character_ability="",  # Will be filled later
                    character_description=""  # Will be filled later
                )
                
                db.add(character)
                print(f"Added character {character_number}: {english_name}")
        
        db.commit()
        print(f"Successfully initialized database with {len(character_groups)} characters")
        
    except Exception as e:
        print(f"Error initializing database: {e}")
        db.rollback()
    finally:
        db.close()

# Utility functions
def get_character_by_number(db, character_number):
    """Get character by number"""
    return db.query(Character).filter(Character.character_number == character_number).first()

def get_all_characters(db):
    """Get all characters"""
    return db.query(Character).filter(Character.is_active == True).order_by(Character.character_number).all()

def update_character_ability(db, character_number, ability_text):
    """Update character ability"""
    character = get_character_by_number(db, character_number)
    if character:
        character.character_ability = ability_text
        character.updated_at = datetime.utcnow()
        db.commit()
        return True
    return False

def add_character_attribute(db, character_number, attribute_name, attribute_value, attribute_type="string"):
    """Add or update character attribute"""
    character = get_character_by_number(db, character_number)
    if character:
        # Check if attribute already exists
        existing_attr = db.query(CharacterAttribute).filter(
            CharacterAttribute.character_id == character.id,
            CharacterAttribute.attribute_name == attribute_name
        ).first()
        
        if existing_attr:
            existing_attr.attribute_value = attribute_value
            existing_attr.attribute_type = attribute_type
        else:
            new_attr = CharacterAttribute(
                character_id=character.id,
                attribute_name=attribute_name,
                attribute_value=attribute_value,
                attribute_type=attribute_type
            )
            db.add(new_attr)
        
        db.commit()
        return True
    return False

if __name__ == "__main__":
    # Create tables and initialize database
    create_tables()
    initialize_character_database() 