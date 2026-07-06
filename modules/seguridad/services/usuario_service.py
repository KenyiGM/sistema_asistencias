from pwdlib import PasswordHash

from modules.seguridad.models.usuario import Usuario
from modules.seguridad.repositories.usuario_repository import UsuarioRepository
from modules.seguridad.errors.usuario_error import (
    UsuarioNoEncontradoException,
    UsuarioUsernameExistenteException,
)


class UsuarioService:
    def __init__(self, session):
        self.repository = UsuarioRepository(session)
        self.password_hash = PasswordHash.recommended()

    def create_usuario(self, usuario):
        password_hashed = self.password_hash.hash(usuario.password)

        if  self.repository.exist_username(usuario.username):
            raise UsuarioUsernameExistenteException()

        nuevo_usuario = Usuario(
            username=usuario.username,
            password_hashed=password_hashed,
            colaborador_id=usuario.colaborador_id,
            rol_id=usuario.rol_id,
        )
        return  self.repository.create(nuevo_usuario)

    def get_all_usuarios(self):
        return  self.repository.get_all()

    def get_all_filters_usuarios(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        usuarios, page =  self.repository.get_all_filters(
            limit, offset, order_by, search
        )
        total =  self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return usuarios, page, total_page

    def get_usuario_by_id(self, usuario_id):
        return  self.repository.get_by_id(usuario_id)

    def update_usuario(self, usuario_id, usuario_actualizado):
        usuario =  self.repository.get_by_id(usuario_id)
        if not usuario:
            raise UsuarioNoEncontradoException()

        if usuario.username != usuario_actualizado.username:
            if  self.repository.exist_username(
                usuario_actualizado.username, exclude_id=usuario_id
            ):
                raise UsuarioUsernameExistenteException()

        if usuario_actualizado.password:
            usuario_actualizado.password_hashed = self.password_hash.hash(usuario_actualizado.password)
        
        usuario_actualizado = Usuario(
            username=usuario_actualizado.username or usuario.username,
            password_hashed=usuario_actualizado.password_hashed or usuario.password_hashed,
            colaborador_id=usuario_actualizado.colaborador_id or usuario.colaborador_id,
            rol_id=usuario_actualizado.rol_id or usuario.rol_id,
        )
        
        return  self.repository.update(usuario_id, usuario_actualizado)

    def change_usuario_status(self, usuario_id):
        usuario =  self.repository.get_by_id(usuario_id)
        if not usuario:
            raise UsuarioNoEncontradoException()
        return  self.repository.change_status(usuario_id)
