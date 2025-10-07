from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    base_rows: int = 6
    base_columns: int = 7
    base_player_count: int = 2
    base_in_row_to_win: int = 4


settings = Settings()
