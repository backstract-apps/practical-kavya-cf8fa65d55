from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_profiles(db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(db: Session, id: int):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def get_dietary_restrictions(db: Session):

    query = db.query(models.DietaryRestrictions)

    dietary_restrictions_all = query.all()
    dietary_restrictions_all = (
        [new_data.to_dict() for new_data in dietary_restrictions_all]
        if dietary_restrictions_all
        else dietary_restrictions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dietary_restrictions_all": dietary_restrictions_all},
    }
    return res


async def get_meal_schedules(db: Session):

    query = db.query(models.MealSchedules)

    meal_schedules_all = query.all()
    meal_schedules_all = (
        [new_data.to_dict() for new_data in meal_schedules_all]
        if meal_schedules_all
        else meal_schedules_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_schedules_all": meal_schedules_all},
    }
    return res


async def post_dietary_restrictions(
    db: Session, raw_data: schemas.PostDietaryRestrictions
):
    name: str = raw_data.name
    type: str = raw_data.type
    is_allergy: int = raw_data.is_allergy
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "type": type,
        "created_at": created_at,
        "is_allergy": is_allergy,
    }
    new_dietary_restrictions = models.DietaryRestrictions(**record_to_be_added)
    db.add(new_dietary_restrictions)
    db.commit()
    db.refresh(new_dietary_restrictions)
    dietary_restrictions_inserted_record = new_dietary_restrictions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "dietary_restrictions_inserted_record": dietary_restrictions_inserted_record
        },
    }
    return res


async def delete_dietary_restrictions_id(db: Session, id: int):

    query = db.query(models.DietaryRestrictions)
    query = query.filter(and_(models.DietaryRestrictions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        dietary_restrictions_deleted = record_to_delete.to_dict()
    else:
        dietary_restrictions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dietary_restrictions_deleted": dietary_restrictions_deleted},
    }
    return res


async def get_meal_schedules_id(db: Session, id: int):

    query = db.query(models.MealSchedules)
    query = query.filter(and_(models.MealSchedules.id == id))

    meal_schedules_one = query.first()

    meal_schedules_one = (
        (
            meal_schedules_one.to_dict()
            if hasattr(meal_schedules_one, "to_dict")
            else vars(meal_schedules_one)
        )
        if meal_schedules_one
        else meal_schedules_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_schedules_one": meal_schedules_one},
    }
    return res


async def post_meal_schedules(db: Session, raw_data: schemas.PostMealSchedules):
    user_id: int = raw_data.user_id
    recipe_id: int = raw_data.recipe_id
    scheduled_date: datetime.date = convert_to_datetime(raw_data.scheduled_date)
    meal_type: str = raw_data.meal_type
    serving_multiplier: float = raw_data.serving_multiplier
    is_eaten: int = raw_data.is_eaten
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "is_eaten": is_eaten,
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "created_at": created_at,
        "scheduled_date": scheduled_date,
        "serving_multiplier": serving_multiplier,
    }
    new_meal_schedules = models.MealSchedules(**record_to_be_added)
    db.add(new_meal_schedules)
    db.commit()
    db.refresh(new_meal_schedules)
    meal_schedules_inserted_record = new_meal_schedules.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_schedules_inserted_record": meal_schedules_inserted_record},
    }
    return res


