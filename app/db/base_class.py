from typing import Any
from sqlalchemy.ext.declarative import as_declarative, declared_attr
import re

@as_declarative()
class Base:
    id: Any
    __name__: str

    @declared_attr
    def __tablename__(cls) -> str:
        name = re.sub(r'(?<!^)(?=[A-Z])', '_', cls.__name__).lower()
        if name.endswith('ies'):
            return name[:-3] + 'ys'
        if name.endswith('s'):
            return name
        return name + 's'