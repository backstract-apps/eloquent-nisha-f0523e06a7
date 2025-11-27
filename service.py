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


async def get_meal_plans(db: Session):

    query = db.query(models.MealPlans)

    meal_plans_all = query.all()
    meal_plans_all = (
        [new_data.to_dict() for new_data in meal_plans_all]
        if meal_plans_all
        else meal_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_all": meal_plans_all},
    }
    return res


async def get_weight_logs(db: Session):

    query = db.query(models.WeightLogs)

    weight_logs_all = query.all()
    weight_logs_all = (
        [new_data.to_dict() for new_data in weight_logs_all]
        if weight_logs_all
        else weight_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weight_logs_all": weight_logs_all},
    }
    return res


async def get_log_entries(db: Session):

    query = db.query(models.LogEntries)

    log_entries_all = query.all()
    log_entries_all = (
        [new_data.to_dict() for new_data in log_entries_all]
        if log_entries_all
        else log_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_all": log_entries_all},
    }
    return res


async def post_weight_logs(db: Session, raw_data: schemas.PostWeightLogs):
    user_id: int = raw_data.user_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    weight_kg: float = raw_data.weight_kg
    water_ml: int = raw_data.water_ml
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "log_date": log_date,
        "water_ml": water_ml,
        "weight_kg": weight_kg,
        "created_at": created_at,
    }
    new_weight_logs = models.WeightLogs(**record_to_be_added)
    db.add(new_weight_logs)
    db.commit()
    db.refresh(new_weight_logs)
    weight_logs_inserted_record = new_weight_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weight_logs_inserted_record": weight_logs_inserted_record},
    }
    return res


async def put_weight_logs_id(db: Session, raw_data: schemas.PutWeightLogsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    weight_kg: float = raw_data.weight_kg
    water_ml: int = raw_data.water_ml
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.WeightLogs)
    query = query.filter(and_(models.WeightLogs.id == id))
    weight_logs_edited_record = query.first()

    if weight_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "log_date": log_date,
            "water_ml": water_ml,
            "weight_kg": weight_kg,
            "created_at": created_at,
        }.items():
            setattr(weight_logs_edited_record, key, value)

        db.commit()
        db.refresh(weight_logs_edited_record)

        weight_logs_edited_record = (
            weight_logs_edited_record.to_dict()
            if hasattr(weight_logs_edited_record, "to_dict")
            else vars(weight_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weight_logs_edited_record": weight_logs_edited_record},
    }
    return res


async def delete_weight_logs_id(db: Session, id: int):

    query = db.query(models.WeightLogs)
    query = query.filter(and_(models.WeightLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        weight_logs_deleted = record_to_delete.to_dict()
    else:
        weight_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weight_logs_deleted": weight_logs_deleted},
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_premium: int = raw_data.is_premium
    height_cm: float = raw_data.height_cm
    activity_level: str = raw_data.activity_level
    daily_calorie_target: int = raw_data.daily_calorie_target
    macro_ratios_json: str = raw_data.macro_ratios_json
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "height_cm": height_cm,
        "created_at": created_at,
        "is_premium": is_premium,
        "password_hash": password_hash,
        "activity_level": activity_level,
        "macro_ratios_json": macro_ratios_json,
        "daily_calorie_target": daily_calorie_target,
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
    is_premium: int = raw_data.is_premium
    height_cm: float = raw_data.height_cm
    activity_level: str = raw_data.activity_level
    daily_calorie_target: int = raw_data.daily_calorie_target
    macro_ratios_json: str = raw_data.macro_ratios_json
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "height_cm": height_cm,
            "created_at": created_at,
            "is_premium": is_premium,
            "password_hash": password_hash,
            "activity_level": activity_level,
            "macro_ratios_json": macro_ratios_json,
            "daily_calorie_target": daily_calorie_target,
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


async def get_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    food_items_one = query.first()

    food_items_one = (
        (
            food_items_one.to_dict()
            if hasattr(food_items_one, "to_dict")
            else vars(food_items_one)
        )
        if food_items_one
        else food_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_one": food_items_one},
    }
    return res


async def post_food_items(db: Session, raw_data: schemas.PostFoodItems):
    name: str = raw_data.name
    serving_size_g: float = raw_data.serving_size_g
    user_id: int = raw_data.user_id
    calories: float = raw_data.calories
    protein_g: float = raw_data.protein_g
    fat_g: float = raw_data.fat_g
    carbs_g: float = raw_data.carbs_g
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "fat_g": fat_g,
        "carbs_g": carbs_g,
        "user_id": user_id,
        "calories": calories,
        "protein_g": protein_g,
        "created_at": created_at,
        "serving_size_g": serving_size_g,
    }
    new_food_items = models.FoodItems(**record_to_be_added)
    db.add(new_food_items)
    db.commit()
    db.refresh(new_food_items)
    food_items_inserted_record = new_food_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_inserted_record": food_items_inserted_record},
    }
    return res


async def put_food_items_id(db: Session, raw_data: schemas.PutFoodItemsId):
    id: int = raw_data.id
    name: str = raw_data.name
    serving_size_g: float = raw_data.serving_size_g
    user_id: int = raw_data.user_id
    calories: float = raw_data.calories
    protein_g: float = raw_data.protein_g
    fat_g: float = raw_data.fat_g
    carbs_g: float = raw_data.carbs_g
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))
    food_items_edited_record = query.first()

    if food_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "fat_g": fat_g,
            "carbs_g": carbs_g,
            "user_id": user_id,
            "calories": calories,
            "protein_g": protein_g,
            "created_at": created_at,
            "serving_size_g": serving_size_g,
        }.items():
            setattr(food_items_edited_record, key, value)

        db.commit()
        db.refresh(food_items_edited_record)

        food_items_edited_record = (
            food_items_edited_record.to_dict()
            if hasattr(food_items_edited_record, "to_dict")
            else vars(food_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_edited_record": food_items_edited_record},
    }
    return res


async def delete_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_items_deleted = record_to_delete.to_dict()
    else:
        food_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_deleted": food_items_deleted},
    }
    return res