async def put_meal_schedules_id(db: Session, raw_data: schemas.PutMealSchedulesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    recipe_id: int = raw_data.recipe_id
    scheduled_date: datetime.date = convert_to_datetime(raw_data.scheduled_date)
    meal_type: str = raw_data.meal_type
    serving_multiplier: float = raw_data.serving_multiplier
    is_eaten: int = raw_data.is_eaten
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.MealSchedules)
    query = query.filter(and_(models.MealSchedules.id == id))
    meal_schedules_edited_record = query.first()

    if meal_schedules_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_eaten": is_eaten,
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "created_at": created_at,
            "scheduled_date": scheduled_date,
            "serving_multiplier": serving_multiplier,
        }.items():
            setattr(meal_schedules_edited_record, key, value)

        db.commit()
        db.refresh(meal_schedules_edited_record)

        meal_schedules_edited_record = (
            meal_schedules_edited_record.to_dict()
            if hasattr(meal_schedules_edited_record, "to_dict")
            else vars(meal_schedules_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_schedules_edited_record": meal_schedules_edited_record},
    }
    return res


async def get_ingredients_id(db: Session, id: int):

    query = db.query(models.Ingredients)
    query = query.filter(and_(models.Ingredients.id == id))

    ingredients_one = query.first()

    ingredients_one = (
        (
            ingredients_one.to_dict()
            if hasattr(ingredients_one, "to_dict")
            else vars(ingredients_one)
        )
        if ingredients_one
        else ingredients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ingredients_one": ingredients_one},
    }
    return res


async def post_profiles(db: Session, raw_data: schemas.PostProfiles):
    user_id: int = raw_data.user_id
    target_goal: str = raw_data.target_goal
    current_weight_kg: float = raw_data.current_weight_kg
    height_cm: int = raw_data.height_cm
    activity_level: str = raw_data.activity_level
    target_calories: int = raw_data.target_calories
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "height_cm": height_cm,
        "created_at": created_at,
        "target_goal": target_goal,
        "activity_level": activity_level,
        "target_calories": target_calories,
        "current_weight_kg": current_weight_kg,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(db: Session, raw_data: schemas.PutProfilesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    target_goal: str = raw_data.target_goal
    current_weight_kg: float = raw_data.current_weight_kg
    height_cm: int = raw_data.height_cm
    activity_level: str = raw_data.activity_level
    target_calories: int = raw_data.target_calories
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "height_cm": height_cm,
            "created_at": created_at,
            "target_goal": target_goal,
            "activity_level": activity_level,
            "target_calories": target_calories,
            "current_weight_kg": current_weight_kg,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()
        db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(db: Session, id: int):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def delete_meal_schedules_id(db: Session, id: int):

    query = db.query(models.MealSchedules)
    query = query.filter(and_(models.MealSchedules.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_schedules_deleted = record_to_delete.to_dict()
    else:
        meal_schedules_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_schedules_deleted": meal_schedules_deleted},
    }
    return res


async def get_recipes(db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def post_ingredients(db: Session, raw_data: schemas.PostIngredients):
    name: str = raw_data.name
    unit_of_measure: str = raw_data.unit_of_measure
    calories_per_unit: float = raw_data.calories_per_unit
    protein_per_unit: float = raw_data.protein_per_unit
    fat_per_unit: float = raw_data.fat_per_unit
    carbs_per_unit: float = raw_data.carbs_per_unit
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "fat_per_unit": fat_per_unit,
        "carbs_per_unit": carbs_per_unit,
        "unit_of_measure": unit_of_measure,
        "protein_per_unit": protein_per_unit,
        "calories_per_unit": calories_per_unit,
    }
    new_ingredients = models.Ingredients(**record_to_be_added)
    db.add(new_ingredients)
    db.commit()
    db.refresh(new_ingredients)
    ingredients_inserted_record = new_ingredients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ingredients_inserted_record": ingredients_inserted_record},
    }
    return res


async def put_ingredients_id(db: Session, raw_data: schemas.PutIngredientsId):
    id: int = raw_data.id
    name: str = raw_data.name
    unit_of_measure: str = raw_data.unit_of_measure
    calories_per_unit: float = raw_data.calories_per_unit
    protein_per_unit: float = raw_data.protein_per_unit
    fat_per_unit: float = raw_data.fat_per_unit
    carbs_per_unit: float = raw_data.carbs_per_unit
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Ingredients)
    query = query.filter(and_(models.Ingredients.id == id))
    ingredients_edited_record = query.first()

    if ingredients_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "fat_per_unit": fat_per_unit,
            "carbs_per_unit": carbs_per_unit,
            "unit_of_measure": unit_of_measure,
            "protein_per_unit": protein_per_unit,
            "calories_per_unit": calories_per_unit,
        }.items():
            setattr(ingredients_edited_record, key, value)

        db.commit()
        db.refresh(ingredients_edited_record)

        ingredients_edited_record = (
            ingredients_edited_record.to_dict()
            if hasattr(ingredients_edited_record, "to_dict")
            else vars(ingredients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ingredients_edited_record": ingredients_edited_record},
    }
    return res


async def delete_ingredients_id(db: Session, id: int):

    query = db.query(models.Ingredients)
    query = query.filter(and_(models.Ingredients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ingredients_deleted = record_to_delete.to_dict()
    else:
        ingredients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ingredients_deleted": ingredients_deleted},
    }
    return res


async def get_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def post_recipes(db: Session, raw_data: schemas.PostRecipes):
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    instructions: str = raw_data.instructions
    total_calories: int = raw_data.total_calories
    prep_time_minutes: int = convert_to_datetime(raw_data.prep_time_minutes)
    is_public: int = raw_data.is_public
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "is_public": is_public,
        "created_at": created_at,
        "instructions": instructions,
        "total_calories": total_calories,
        "prep_time_minutes": prep_time_minutes,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def put_recipes_id(db: Session, raw_data: schemas.PutRecipesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    instructions: str = raw_data.instructions
    total_calories: int = raw_data.total_calories
    prep_time_minutes: int = convert_to_datetime(raw_data.prep_time_minutes)
    is_public: int = raw_data.is_public
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "is_public": is_public,
            "created_at": created_at,
            "instructions": instructions,
            "total_calories": total_calories,
            "prep_time_minutes": prep_time_minutes,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()
        db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def delete_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def post_recipe_ingredients(db: Session, raw_data: schemas.PostRecipeIngredients):
    recipe_id: int = raw_data.recipe_id
    ingredient_id: int = raw_data.ingredient_id
    quantity: float = raw_data.quantity
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "quantity": quantity,
        "recipe_id": recipe_id,
        "created_at": created_at,
        "ingredient_id": ingredient_id,
    }
    new_recipe_ingredients = models.RecipeIngredients(**record_to_be_added)
    db.add(new_recipe_ingredients)
    db.commit()
    db.refresh(new_recipe_ingredients)
    recipe_ingredients_inserted_record = new_recipe_ingredients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "recipe_ingredients_inserted_record": recipe_ingredients_inserted_record
        },
    }
    return res


