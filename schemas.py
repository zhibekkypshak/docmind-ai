from pydantic import BaseModel, Field, field_validator


def check_filename(filename: str) -> str:
    name, _, extension = filename.rpartition(".")

    if not name.strip() or extension.lower() not in {"pdf", "docx"}:
        raise ValueError("У файла должно быть имя перед расширением .pdf или .docx.")

    return filename


class DocumentCreate(BaseModel):
    filename: str
    file_size_kb: int = Field(gt=0)

    @field_validator("filename")
    @classmethod
    def validate_filename(cls, filename: str) -> str:
        return check_filename(filename)


class DocumentUpdate(BaseModel):
    filename: str | None = None
    file_size_kb: int | None = Field(default=None, gt=0)

    @field_validator("filename")
    @classmethod
    def validate_filename(cls, filename: str | None) -> str:
        if filename is None:
            raise ValueError("Укажи имя файла.")

        return check_filename(filename)

    @field_validator("file_size_kb")
    @classmethod
    def validate_file_size(cls, file_size_kb: int | None) -> int:
        if file_size_kb is None:
            raise ValueError("Укажи размер файла.")

        return file_size_kb