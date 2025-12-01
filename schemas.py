from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[int]=None
    target_goal: Optional[str]=None
    current_weight_kg: Optional[float]=None
    height_cm: Optional[int]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    created_at: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[int]=None
    target_goal: Optional[str]=None
    current_weight_kg: Optional[float]=None
    height_cm: Optional[int]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Ingredients(BaseModel):
    name: Optional[str]=None
    unit_of_measure: Optional[str]=None
    calories_per_unit: Optional[float]=None
    protein_per_unit: Optional[float]=None
    fat_per_unit: Optional[float]=None
    carbs_per_unit: Optional[float]=None
    created_at: Optional[Any]=None


class ReadIngredients(BaseModel):
    name: Optional[str]=None
    unit_of_measure: Optional[str]=None
    calories_per_unit: Optional[float]=None
    protein_per_unit: Optional[float]=None
    fat_per_unit: Optional[float]=None
    carbs_per_unit: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[int]=None
    prep_time_minutes: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[int]=None
    prep_time_minutes: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RecipeIngredients(BaseModel):
    recipe_id: int
    ingredient_id: int
    quantity: Optional[float]=None
    created_at: Optional[Any]=None


class ReadRecipeIngredients(BaseModel):
    recipe_id: int
    ingredient_id: int
    quantity: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MealSchedules(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    scheduled_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    serving_multiplier: Optional[float]=None
    is_eaten: Optional[int]=None
    created_at: Optional[Any]=None


class ReadMealSchedules(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    scheduled_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    serving_multiplier: Optional[float]=None
    is_eaten: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class DietaryRestrictions(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    is_allergy: Optional[int]=None
    created_at: Optional[Any]=None


class ReadDietaryRestrictions(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    is_allergy: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class UserRestrictions(BaseModel):
    user_id: int
    restriction_id: int
    created_at: Optional[Any]=None


class ReadUserRestrictions(BaseModel):
    user_id: int
    restriction_id: int
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostDietaryRestrictions(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    is_allergy: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealSchedules(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    scheduled_date: Optional[Any]=None
    meal_type: Optional[str]=None
    serving_multiplier: Optional[Any]=None
    is_eaten: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealSchedulesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    scheduled_date: Optional[Any]=None
    meal_type: Optional[str]=None
    serving_multiplier: Optional[Any]=None
    is_eaten: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[int]=None
    target_goal: Optional[str]=None
    current_weight_kg: Optional[Any]=None
    height_cm: Optional[int]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    target_goal: Optional[str]=None
    current_weight_kg: Optional[Any]=None
    height_cm: Optional[int]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostIngredients(BaseModel):
    name: Optional[str]=None
    unit_of_measure: Optional[str]=None
    calories_per_unit: Optional[Any]=None
    protein_per_unit: Optional[Any]=None
    fat_per_unit: Optional[Any]=None
    carbs_per_unit: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutIngredientsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    unit_of_measure: Optional[str]=None
    calories_per_unit: Optional[Any]=None
    protein_per_unit: Optional[Any]=None
    fat_per_unit: Optional[Any]=None
    carbs_per_unit: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[int]=None
    prep_time_minutes: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[int]=None
    prep_time_minutes: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipeIngredients(BaseModel):
    recipe_id: Optional[int]=None
    ingredient_id: Optional[int]=None
    quantity: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipeIngredientsRecipeId(BaseModel):
    recipe_id: Optional[int]=None
    ingredient_id: Optional[int]=None
    quantity: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserRestrictions(BaseModel):
    user_id: Optional[int]=None
    restriction_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDietaryRestrictionsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    is_allergy: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserRestrictionsUserId(BaseModel):
    user_id: Optional[int]=None
    restriction_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDietaryRestrictionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_dietary_restrictions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealSchedulesIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_schedules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIngredientsIdQueryParams(BaseModel):
    """Query parameter validation for get_ingredients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealSchedulesIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_schedules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIngredientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ingredients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserRestrictionsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_restrictions_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetDietaryRestrictionsIdQueryParams(BaseModel):
    """Query parameter validation for get_dietary_restrictions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUserRestrictionsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_user_restrictions_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