async def get_food_items(db: Session):

    query = db.query(models.FoodItems)

    food_items_all = query.all()
    food_items_all = (
        [new_data.to_dict() for new_data in food_items_all]
        if food_items_all
        else food_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_all": food_items_all},
    }
    return res


async def put_log_entries_id(db: Session, raw_data: schemas.PutLogEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    food_item_id: int = raw_data.food_item_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    meal_type: str = raw_data.meal_type
    quantity_g: float = raw_data.quantity_g
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))
    log_entries_edited_record = query.first()

    if log_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "log_date": log_date,
            "meal_type": meal_type,
            "created_at": created_at,
            "quantity_g": quantity_g,
            "food_item_id": food_item_id,
        }.items():
            setattr(log_entries_edited_record, key, value)

        db.commit()
        db.refresh(log_entries_edited_record)

        log_entries_edited_record = (
            log_entries_edited_record.to_dict()
            if hasattr(log_entries_edited_record, "to_dict")
            else vars(log_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_edited_record": log_entries_edited_record},
    }
    return res


async def delete_log_entries_id(db: Session, id: int):

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        log_entries_deleted = record_to_delete.to_dict()
    else:
        log_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_deleted": log_entries_deleted},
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


async def get_recipes_ingredients(db: Session):

    query = db.query(models.RecipesIngredients)

    recipes_ingredients_all = query.all()
    recipes_ingredients_all = (
        [new_data.to_dict() for new_data in recipes_ingredients_all]
        if recipes_ingredients_all
        else recipes_ingredients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_ingredients_all": recipes_ingredients_all},
    }
    return res


async def put_recipes_ingredients_recipe_id(
    db: Session, raw_data: schemas.PutRecipesIngredientsRecipeId
):
    recipe_id: int = raw_data.recipe_id
    ingredient_food_id: int = raw_data.ingredient_food_id
    quantity_g: float = raw_data.quantity_g
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.RecipesIngredients)
    query = query.filter(and_(models.RecipesIngredients.recipe_id == recipe_id))
    recipes_ingredients_edited_record = query.first()

    if recipes_ingredients_edited_record:
        for key, value in {
            "recipe_id": recipe_id,
            "created_at": created_at,
            "quantity_g": quantity_g,
            "ingredient_food_id": ingredient_food_id,
        }.items():
            setattr(recipes_ingredients_edited_record, key, value)

        db.commit()
        db.refresh(recipes_ingredients_edited_record)

        recipes_ingredients_edited_record = (
            recipes_ingredients_edited_record.to_dict()
            if hasattr(recipes_ingredients_edited_record, "to_dict")
            else vars(recipes_ingredients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "recipes_ingredients_edited_record": recipes_ingredients_edited_record
        },
    }
    return res


