CREATE TABLE IF NOT EXISTS bcracotizaciones
(
    id bigint unsigned NOT NULL AUTO_INCREMENT,
    fecha date NOT NULL,
    codigomoneda varchar(10) NOT NULL,
    descripcion varchar(100) NOT NULL,
    tipopase decimal(18,8) NULL,
    tipocotizacion decimal(18,8) NOT NULL,
    fechaconsulta datetime(3) NOT NULL DEFAULT current_timestamp(3),

    PRIMARY KEY (id),
    CONSTRAINT uq_bcracotizaciones
        UNIQUE (fecha, codigomoneda)
)
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;


CREATE TABLE IF NOT EXISTS dolarcotizaciones
(
    id bigint unsigned NOT NULL AUTO_INCREMENT,
    moneda varchar(10) NOT NULL,
    casa varchar(30) NOT NULL,
    nombre varchar(50) NOT NULL,
    compra decimal(18,4) NOT NULL,
    venta decimal(18,4) NOT NULL,
    fechaactualizacion datetime(3) NOT NULL,
    fechaconsulta datetime(3) NOT NULL DEFAULT current_timestamp(3),

    PRIMARY KEY (id),
    CONSTRAINT uq_dolarcotizaciones
        UNIQUE (casa, fechaactualizacion)
)
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;