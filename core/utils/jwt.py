import os
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv


class JwtService:
    def __init__(
        self,
        secret_key: str | None = None,
        algorithm: str | None = None,
        access_token_expire_minutes: int | None = None,
    ):
        load_dotenv()
        self.secret_key = secret_key or os.getenv("SECRET_KEY")
        self.algorithm = algorithm or os.getenv("ALGORITHM", "HS256")
        self.access_token_expire_minutes = int(
            access_token_expire_minutes
            if access_token_expire_minutes is not None
            else os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15")
        )

        if not self.secret_key:
            raise ValueError("SECRET_KEY no está configurada")

    def create_access_token(
        self, data: dict, expires_delta: timedelta | None = None
    ) -> str:
        to_encode = data.copy()
        expire = (
            datetime.now(timezone.utc) + expires_delta
            if expires_delta
            else datetime.now(timezone.utc)
            + timedelta(minutes=self.access_token_expire_minutes)
        )
        to_encode.update({"exp": expire})
        return jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)

    def decode_token(self, token: str) -> dict:
        try:
            return jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
        except jwt.InvalidTokenError as exc:
            raise ValueError("Token invalido") from exc
