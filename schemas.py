from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_premium: Optional[int]=None
    height_cm: Optional[float]=None
    activity_level: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    macro_ratios_json: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_premium: Optional[int]=None
    height_cm: Optional[float]=None
    activity_level: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    macro_ratios_json: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    serving_size_g: Optional[float]=None
    user_id: Optional[int]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carbs_g: Optional[float]=None
    created_at: Optional[Any]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    serving_size_g: Optional[float]=None
    user_id: Optional[int]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carbs_g: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[float]=None
    created_at: Optional[Any]=None


class ReadLogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class WeightLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    water_ml: Optional[int]=None
    created_at: Optional[Any]=None


class ReadWeightLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    water_ml: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RecipesIngredients(BaseModel):
    recipe_id: int
    ingredient_food_id: int
    quantity_g: Optional[float]=None
    created_at: Optional[Any]=None


class ReadRecipesIngredients(BaseModel):
    recipe_id: int
    ingredient_food_id: int
    quantity_g: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    plan_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[float]=None
    created_at: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    plan_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostWeightLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    water_ml: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutWeightLogsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    log_date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    water_ml: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_premium: Optional[int]=None
    height_cm: Optional[Any]=None
    activity_level: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    macro_ratios_json: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_premium: Optional[int]=None
    height_cm: Optional[Any]=None
    activity_level: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    macro_ratios_json: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    serving_size_g: Optional[Any]=None
    user_id: Optional[int]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    serving_size_g: Optional[Any]=None
    user_id: Optional[int]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLogEntriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    log_date: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesIngredientsRecipeId(BaseModel):
    recipe_id: Optional[int]=None
    ingredient_food_id: Optional[int]=None
    quantity_g: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    plan_date: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    plan_date: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    log_date: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipesIngredients(BaseModel):
    recipe_id: Optional[int]=None
    ingredient_food_id: Optional[int]=None
    quantity_g: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
