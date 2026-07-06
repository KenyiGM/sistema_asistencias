from typing import Annotated

from fastapi import Depends

from core.depends.rol_depend import require_role

from modules.seguridad.enums.rol_enum import RolEnum

AdminDep = Annotated[object, Depends(require_role([RolEnum.ADMINISTRADOR.name]))]
SuperDep = Annotated[object, Depends(require_role([RolEnum.SUPERVISOR.name]))]
ColaboradorDep = Annotated[object, Depends(require_role([RolEnum.COLABORADOR.name]))]

# Solo Admin y supervisor
AdminOrSuperDep = Annotated[
    object, Depends(require_role([RolEnum.ADMINISTRADOR.name, RolEnum.SUPERVISOR.name]))
]

# Solo supervisor y colaborador
SuperOrColaboradorDep = Annotated[
    object, Depends(require_role([RolEnum.SUPERVISOR.name, RolEnum.COLABORADOR.name]))
]

# Solo admin y colaborador
AdminOrColaboradorDep = Annotated[
    object,
    Depends(require_role([RolEnum.ADMINISTRADOR.name, RolEnum.COLABORADOR.name])),
]

# Todos los roles
AllRolesDep = Annotated[
    object,
    Depends(
        require_role(
            [
                RolEnum.ADMINISTRADOR.name,
                RolEnum.SUPERVISOR.name,
                RolEnum.COLABORADOR.name,
            ]
        )
    ),
]
