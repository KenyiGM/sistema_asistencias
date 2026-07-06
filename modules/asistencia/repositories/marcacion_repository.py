from sqlmodel import Session, or_, select, func
from sqlalchemy.orm import selectinload

from modules.asistencia.models.marcacion import Marcacion


class MarcacionRepository:

    def __init__(self, session: Session):
        self.session = session

    def base_query(self):
        return select(Marcacion).options(
            selectinload(Marcacion.tipo_marcacion),
            selectinload(Marcacion.colaborador)
        )

    def create(self, marcacion):
        self.session.add(marcacion)
        self.session.commit()
        self.session.refresh(marcacion)
        return marcacion
    
    def get_all(self):
        return self.session.exec(self.base_query()).all()
    
    def get_all_filters(
        self,
        limit: int = 100,
        offset: int = 0,
        order_by: str = "creado_en",
        search: str = "",
    ):
        query = self.base_query()
        
        if search:
            query = query.where(
                or_(
                    Marcacion.colaborador.nombre.ilike(f"%{search}%"),
                    Marcacion.tipo_marcacion.nombre.ilike(f"%{search}%"),
                )
            )
        
        if order_by:
            if order_by == "creado_en":
                query = query.order_by(Marcacion.creado_en.desc())
            elif order_by == "actualizado_en":
                query = query.order_by(Marcacion.actualizado_en.desc())

        
        query = query.offset(offset).limit(limit)

        page = (offset // limit) + 1

        marcaciones = self.session.exec(query).all()
        
        return marcaciones, page

    def get_by_id(self, marcacion_id):
        query = self.base_query().where(Marcacion.id == marcacion_id)
        return self.session.exec(query).first()
    
    def update(self, marcacion_id, marcacion_actualizado):
        marcacion = self.session.get(Marcacion, marcacion_id)
        marcacion_actualizar = marcacion_actualizado.model_dump(exclude_unset=True)
        marcacion.sqlmodel_update(marcacion_actualizar)
        self.session.add(marcacion)
        self.session.commit()
        self.session.refresh(marcacion)

    def change_status(self, marcacion_id):
        marcacion = self.session.get(Marcacion, marcacion_id)
        if not marcacion:
            return None
        if marcacion.activo:
            marcacion.activo = False
        else:
            marcacion.activo = True
        self.session.add(marcacion)
        self.session.commit()
        self.session.refresh(marcacion)
        return marcacion
    
    def count_all_filters(self, search: str = ""):
        query = self.base_query()
        if search:
            query = query.where(
                or_(
                    Marcacion.colaborador.nombre.ilike(f"%{search}%"),
                    Marcacion.tipo_marcacion.nombre.ilike(f"%{search}%"),
                )
            )
        return self.session.exec(query).scalars().count()
    
    def get_ultima_marcacion_hoy_by_colaborador_id(self, colaborador_id):
        query = self.base_query().where(
            Marcacion.colaborador_id == colaborador_id,
            func.date(Marcacion.creado_en) == func.current_date()
        ).order_by(Marcacion.creado_en.desc())
        return self.session.exec(query).first()
