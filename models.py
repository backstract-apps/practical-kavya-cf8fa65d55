from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Profiles(Base):
    __tablename__ = 'profiles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    target_goal = Column(String, primary_key=False )
    current_weight_kg = Column(Float, primary_key=False )
    height_cm = Column(Integer, primary_key=False )
    activity_level = Column(String, primary_key=False )
    target_calories = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Ingredients(Base):
    __tablename__ = 'ingredients'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    unit_of_measure = Column(String, primary_key=False )
    calories_per_unit = Column(Float, primary_key=False )
    protein_per_unit = Column(Float, primary_key=False )
    fat_per_unit = Column(Float, primary_key=False )
    carbs_per_unit = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Recipes(Base):
    __tablename__ = 'recipes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    instructions = Column(String, primary_key=False )
    total_calories = Column(Integer, primary_key=False )
    prep_time_minutes = Column(Integer, primary_key=False )
    is_public = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class RecipeIngredients(Base):
    __tablename__ = 'recipe_ingredients'
    recipe_id = Column(Integer, primary_key=True )
    ingredient_id = Column(Integer, primary_key=True )
    quantity = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class MealSchedules(Base):
    __tablename__ = 'meal_schedules'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    recipe_id = Column(Integer, primary_key=False )
    scheduled_date = Column(Date, primary_key=False )
    meal_type = Column(String, primary_key=False )
    serving_multiplier = Column(Float, primary_key=False )
    is_eaten = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class DietaryRestrictions(Base):
    __tablename__ = 'dietary_restrictions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    type = Column(String, primary_key=False )
    is_allergy = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class UserRestrictions(Base):
    __tablename__ = 'user_restrictions'
    user_id = Column(Integer, primary_key=True )
    restriction_id = Column(Integer, primary_key=True )
    created_at = Column(DateTime, primary_key=False )


