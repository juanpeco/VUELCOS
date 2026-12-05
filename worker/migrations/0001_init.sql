-- Esquema de pedidos de VUELCOS COMICS (Cloudflare D1)
CREATE TABLE IF NOT EXISTS pedidos (
  id TEXT PRIMARY KEY,
  creado TEXT NOT NULL,
  actualizado TEXT NOT NULL,
  estado TEXT NOT NULL DEFAULT 'Recibido',
  producto TEXT NOT NULL,
  nombre TEXT NOT NULL,
  email TEXT NOT NULL,
  telefono TEXT,
  pais TEXT,
  titulo TEXT,
  tematica TEXT,
  lugar TEXT,
  descripcion TEXT,
  inicio TEXT,
  desarrollo TEXT,
  final TEXT,
  historia_libre TEXT,
  estilo TEXT,
  estilo_otro TEXT,
  menores INTEGER NOT NULL DEFAULT 0,
  consentimientos TEXT NOT NULL,
  protagonistas TEXT NOT NULL,
  escenas TEXT NOT NULL,
  email_estado TEXT,
  notas_internas TEXT,
  entregado TEXT,
  ip_hash TEXT
);
CREATE INDEX IF NOT EXISTS idx_pedidos_estado ON pedidos(estado, creado);

CREATE TABLE IF NOT EXISTS archivos (
  id TEXT PRIMARY KEY,
  pedido_id TEXT NOT NULL,
  rol TEXT NOT NULL,            -- protagonista | referencia
  prota_idx INTEGER,
  clave_r2 TEXT NOT NULL,
  nombre_original TEXT,
  tipo TEXT,
  bytes INTEGER,
  creado TEXT NOT NULL,
  borrado TEXT
);
CREATE INDEX IF NOT EXISTS idx_archivos_pedido ON archivos(pedido_id);

CREATE TABLE IF NOT EXISTS eventos (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  pedido_id TEXT,
  ts TEXT NOT NULL,
  quien TEXT NOT NULL,
  evento TEXT NOT NULL,
  detalle TEXT
);
CREATE INDEX IF NOT EXISTS idx_eventos_pedido ON eventos(pedido_id);

CREATE TABLE IF NOT EXISTS limites (
  clave TEXT PRIMARY KEY,
  n INTEGER NOT NULL,
  ts INTEGER NOT NULL
);
