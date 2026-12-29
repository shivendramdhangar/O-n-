
from datetime import datetime
from typing import Any
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..database.connection import get_db
from ..database.models import Project, BriefVersion


router = APIRouter(
    prefix="/api/v1/projects",
    tags=["Projects"],
)


# --------------------------------------------------
# REQUEST SCHEMAS
# --------------------------------------------------

class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    original_request: str = Field(min_length=1)
    analysis_result: dict[str, Any] | list[Any] | None = None
    edited_brief: dict[str, Any] | list[Any] | None = None

    model_config = ConfigDict(str_strip_whitespace=True)


class ProjectUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=200)
    original_request: str | None = Field(default=None, min_length=1)
    analysis_result: dict[str, Any] | list[Any] | None = None
    edited_brief: dict[str, Any] | list[Any] | None = None

    model_config = ConfigDict(str_strip_whitespace=True)


class BriefVersionCreate(BaseModel):
    brief_content: dict[str, Any] | list[Any]
    change_note: str | None = Field(default=None, max_length=500)

    model_config = ConfigDict(str_strip_whitespace=True)


# --------------------------------------------------
# RESPONSE SCHEMAS
# --------------------------------------------------

class ProjectResponse(BaseModel):
    id: UUID
    name: str
    original_request: str
    analysis_result: dict[str, Any] | list[Any] | None
    edited_brief: dict[str, Any] | list[Any] | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class BriefVersionResponse(BaseModel):
    id: UUID
    project_id: UUID
    version_number: int
    brief_content: dict[str, Any] | list[Any]
    change_note: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# --------------------------------------------------
# COMMON HELPER
# --------------------------------------------------

def get_project_or_404(db: Session, project_id: UUID) -> Project:
    project = db.get(Project, project_id)

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    return project


# --------------------------------------------------
# CREATE PROJECT
# --------------------------------------------------

@router.post(
    "",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_project(
    body: ProjectCreate,
    db: Session = Depends(get_db),
):
    project = Project(**body.model_dump())

    try:
        db.add(project)
        db.commit()
        db.refresh(project)
        return project

    except Exception:
        db.rollback()
        raise


# --------------------------------------------------
# LIST PROJECTS
# --------------------------------------------------

@router.get(
    "",
    response_model=list[ProjectResponse],
)
def list_projects(
    db: Session = Depends(get_db),
):
    statement = select(Project).order_by(Project.updated_at.desc())

    return db.scalars(statement).all()


# --------------------------------------------------
# GET SINGLE PROJECT
# --------------------------------------------------

@router.get(
    "/{project_id}",
    response_model=ProjectResponse,
)
def get_project(
    project_id: UUID,
    db: Session = Depends(get_db),
):
    return get_project_or_404(db, project_id)


# --------------------------------------------------
# UPDATE PROJECT
# --------------------------------------------------

@router.patch(
    "/{project_id}",
    response_model=ProjectResponse,
)
def update_project(
    project_id: UUID,
    body: ProjectUpdate,
    db: Session = Depends(get_db),
):
    project = get_project_or_404(db, project_id)

    changes = body.model_dump(exclude_unset=True)

    for field, value in changes.items():
        setattr(project, field, value)

    if changes:
        try:
            db.commit()
            db.refresh(project)

        except Exception:
            db.rollback()
            raise

    return project


# --------------------------------------------------
# DELETE PROJECT
# --------------------------------------------------

@router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_project(
    project_id: UUID,
    db: Session = Depends(get_db),
):
    project = get_project_or_404(db, project_id)

    try:
        db.delete(project)
        db.commit()

    except Exception:
        db.rollback()
        raise

    return Response(status_code=status.HTTP_204_NO_CONTENT)


# --------------------------------------------------
# CREATE NEW BRIEF VERSION
# --------------------------------------------------

@router.post(
    "/{project_id}/versions",
    response_model=BriefVersionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_brief_version(
    project_id: UUID,
    body: BriefVersionCreate,
    db: Session = Depends(get_db),
):
    # Lock the project row where supported (e.g. PostgreSQL).
    project = db.scalar(
        select(Project)
        .where(Project.id == project_id)
        .with_for_update()
    )

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    try:
        latest_version = db.scalar(
            select(func.max(BriefVersion.version_number))
            .where(BriefVersion.project_id == project_id)
        )

        next_version = (latest_version or 0) + 1

        version = BriefVersion(
            project_id=project_id,
            version_number=next_version,
            brief_content=body.brief_content,
            change_note=body.change_note,
        )

        project.edited_brief = body.brief_content

        db.add(version)
        db.commit()
        db.refresh(version)

        return version

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A version conflict occurred. Please retry.",
        )

    except Exception:
        db.rollback()
        raise


# --------------------------------------------------
# GET COMPLETE VERSION HISTORY
# --------------------------------------------------

@router.get(
    "/{project_id}/versions",
    response_model=list[BriefVersionResponse],
)
def list_brief_versions(
    project_id: UUID,
    db: Session = Depends(get_db),
):
    get_project_or_404(db, project_id)

    statement = (
        select(BriefVersion)
        .where(BriefVersion.project_id == project_id)
        .order_by(BriefVersion.version_number.desc())
    )

    return db.scalars(statement).all()


# --------------------------------------------------
# RESTORE AN OLDER VERSION
# --------------------------------------------------

@router.post(
    "/{project_id}/versions/{version_number}/restore",
    response_model=BriefVersionResponse,
    status_code=status.HTTP_201_CREATED,
)
def restore_brief_version(
    project_id: UUID,
    version_number: int,
    db: Session = Depends(get_db),
):
    if version_number < 1:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Version number must be greater than zero",
        )

    project = db.scalar(
        select(Project)
        .where(Project.id == project_id)
        .with_for_update()
    )

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    try:
        old_version = db.scalar(
            select(BriefVersion).where(
                BriefVersion.project_id == project_id,
                BriefVersion.version_number == version_number,
            )
        )

        if old_version is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Brief version not found",
            )

        latest_version = db.scalar(
            select(func.max(BriefVersion.version_number))
            .where(BriefVersion.project_id == project_id)
        )

        restored_content = old_version.brief_content

        restored_version = BriefVersion(
            project_id=project_id,
            version_number=(latest_version or 0) + 1,
            brief_content=restored_content,
            change_note=f"Restored from version {version_number}",
        )

        project.edited_brief = restored_content

        db.add(restored_version)
        db.commit()
        db.refresh(restored_version)

        return restored_version

    except HTTPException:
        db.rollback()
        raise

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A version conflict occurred. Please retry.",
        )

    except Exception:
        db.rollback()
        raise
