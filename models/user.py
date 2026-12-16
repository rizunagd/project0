from dataclasses import dataclass

ROLE_RESIDENT = "resident"
ROLE_UK_ADMIN = "uk_admin"
ROLE_RSO_ADMIN = "rso_admin"

ROLE_NAMES = {
    ROLE_RESIDENT: "Житель",
    ROLE_UK_ADMIN: "Администратор УК",
    ROLE_RSO_ADMIN: "Администратор РСО",
}


@dataclass
class User:
    id: int
    full_name: str
    passport: str
    address: str
    login: str
    password_hash: str
    role: str

    @property
    def role_name(self) -> str:
        return ROLE_NAMES.get(self.role, self.role)