-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 22-05-2025 a las 04:55:53
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `lp`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `paquetes`
--

CREATE TABLE `paquetes` (
  `ID_paquete` int(11) NOT NULL,
  `nombre` varchar(200) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL,
  `status` varchar(100) DEFAULT NULL,
  `fecha_recibido` date DEFAULT NULL,
  `fecha_preparado` date DEFAULT NULL,
  `ID_cliente` int(11) DEFAULT NULL,
  `direccion` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `paquetes`
--

INSERT INTO `paquetes` (`ID_paquete`, `nombre`, `descripcion`, `status`, `fecha_recibido`, `fecha_preparado`, `ID_cliente`, `direccion`) VALUES
(1, 'TV', 'TV Sony 500 pulgadas HD', 'En camino', NULL, '2025-03-24', 2, 'ecatepec, san miguel #123, mexico'),
(2, 'Cámara Canon', 'Cámara Canon EOS 80D', 'En bodega', '2026-03-26', '2025-04-05', 2, 'Avenida Real 456, Ciudad, México'),
(3, 'Smartphone Samsung', 'Samsung Galaxy S22', 'Entregado', '2025-04-03', '2025-04-08', 3, 'Calle Luna 789, Ciudad, México'),
(4, '5', '5', 'En bodega', '2025-05-04', '2025-05-04', 2, '5'),
(5, 'TV LG', 'Televisor LG OLED 55\"', 'En bodega', '2025-04-02', '2025-04-06', 5, 'Calle Primavera 202, Ciudad, México'),
(6, 'Consola PS5', 'PlayStation 5', 'Entregado', '2025-04-04', '2025-04-09', 6, 'Avenida Montalvo 303, Ciudad, México'),
(7, 'Bicicleta Trek', 'Bicicleta de montaña Trek 3500', 'En camino', '2025-03-28', '2025-04-03', 7, 'Calle Nubes 404, Ciudad, México'),
(8, 'Micrófono Blue Yeti', 'Micrófono USB Blue Yeti', 'En bodega', '2025-04-01', '2025-04-05', 8, 'Calle Viento 505, Ciudad, México'),
(9, 'Proyector Epson', 'Proyector Epson Home Cinema 2150', 'Entregado', '2025-03-29', '2025-04-02', 9, 'Calle Lago 606, Ciudad, México'),
(10, 'Auriculares Bose', 'Auriculares Bose QuietComfort 45', 'En camino', '2025-03-31', '2025-04-06', 10, 'Avenida Libertad 707, Ciudad, México'),
(11, 'Refrigerador Whirlpool', 'Refrigerador Whirlpool 500L', 'En camino', '2025-03-30', '2025-04-07', 4, 'Calle Sol 101, Ciudad, México'),
(12, 'g', 'h', 'En bodega', '2025-05-04', '2025-05-04', 2, 'h'),
(16, 'g', 'g', 'En bodega', '2025-05-18', '2025-05-18', 4, 'g'),
(19, 'oppp', 'oppp', 'En bodega', '2025-05-18', '2025-05-18', 3, 'oppp');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `ID_usuario` int(11) NOT NULL,
  `nombre` varchar(255) NOT NULL,
  `contraseña` varchar(50) NOT NULL,
  `rol` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`ID_usuario`, `nombre`, `contraseña`, `rol`) VALUES
(1, 'admin', '123', 'admin'),
(2, 'juan', '456', 'usuario'),
(3, 'pedro', '789', 'usuario'),
(4, 'luisa', '321', 'usuario'),
(5, 'ana', '654', 'usuario'),
(6, 'carlos', '987', 'usuario'),
(7, 'luis', '111', 'usuario'),
(8, 'sofia', '222', 'usuario'),
(9, 'jose', '333', 'usuario'),
(10, 'camila', '444', 'usuario'),
(11, 'PEPE1', '123', 'usuario'),
(12, 'pepe', '123', 'usuario');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `paquetes`
--
ALTER TABLE `paquetes`
  ADD PRIMARY KEY (`ID_paquete`),
  ADD KEY `ID_cliente` (`ID_cliente`);

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`ID_usuario`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `paquetes`
--
ALTER TABLE `paquetes`
  MODIFY `ID_paquete` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- AUTO_INCREMENT de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `ID_usuario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `paquetes`
--
ALTER TABLE `paquetes`
  ADD CONSTRAINT `paquetes_ibfk_1` FOREIGN KEY (`ID_cliente`) REFERENCES `usuarios` (`ID_usuario`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
