from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app import models, schemas


# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize application
app = FastAPI(
    title="Cloud Security Dashboard",
    description="A cybersecurity findings management application",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to the Cloud Security Dashboard!",
        "status": "online"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


# CREATE a finding
@app.post(
    "/findings/",
    response_model=schemas.FindingResponse,
    status_code=status.HTTP_201_CREATED
)
def create_finding(
    finding: schemas.FindingCreate,
    db: Session = Depends(get_db)
):
    db_finding = models.Finding(**finding.model_dump())

    db.add(db_finding)
    db.commit()
    db.refresh(db_finding)

    return db_finding


# READ all findings
@app.get(
    "/findings/",
    response_model=list[schemas.FindingResponse]
)
def get_findings(db: Session = Depends(get_db)):
    return db.query(models.Finding).all()


# READ a specific finding
@app.get(
    "/findings/{finding_id}",
    response_model=schemas.FindingResponse
)
def get_finding(finding_id: int, db: Session = Depends(get_db)):
    finding = db.query(models.Finding).filter(
        models.Finding.id == finding_id
    ).first()

    if finding is None:
        raise HTTPException(
            status_code=404,
            detail="Finding not found"
        )

    return finding


# UPDATE a finding
@app.put(
    "/findings/{finding_id}",
    response_model=schemas.FindingResponse
)
def update_finding(
    finding_id: int,
    updated_finding: schemas.FindingUpdate,
    db: Session = Depends(get_db)
):
    finding = db.query(models.Finding).filter(
        models.Finding.id == finding_id
    ).first()

    if finding is None:
        raise HTTPException(
            status_code=404,
            detail="Finding not found"
        )

    update_data = updated_finding.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(finding, key, value)

    db.commit()
    db.refresh(finding)

    return finding


# DELETE a finding
@app.delete("/findings/{finding_id}")
def delete_finding(finding_id: int, db: Session = Depends(get_db)):
    finding = db.query(models.Finding).filter(
        models.Finding.id == finding_id
    ).first()

    if finding is None:
        raise HTTPException(
            status_code=404,
            detail="Finding not found"
        )

    db.delete(finding)
    db.commit()

    return {"message": "Finding successfully deleted"}