-- Invitaciones de un solo uso para el registro (la aplicación también crea la tabla al arrancar).
CREATE TABLE IF NOT EXISTS invitations (
    code_hash  varchar(64) PRIMARY KEY,
    created_at timestamp NOT NULL,
    expires_at timestamp NOT NULL,
    used_at    timestamp
);
