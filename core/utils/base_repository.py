from typing import Any, Iterable

from sqlmodel import Session, select, func
from sqlalchemy import or_


class BaseRepository:

    def __init__(
        self,
        model: Any,
        session: Session,
        search_fields: Iterable[str] | None = None,
    ):
        self.model = model
        self.session = session
        self.search_fields = tuple(search_fields or ())

    def _apply_search(self, query, search: str):
        if not search or not self.search_fields:
            return query

        term = f"%{search}%"
        conditions = [
            getattr(self.model, field).ilike(term) for field in self.search_fields
        ]

        return query.where(or_(*conditions))

    def _apply_order(self, query, order_by: str):
        if not order_by:
            return query

        if order_by == "creado_en":
            return query.order_by(self.model.creado_en.desc())
        if order_by == "actualizado_en":
            return query.order_by(self.model.actualizado_en.desc())

        return query

    def _build_filter_query(self, search: str = "", order_by: str = "creado_en"):
        query = select(self.model)
        query = self._apply_search(query, search)
        query = self._apply_order(query, order_by)
        return query

    def _build_count_query(self, search: str = ""):
        query = select(func.count(self.model.id)).select_from(self.model)
        query = self._apply_search(query, search)
        return query

    def create(self, obj):
        self.session.add(obj)
        self.session.commit()
        self.session.refresh(obj)
        return obj

    def get_all(self):
        return self.session.exec(select(self.model)).all()

    def count_all(self):
        return self.session.exec(select(func.count(self.model.id))).scalar()

    def get_all_filters(
        self,
        limit: int = 100,
        offset: int = 0,
        order_by: str = "creado_en",
        search: str = "",
    ):
        query = self._build_filter_query(search=search, order_by=order_by)
        query = query.limit(limit).offset(offset)
        page = (offset // limit) + 1
        results = self.session.exec(query).all()
        return results, page

    def get_by_id(self, id):
        return self.session.get(self.model, id)

    def update(self, id, updated_obj):
        obj = self.session.get(self.model, id)
        obj.sqlmodel_update(updated_obj.model_dump(exclude_unset=True))
        self.session.add(obj)
        self.session.commit()
        self.session.refresh(obj)
        return obj

    def change_status(self, id):
        obj = self.session.get(self.model, id)
        if obj.activo:
            obj.activo = False
        else:
            obj.activo = True
        self.session.add(obj)
        self.session.commit()
        self.session.refresh(obj)
        return obj

    def count_all_filters(self, search: str = ""):
        query = self._build_count_query(search=search)
        return self.session.exec(query).one()
