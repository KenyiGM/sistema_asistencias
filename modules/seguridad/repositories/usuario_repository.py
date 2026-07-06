from sqlmodel import Session, select, func
from sqlalchemy.orm import selectinload
from modules.seguridad.models.usuario import Usuario


class UsuarioRepository:
    def __init__(self, session: Session):
        self.session = session

    def base_query(self):
        return select(Usuario).options(selectinload(Usuario.rol))

    def create(self, usuario):
        self.session.add(usuario)
        self.session.commit()
        self.session.refresh(usuario)
        return usuario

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
            query = query.where(Usuario.username.contains(search))

        if order_by:
            if order_by == "creado_en":
                query = query.order_by(Usuario.creado_en.desc())
            elif order_by == "actualizado_en":
                query = query.order_by(Usuario.actualizado_en.desc())
        
        query = query.offset(offset).limit(limit)

        page = (offset // limit) + 1

        usuarios = self.session.exec(query).all()
        
        return usuarios, page    
    
    def get_by_id(self, usuario_id):
        query = self.base_query().where(Usuario.id == usuario_id)
        return self.session.exec(query).first()
    
    def get_by_username(self, username):
        return self.session.exec(self.base_query().where(Usuario.username == username)).first()


    def update(self, usuario_id, usuario_actualizado):
        usuario = self.session.get(Usuario, usuario_id)
        usuario_actualizar = usuario_actualizado.model_dump(exclude_unset=True)
        usuario.sqlmodel_update(usuario_actualizar)
        self.session.add(usuario)
        self.session.commit()
        self.session.refresh(usuario)
        return usuario

    def change_status(self, usuario_id):
        usuario = self.session.get(Usuario, usuario_id)
        if not usuario:
            return None
        if usuario.activo:
            usuario.activo = False
        else:
            usuario.activo = True
        self.session.add(usuario)
        self.session.commit()
        self.session.refresh(usuario)
        return usuario

    def count_all_filters(self, search: str = ""):
        query = self.base_query()

        if search:
            query = query.where(Usuario.username.contains(search))

        return self.session.exec(select(func.count()).select_from(query.subquery())).scalar()


    def exist_username(self, username: str, exclude_id=None) -> bool:
        query = select(Usuario).where(Usuario.username == username)
        if exclude_id:
            query = query.where(Usuario.id != exclude_id)
        return self.session.exec(query).first() is not None