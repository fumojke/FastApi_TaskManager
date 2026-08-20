from uuid import uuid4
from fastapi import FastAPI, status, APIRouter, HTTPException
from pydantic import BaseModel
from starlette.status import HTTP_201_CREATED, HTTP_204_NO_CONTENT

router = APIRouter(prefix="/categories", tags=["Categories"])


class CategorySchema(BaseModel):
    id: str
    name: str
    completed: bool


class CategoryCreateSchema(BaseModel):
    name: str


class CategoryUpdateSchema(BaseModel):
    name: str | None = None
    completed: bool | None = None


categories: list[CategorySchema] = []


@router.get("")
def read_categories() -> list[CategorySchema]:
    return categories


@router.post("", status_code=HTTP_201_CREATED)
def create_category(payload: CategoryCreateSchema) -> CategorySchema:
    new_category = CategorySchema(id=str(uuid4()), name=payload.name, completed=False)

    categories.append(new_category)
    return new_category


@router.patch("/{category_id}")
def update_category(category_id: str, payload: CategoryUpdateSchema):
    for category in categories:
        if category.id == category_id:
            if payload.name is not None:
                category.name = payload.name
            if payload.completed is not None:
                category.completed = payload.completed

            return category

    raise HTTPException(status_code=404, detail="Category not found")


@router.delete("/{category_id}", status_code=HTTP_204_NO_CONTENT)
def delete(category_id):
    for category in categories:
        if category.id == category_id:
            categories.remove(category)
            return

    raise HTTPException(status_code=404, detail="Category not found")
