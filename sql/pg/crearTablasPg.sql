CREATE TABLE IF NOT EXISTS bcracotizaciones
(
    id bigserial PRIMARY KEY,
    fecha date NOT NULL,
    codigomoneda varchar(10) NOT NULL,
    descripcion varchar(100) NOT NULL,
    tipopase numeric(18,8),
    tipocotizacion numeric(18,8) NOT NULL,
    fechaconsulta timestamp with time zone NOT NULL DEFAULT current_timestamp,

    CONSTRAINT uq_bcracotizaciones
        UNIQUE (fecha, codigomoneda)
);


CREATE TABLE IF NOT EXISTS dolarcotizaciones
(
    id bigserial PRIMARY KEY,
    moneda varchar(10) NOT NULL,
    casa varchar(30) NOT NULL,
    nombre varchar(50) NOT NULL,
    compra numeric(18,4) NOT NULL,
    venta numeric(18,4) NOT NULL,
    fechaactualizacion timestamp with time zone NOT NULL,
    fechaconsulta timestamp with time zone NOT NULL DEFAULT current_timestamp,

    CONSTRAINT uq_dolarcotizaciones
        UNIQUE (casa, fechaactualizacion)
);