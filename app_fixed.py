"""Login corrigido para o laboratorio local.

Mudancas principais:
- consulta parametrizada: a entrada do usuario nunca vira codigo SQL;
- senha armazenada como hash PBKDF2-HMAC-SHA256 com sal aleatorio por usuario;
- falha unica para usuario inexistente ou senha errada, com tempo de resposta
  aproximadamente equalizado;
- registro de tentativas falhas sem guardar a senha.

Formato do hash guardado na coluna "senha":
    pbkdf2_sha256$iteracoes$sal_hex$hash_hex

Atenção: senhas em texto puro antigas nao verificam com este codigo. Os usuarios
precisam ser recriados com hash_password() ou trocar a senha.
"""

import hashlib
import hmac
import logging
import os
import sqlite3
from contextlib import closing

DB_PATH = os.environ.get("USUARIOS_DB", "usuarios.db")
PBKDF2_ITERATIONS = 600_000
_HASH_PREFIX = "pbkdf2_sha256"
_MAX_USERNAME = 150
_MAX_PASSWORD = 1024
_MAX_PBKDF2_ITERATIONS = 10_000_000

logger = logging.getLogger(__name__)


def hash_password(senha: str) -> str:
    """Gera um hash salgado para guardar no banco."""
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS
    )
    return f"{_HASH_PREFIX}${PBKDF2_ITERATIONS}${salt.hex()}${digest.hex()}"


def verify_password(senha: str, stored: str) -> bool:
    """Compara a senha informada com o hash armazenado, em tempo constante."""
    try:
        prefix, iterations, salt_hex, digest_hex = stored.split("$")
        if prefix != _HASH_PREFIX:
            return False
        iterations = int(iterations)
        if iterations < 1 or iterations > _MAX_PBKDF2_ITERATIONS:
            return False
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(digest_hex)
    except (AttributeError, ValueError):
        return False

    actual = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iterations
    )
    return hmac.compare_digest(actual, expected)


# Hash fixo apenas para equalizar o tempo de resposta quando o usuario nao existe.
_DUMMY_HASH = hash_password("usuario-inexistente")


def login(usuario: str, senha: str) -> bool:
    """Autentica sem concatenar entrada do usuario na consulta SQL."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return False
    if not usuario or not senha:
        return False
    if len(usuario) > _MAX_USERNAME or len(senha) > _MAX_PASSWORD:
        return False

    try:
        with closing(sqlite3.connect(DB_PATH)) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT senha FROM usuarios WHERE usuario = ?",
                (usuario,),
            )
            row = cursor.fetchone()
    except sqlite3.Error:
        logger.warning("Erro ao consultar o banco de usuarios")
        return False

    if row is None:
        verify_password(senha, _DUMMY_HASH)
        logger.warning("Tentativa de login com usuario inexistente")
        return False

    if not verify_password(senha, row[0]):
        logger.warning("Tentativa de login com senha invalida")
        return False

    logger.info("Login concluido para usuario %r", usuario)
    return True