
from fastapi import FastAPI

from backend.utils.config import settings

from backend.routes.auth import router as auth_router
from backend.routes.health import router as health_router
from backend.routes.admin import router as admin_router
from backend.routes.student import router as student_router
from backend.routes.skills import router as skills_router
from backend.routes.academic import router as academic_router
from backend.routes.experience import router as experience_router
from backend.routes.assessment import router as assessment_router
from backend.routes.career import router as career_router
from backend.routes.skill_gap import router as skill_gap_router
from backend.routes.recommendation import router as recommendation_router
from backend.routes import career_prediction
from backend.routes import roadmap

app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered student career and skill intelligence platform",
    version="1.0.0",
)

# Core routes
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(student_router)
app.include_router(skills_router)
app.include_router(academic_router)
app.include_router(experience_router)
app.include_router(assessment_router)
app.include_router(career_router)
app.include_router(skill_gap_router)
app.include_router(recommendation_router)
app.include_router(career_prediction.router)
app.include_router(roadmap.router)

# Development-only authentication testing endpoint
if settings.DEBUG:
    from backend.routes.test_auth import router as test_auth_router

    app.include_router(test_auth_router)


@app.get("/")
def root():
    return {
        "message": settings.APP_NAME,
        "status": "running",
    }