async def delete_recipes_ingredients_recipe_id(db: Session, recipe_id: int):

    query = db.query(models.RecipesIngredients)
    query = query.filter(and_(models.RecipesIngredients.recipe_id == recipe_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_ingredients_deleted = record_to_delete.to_dict()
    else:
        recipes_ingredients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_ingredients_deleted": recipes_ingredients_deleted},
    }
    return res


async def get_meal_plans_id(db: Session, id: int):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    meal_plans_one = query.first()

    meal_plans_one = (
        (
            meal_plans_one.to_dict()
            if hasattr(meal_plans_one, "to_dict")
            else vars(meal_plans_one)
        )
        if meal_plans_one
        else meal_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_one": meal_plans_one},
    }
    return res


async def post_meal_plans(db: Session, raw_data: schemas.PostMealPlans):
    user_id: int = raw_data.user_id
    food_item_id: int = raw_data.food_item_id
    plan_date: datetime.date = convert_to_datetime(raw_data.plan_date)
    meal_type: str = raw_data.meal_type
    quantity_g: float = raw_data.quantity_g
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "meal_type": meal_type,
        "plan_date": plan_date,
        "created_at": created_at,
        "quantity_g": quantity_g,
        "food_item_id": food_item_id,
    }
    new_meal_plans = models.MealPlans(**record_to_be_added)
    db.add(new_meal_plans)
    db.commit()
    db.refresh(new_meal_plans)
    meal_plans_inserted_record = new_meal_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_inserted_record": meal_plans_inserted_record},
    }
    return res


async def put_meal_plans_id(db: Session, raw_data: schemas.PutMealPlansId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    food_item_id: int = raw_data.food_item_id
    plan_date: datetime.date = convert_to_datetime(raw_data.plan_date)
    meal_type: str = raw_data.meal_type
    quantity_g: float = raw_data.quantity_g
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))
    meal_plans_edited_record = query.first()

    if meal_plans_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "meal_type": meal_type,
            "plan_date": plan_date,
            "created_at": created_at,
            "quantity_g": quantity_g,
            "food_item_id": food_item_id,
        }.items():
            setattr(meal_plans_edited_record, key, value)

        db.commit()
        db.refresh(meal_plans_edited_record)

        meal_plans_edited_record = (
            meal_plans_edited_record.to_dict()
            if hasattr(meal_plans_edited_record, "to_dict")
            else vars(meal_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_edited_record": meal_plans_edited_record},
    }
    return res


async def delete_meal_plans_id(db: Session, id: int):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plans_deleted = record_to_delete.to_dict()
    else:
        meal_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_deleted": meal_plans_deleted},
    }
    return res


async def get_weight_logs_id(db: Session, id: int):

    query = db.query(models.WeightLogs)
    query = query.filter(and_(models.WeightLogs.id == id))

    weight_logs_one = query.first()

    weight_logs_one = (
        (
            weight_logs_one.to_dict()
            if hasattr(weight_logs_one, "to_dict")
            else vars(weight_logs_one)
        )
        if weight_logs_one
        else weight_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weight_logs_one": weight_logs_one},
    }
    return res


async def get_log_entries_id(db: Session, id: int):

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))

    log_entries_one = query.first()

    log_entries_one = (
        (
            log_entries_one.to_dict()
            if hasattr(log_entries_one, "to_dict")
            else vars(log_entries_one)
        )
        if log_entries_one
        else log_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_one": log_entries_one},
    }
    return res


async def post_log_entries(db: Session, raw_data: schemas.PostLogEntries):
    user_id: int = raw_data.user_id
    food_item_id: int = raw_data.food_item_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    meal_type: str = raw_data.meal_type
    quantity_g: float = raw_data.quantity_g
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "log_date": log_date,
        "meal_type": meal_type,
        "created_at": created_at,
        "quantity_g": quantity_g,
        "food_item_id": food_item_id,
    }
    new_log_entries = models.LogEntries(**record_to_be_added)
    db.add(new_log_entries)
    db.commit()
    db.refresh(new_log_entries)
    log_entries_inserted_record = new_log_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_inserted_record": log_entries_inserted_record},
    }
    return res


async def get_recipes_ingredients_recipe_id(db: Session, recipe_id: int):

    query = db.query(models.RecipesIngredients)
    query = query.filter(and_(models.RecipesIngredients.recipe_id == recipe_id))

    recipes_ingredients_one = query.first()

    recipes_ingredients_one = (
        (
            recipes_ingredients_one.to_dict()
            if hasattr(recipes_ingredients_one, "to_dict")
            else vars(recipes_ingredients_one)
        )
        if recipes_ingredients_one
        else recipes_ingredients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_ingredients_one": recipes_ingredients_one},
    }
    return res


async def post_recipes_ingredients(
    db: Session, raw_data: schemas.PostRecipesIngredients
):
    recipe_id: int = raw_data.recipe_id
    ingredient_food_id: int = raw_data.ingredient_food_id
    quantity_g: float = raw_data.quantity_g
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "recipe_id": recipe_id,
        "created_at": created_at,
        "quantity_g": quantity_g,
        "ingredient_food_id": ingredient_food_id,
    }
    new_recipes_ingredients = models.RecipesIngredients(**record_to_be_added)
    db.add(new_recipes_ingredients)
    db.commit()
    db.refresh(new_recipes_ingredients)
    recipes_ingredients_inserted_record = new_recipes_ingredients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "recipes_ingredients_inserted_record": recipes_ingredients_inserted_record
        },
    }
    return res