async def put_recipe_ingredients_recipe_id(
    db: Session, raw_data: schemas.PutRecipeIngredientsRecipeId
):
    recipe_id: int = raw_data.recipe_id
    ingredient_id: int = raw_data.ingredient_id
    quantity: float = raw_data.quantity
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))
    recipe_ingredients_edited_record = query.first()

    if recipe_ingredients_edited_record:
        for key, value in {
            "quantity": quantity,
            "recipe_id": recipe_id,
            "created_at": created_at,
            "ingredient_id": ingredient_id,
        }.items():
            setattr(recipe_ingredients_edited_record, key, value)

        db.commit()
        db.refresh(recipe_ingredients_edited_record)

        recipe_ingredients_edited_record = (
            recipe_ingredients_edited_record.to_dict()
            if hasattr(recipe_ingredients_edited_record, "to_dict")
            else vars(recipe_ingredients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_edited_record": recipe_ingredients_edited_record},
    }
    return res


async def post_user_restrictions(db: Session, raw_data: schemas.PostUserRestrictions):
    user_id: int = raw_data.user_id
    restriction_id: int = raw_data.restriction_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "created_at": created_at,
        "restriction_id": restriction_id,
    }
    new_user_restrictions = models.UserRestrictions(**record_to_be_added)
    db.add(new_user_restrictions)
    db.commit()
    db.refresh(new_user_restrictions)
    user_restrictions_inserted_record = new_user_restrictions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "user_restrictions_inserted_record": user_restrictions_inserted_record
        },
    }
    return res


