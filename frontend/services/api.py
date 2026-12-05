
import requests


class APIClient:
    def __init__(self, base_url: str, token: str = ""):
        self.base_url = base_url.rstrip("/")
        self.token = token.strip()

    def _headers(self):
        headers = {"Content-Type": "application/json"}

        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"

        return headers

    def _get(self, endpoint: str, params=None):
        response = requests.get(
            f"{self.base_url}{endpoint}",
            headers=self._headers(),
            params=params,
            timeout=20,
        )
        response.raise_for_status()
        return response.json()

    def _post(self, endpoint: str, payload: dict):
        response = requests.post(
            f"{self.base_url}{endpoint}",
            headers=self._headers(),
            json=payload,
            timeout=30,
        )
        response.raise_for_status()
        return response.json()

    def _put(self, endpoint: str, payload: dict):
        response = requests.put(
            f"{self.base_url}{endpoint}",
            headers=self._headers(),
            json=payload,
            timeout=30,
        )
        response.raise_for_status()
        return response.json()

    def _delete(self, endpoint: str):
        response = requests.delete(
            f"{self.base_url}{endpoint}",
            headers=self._headers(),
            timeout=30,
        )
        response.raise_for_status()
        return response.json()

    def get_student_profile(self):
        return self._get("/student/profile")

    def update_student_profile(self, profile_data: dict):
        return self._put(
            "/student/profile",
            profile_data,
        )

    def get_student_skills(self):
        return self._get("/skills/student")

    def get_all_skills(self):
        return self._get("/skills")

    def add_student_skill(self, skill_id: int, level: int):
        return self._post(
            "/skills/student",
            {
                "skill_id": skill_id,
                "level": level,
            },
        )

    def update_student_skill(self, skill_id: int, level: int):
        return self._put(
            f"/skills/student/{skill_id}",
            {"level": level},
        )

    def delete_student_skill(self, skill_id: int):
        return self._delete(
            f"/skills/student/{skill_id}"
        )

    def predict_career(self, student_data: dict):
        return self._post("/career/predict", student_data)

    def get_roadmap_progress(self, career_name: str):
        return self._get(
            "/roadmap/progress",
            params={"career_name": career_name},
        )

    def update_roadmap_progress(
        self,
        career_name: str,
        milestone_key: str,
        completed: bool,
    ):
        return self._put(
            "/roadmap/progress",
            {
                "career_name": career_name,
                "milestone_key": milestone_key,
                "completed": completed,
            },
        )
