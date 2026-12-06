from pydantic import BaseModel, Field, ValidationError


class User(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    age: int = Field(..., ge=0, le=120)
    companies: list[str] = Field(..., min_items=1)
    net_worth: float = Field(..., ge=0.0)


user = User(
    name="John Doe",
    age=30,
    email="john.doe@example.com"
)

print(user)