async def delete_user_restrictions_user_id(db: Session, user_id: int):

    query = db.query(models.UserRestrictions)
    query = query.filter(and_(models.UserRestrictions.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_restrictions_deleted = record_to_delete.to_dict()
    else:
        user_restrictions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_restrictions_deleted": user_restrictions_deleted},
    }
    return res


async def get_dietary_restrictions_id(db: Session, id: int):

    query = db.query(models.DietaryRestrictions)
    query = query.filter(and_(models.DietaryRestrictions.id == id))

    dietary_restrictions_one = query.first()

    dietary_restrictions_one = (
        (
            dietary_restrictions_one.to_dict()
            if hasattr(dietary_restrictions_one, "to_dict")
            else vars(dietary_restrictions_one)
        )
        if dietary_restrictions_one
        else dietary_restrictions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dietary_restrictions_one": dietary_restrictions_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "status": status,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_ingredients(db: Session):

    query = db.query(models.Ingredients)

    ingredients_all = query.all()
    ingredients_all = (
        [new_data.to_dict() for new_data in ingredients_all]
        if ingredients_all
        else ingredients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ingredients_all": ingredients_all},
    }
    return res


async def get_recipe_ingredients(db: Session):

    query = db.query(models.RecipeIngredients)

    recipe_ingredients_all = query.all()
    recipe_ingredients_all = (
        [new_data.to_dict() for new_data in recipe_ingredients_all]
        if recipe_ingredients_all
        else recipe_ingredients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_all": recipe_ingredients_all},
    }
    return res


async def get_user_restrictions(db: Session):

    query = db.query(models.UserRestrictions)

    user_restrictions_all = query.all()
    user_restrictions_all = (
        [new_data.to_dict() for new_data in user_restrictions_all]
        if user_restrictions_all
        else user_restrictions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_restrictions_all": user_restrictions_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_dietary_restrictions_id(
    db: Session, raw_data: schemas.PutDietaryRestrictionsId
):
    id: int = raw_data.id
    name: str = raw_data.name
    type: str = raw_data.type
    is_allergy: int = raw_data.is_allergy
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.DietaryRestrictions)
    query = query.filter(and_(models.DietaryRestrictions.id == id))
    dietary_restrictions_edited_record = query.first()

    if dietary_restrictions_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "type": type,
            "created_at": created_at,
            "is_allergy": is_allergy,
        }.items():
            setattr(dietary_restrictions_edited_record, key, value)

        db.commit()
        db.refresh(dietary_restrictions_edited_record)

        dietary_restrictions_edited_record = (
            dietary_restrictions_edited_record.to_dict()
            if hasattr(dietary_restrictions_edited_record, "to_dict")
            else vars(dietary_restrictions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "dietary_restrictions_edited_record": dietary_restrictions_edited_record
        },
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_recipe_ingredients_recipe_id(db: Session, recipe_id: int):

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))

    recipe_ingredients_one = query.first()

    recipe_ingredients_one = (
        (
            recipe_ingredients_one.to_dict()
            if hasattr(recipe_ingredients_one, "to_dict")
            else vars(recipe_ingredients_one)
        )
        if recipe_ingredients_one
        else recipe_ingredients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_one": recipe_ingredients_one},
    }
    return res


async def get_user_restrictions_user_id(db: Session, user_id: int):

    query = db.query(models.UserRestrictions)
    query = query.filter(and_(models.UserRestrictions.user_id == user_id))

    user_restrictions_one = query.first()

    user_restrictions_one = (
        (
            user_restrictions_one.to_dict()
            if hasattr(user_restrictions_one, "to_dict")
            else vars(user_restrictions_one)
        )
        if user_restrictions_one
        else user_restrictions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_restrictions_one": user_restrictions_one},
    }
    return res


async def put_user_restrictions_user_id(
    db: Session, raw_data: schemas.PutUserRestrictionsUserId
):
    user_id: int = raw_data.user_id
    restriction_id: int = raw_data.restriction_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.UserRestrictions)
    query = query.filter(and_(models.UserRestrictions.user_id == user_id))
    user_restrictions_edited_record = query.first()

    if user_restrictions_edited_record:
        for key, value in {
            "user_id": user_id,
            "created_at": created_at,
            "restriction_id": restriction_id,
        }.items():
            setattr(user_restrictions_edited_record, key, value)

        db.commit()
        db.refresh(user_restrictions_edited_record)

        user_restrictions_edited_record = (
            user_restrictions_edited_record.to_dict()
            if hasattr(user_restrictions_edited_record, "to_dict")
            else vars(user_restrictions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_restrictions_edited_record": user_restrictions_edited_record},
    }
    return res


async def delete_recipe_ingredients_recipe_id(db: Session, recipe_id: int):

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipe_ingredients_deleted = record_to_delete.to_dict()
    else:
        recipe_ingredients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_deleted": recipe_ingredients_deleted},
    }
    return res
