/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.20-11.8.9-MariaDB, for debian-linux-gnu (x86_64)
--
-- Host: localhost    Database: pochota
-- ------------------------------------------------------
-- Server version	11.8.9-MariaDB-0+deb13u1 from Debian

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*M!100616 SET @OLD_NOTE_VERBOSITY=@@NOTE_VERBOSITY, NOTE_VERBOSITY=0 */;

--
-- Table structure for table `Bitacora`
--

DROP TABLE IF EXISTS `Bitacora`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `Bitacora` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `usuario_id` int(11) NOT NULL,
  `planta_id` int(11) NOT NULL,
  `anotacion` text NOT NULL,
  `fecha_registro` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`),
  KEY `usuario_id` (`usuario_id`),
  KEY `planta_id` (`planta_id`),
  CONSTRAINT `Bitacora_ibfk_1` FOREIGN KEY (`usuario_id`) REFERENCES `Usuario` (`id`),
  CONSTRAINT `Bitacora_ibfk_2` FOREIGN KEY (`planta_id`) REFERENCES `Enciclopedia` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Bitacora`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `Bitacora` WRITE;
/*!40000 ALTER TABLE `Bitacora` DISABLE KEYS */;
INSERT INTO `Bitacora` VALUES
(1,3,3,'La regué hoy después de tres semanas. La tierra estaba totalmente seca.','2026-11-27 04:57:47'),
(2,4,5,'Primera cosecha. Corté las puntas para que ramifique.','2026-11-26 04:57:47'),
(3,3,7,'Salió una hoja nueva con cortes. La moví cerca de la ventana.','2026-11-25 04:57:47'),
(4,5,9,'Riego por inmersión durante 15 minutos. Revisé raíces: se ven verdes y firmes.','2026-11-28 04:57:47');
/*!40000 ALTER TABLE `Bitacora` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `Categoria`
--

DROP TABLE IF EXISTS `Categoria`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `Categoria` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `Nombre` varchar(45) DEFAULT NULL,
  `Descripcion` text DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Categoria`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `Categoria` WRITE;
/*!40000 ALTER TABLE `Categoria` DISABLE KEYS */;
INSERT INTO `Categoria` VALUES
(1,'Árboles','Plantas leñosas de gran porte con un tronco principal.'),
(2,'Flores','Especies cultivadas principalmente por sus flores.'),
(3,'Plantas de interior','Plantas que se adaptan bien a macetas dentro de casa.'),
(4,'Suculentas','Plantas que almacenan agua en hojas o tallos.'),
(5,'Aromáticas','Plantas con aroma intenso usadas en cocina e infusiones.'),
(6,'Medicinales','Plantas de uso tradicional en remedios caseros.'),
(7,'Comestibles','Plantas o partes de plantas que se consumen como alimento.');
/*!40000 ALTER TABLE `Categoria` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `Comentarios`
--

DROP TABLE IF EXISTS `Comentarios`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `Comentarios` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `Comentario` varchar(500) NOT NULL,
  `id_publicacion` int(11) NOT NULL,
  `id_usuario` int(11) NOT NULL,
  `fecha_comentario` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`),
  KEY `id_publicacion` (`id_publicacion`),
  KEY `id_usuario` (`id_usuario`),
  CONSTRAINT `Comentarios_ibfk_1` FOREIGN KEY (`id_publicacion`) REFERENCES `Publicacion` (`id`),
  CONSTRAINT `Comentarios_ibfk_2` FOREIGN KEY (`id_usuario`) REFERENCES `Usuario` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Comentarios`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `Comentarios` WRITE;
/*!40000 ALTER TABLE `Comentarios` DISABLE KEYS */;
INSERT INTO `Comentarios` VALUES
(1,'Qué belleza. Dale luz indirecta y se pondrá aún más grande.',1,4,'2026-11-24 08:57:47'),
(2,'Yo también tengo una y tardó casi un año en sacar hojas con cortes.',1,5,'2026-11-24 10:57:47'),
(3,'Se ve increíble. ¿La tienes en maceta o directo en la tierra?',2,3,'2026-11-25 06:57:47'),
(4,'Me dieron ganas de sembrar la mía. Gracias por compartir.',2,5,'2026-11-25 09:57:47'),
(5,'Puede ser exceso de agua. Revisa que las raíces no estén blandas.',3,3,'2026-11-26 05:57:47'),
(6,'Prueba regarla por inmersión y deja escurrir bien antes de ponerla de nuevo.',3,4,'2026-11-26 08:57:47'),
(7,'Muy buen consejo, a mí se me pudo una por regar de más.',4,5,'2026-11-27 06:57:47'),
(8,'Qué colores tan bonitos. Ojalá me florezca igual en mi balcón.',5,3,'2026-11-28 07:57:47'),
(9,'Felicidades. La lavanda es difícil con tanta lluvia.',6,3,'2026-11-29 08:57:47'),
(10,'Se ve muy sana. ¿La podaste después de que floreció?',6,4,'2026-11-29 10:57:47'),
(11,'me alegro mucho',2,3,'2026-12-01 03:05:18'),
(12,'quiero dormir',6,3,'2026-12-01 05:13:44'),
(13,'yo también pa',7,6,'2026-12-01 05:25:27'),
(14,'con quesito',7,7,'2026-12-01 05:37:21'),
(15,'invitaa',8,7,'2026-12-01 07:04:51'),
(16,'con arta salsa',8,3,'2026-12-01 07:44:20');
/*!40000 ALTER TABLE `Comentarios` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `Enciclopedia`
--

DROP TABLE IF EXISTS `Enciclopedia`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `Enciclopedia` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `Nombre_comun` varchar(45) DEFAULT NULL,
  `Nombre_cientifico` varchar(150) DEFAULT NULL,
  `imagen` varchar(500) DEFAULT NULL,
  `habitat` varchar(45) DEFAULT NULL,
  `Descripcion` text DEFAULT NULL,
  `Recomendaciones` text DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Enciclopedia`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `Enciclopedia` WRITE;
/*!40000 ALTER TABLE `Enciclopedia` DISABLE KEYS */;
INSERT INTO `Enciclopedia` VALUES
(1,'Pochota','Ceiba pentandra','https://picsum.photos/seed/pochota-ceiba/600/400','Selva tropical húmeda','Árbol imponente de la selva tropical, de tronco recto con aletones en la base. Puede superar los 50 metros de altura y su copa se extiende en forma de sombrilla. Fue considerado sagrado por los mayas, y sus frutos contienen una fibra algodonosa.','Necesita mucho espacio abierto: no la plantes cerca de casas ni tuberías. Prefiere pleno sol y riego frecuente durante sus primeros años.'),
(2,'Flor de mayo','Plumeria rubra','https://picsum.photos/seed/flor-de-mayo/600/400','Clima cálido y seco','Árbol pequeño de flores muy fragantes en tonos blancos, rosas y amarillos. Pierde sus hojas en la temporada seca y florece antes de que vuelvan a salir. Es muy usada en ofrendas y jardines.','Pleno sol y riego moderado, casi nulo en invierno. Su savia blanca puede irritar la piel, usa guantes al podar.'),
(3,'Sábila','Aloe vera','https://picsum.photos/seed/sabila-aloe/600/400','Zonas áridas y soleadas','Suculenta de hojas gruesas y carnosas que guardan un gel transparente. Se usa tradicionalmente para aliviar quemaduras leves y como humectante de la piel.','Luz brillante y un sustrato que drene bien. Riega cada dos o tres semanas y deja secar la tierra entre riegos.'),
(4,'Hierbabuena','Mentha spicata','https://picsum.photos/seed/hierbabuena/600/400','Suelos húmedos','Hierba aromática perenne de hojas verdes y sabor fresco. Se usa en infusiones, bebidas y platillos, y es muy fácil de multiplicar por esquejes.','Riego frecuente y sombra parcial. Siémbrala en su propia maceta porque sus raíces se extienden y desplazan a otras plantas.'),
(5,'Albahaca','Ocimum basilicum','https://picsum.photos/seed/albahaca/600/400','Clima templado y cálido','Hierba anual de hojas tiernas y aroma intenso, muy usada en la cocina mediterránea y mexicana.','Necesita unas seis horas de sol al día. Riega con regularidad sin encharcar y pellizca las flores para que produzca más hojas.'),
(6,'Lavanda','Lavandula angustifolia','https://picsum.photos/seed/lavanda/600/400','Suelos secos y soleados','Arbusto aromático de flores moradas en espigas. Se cultiva por su perfume y atrae abejas y mariposas.','Pleno sol y suelo con muy buen drenaje. Riega poco y poda después de la floración para mantenerla compacta.'),
(7,'Monstera','Monstera deliciosa','https://picsum.photos/seed/monstera/600/400','Selva tropical','Planta trepadora de hojas grandes y brillantes con cortes y perforaciones naturales. Es una de las plantas de interior más populares.','Luz brillante indirecta. Riega cuando la capa superior de la tierra esté seca. Es tóxica para perros y gatos si la muerden.'),
(8,'Lengua de suegra','Dracaena trifasciata','https://picsum.photos/seed/lengua-de-suegra/600/400','Bosques tropicales de África','Planta de hojas rígidas, verticales y con bordes amarillos. Es muy resistente y tolera poca luz y descuidos de riego.','Riega cada dos o tres semanas y evita el exceso de agua, que pudre la raíz. Puede ser tóxica para mascotas.'),
(9,'Orquídea mariposa','Phalaenopsis amabilis',NULL,'Bosques tropicales húmedos','Orquídea epífita de flores amplias y duraderas que parecen alas de mariposa. Crece sobre otros árboles sin dañarlos.','Luz indirecta y riego semanal por inmersión, dejando escurrir bien. Usa sustrato de corteza y no dejes agua acumulada en el centro de la planta.'),
(10,'Cempasúchil','Tagetes erecta','https://picsum.photos/seed/cempasuchil/600/400','Climas templados de México','Flor de intenso color naranja y amarillo, símbolo del Día de Muertos. Su aroma fuerte ayuda a alejar algunos insectos del huerto.','Pleno sol y riego regular. Se siembra en primavera para que florezca a finales del año.'),
(11,'Nopal','Opuntia ficus-indica',NULL,'Zonas áridas y semiáridas','Cactus de palas planas y comestibles, llamadas nopales, que produce frutos dulces conocidos como tunas.','Pleno sol y suelo arenoso con buen drenaje. Riega muy poco. Manéjalo con cuidado: tiene espinas diminutas que se clavan con facilidad.'),
(12,'Manzanilla','Matricaria chamomilla','https://picsum.photos/seed/manzanilla/600/400','Praderas y climas templados','Hierba anual de pequeñas flores blancas con centro amarillo, similares a margaritas. Sus flores secas se usan en infusiones.','Sol o semisombra y riego moderado. Cosecha las flores cuando estén completamente abiertas.');
/*!40000 ALTER TABLE `Enciclopedia` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `EnciclopediaCategoria`
--

DROP TABLE IF EXISTS `EnciclopediaCategoria`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `EnciclopediaCategoria` (
  `planta_id` int(11) NOT NULL,
  `categoria_id` int(11) NOT NULL,
  PRIMARY KEY (`planta_id`,`categoria_id`),
  KEY `categoria_id` (`categoria_id`),
  CONSTRAINT `EnciclopediaCategoria_ibfk_1` FOREIGN KEY (`categoria_id`) REFERENCES `Categoria` (`id`) ON DELETE CASCADE,
  CONSTRAINT `EnciclopediaCategoria_ibfk_2` FOREIGN KEY (`planta_id`) REFERENCES `Enciclopedia` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `EnciclopediaCategoria`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `EnciclopediaCategoria` WRITE;
/*!40000 ALTER TABLE `EnciclopediaCategoria` DISABLE KEYS */;
INSERT INTO `EnciclopediaCategoria` VALUES
(1,1),
(2,1),
(2,2),
(6,2),
(9,2),
(10,2),
(7,3),
(8,3),
(9,3),
(3,4),
(8,4),
(11,4),
(4,5),
(5,5),
(6,5),
(12,5),
(3,6),
(4,6),
(10,6),
(12,6),
(5,7),
(11,7);
/*!40000 ALTER TABLE `EnciclopediaCategoria` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `Favoritos`
--

DROP TABLE IF EXISTS `Favoritos`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `Favoritos` (
  `usuario_id` int(11) NOT NULL,
  `planta_id` int(11) NOT NULL,
  PRIMARY KEY (`usuario_id`,`planta_id`),
  KEY `planta_id` (`planta_id`),
  CONSTRAINT `Favoritos_ibfk_1` FOREIGN KEY (`usuario_id`) REFERENCES `Usuario` (`id`),
  CONSTRAINT `Favoritos_ibfk_2` FOREIGN KEY (`planta_id`) REFERENCES `Enciclopedia` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Favoritos`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `Favoritos` WRITE;
/*!40000 ALTER TABLE `Favoritos` DISABLE KEYS */;
INSERT INTO `Favoritos` VALUES
(3,2),
(3,3),
(2,4),
(2,5),
(3,5),
(4,5),
(7,5),
(2,6),
(5,6),
(3,7),
(5,9),
(4,10),
(2,12);
/*!40000 ALTER TABLE `Favoritos` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `Login`
--

DROP TABLE IF EXISTS `Login`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `Login` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `Correo` varchar(150) DEFAULT NULL,
  `Nombre` varchar(60) DEFAULT NULL,
  `Contraseña` varchar(250) DEFAULT NULL,
  `rol` varchar(20) NOT NULL DEFAULT 'usuario',
  `fecha_registro` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Login`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `Login` WRITE;
/*!40000 ALTER TABLE `Login` DISABLE KEYS */;
INSERT INTO `Login` VALUES
(2,'prueba@correo.com','Prueba','$2b$12$AETzkt/gILAy4bX1JaEPRuE34IERsQ9Gu.2/CO/W3ZxKirl003npO','usuario','2026-11-30 08:56:46'),
(3,'williansemmanuelroquesantoyo@gmail.com','willians','$2b$12$.09O0K6WvEWUhanYuXcfpua4PE.Jn9Rsqdg2pTYbYclJ/Ql7W..FC','usuario','2026-11-30 09:29:00'),
(4,'ana@pochota.com','Ana Torres','$2b$12$dSWmlnprT9r/cIXfqCJs9u97Hwp3ScJtF2zhPJOZycofTt20EXd8W','usuario','2026-11-30 04:57:47'),
(5,'luis@pochota.com','Luis Pérez','$2b$12$dSWmlnprT9r/cIXfqCJs9u97Hwp3ScJtF2zhPJOZycofTt20EXd8W','usuario','2026-11-30 04:57:47'),
(6,'sofia@pochota.com','Sofía Ramírez','$2b$12$dSWmlnprT9r/cIXfqCJs9u97Hwp3ScJtF2zhPJOZycofTt20EXd8W','usuario','2026-11-30 04:57:47'),
(7,'roquesantoyowilliansemanuel@gmail.com','willians21','$2b$12$Zt829K.KVWVqqwIfSFSIx.kBwHHnoV5tIbpOEbKlum4fQZFdHhdlW','usuario','2026-12-01 05:03:59'),
(8,'frijol@queso.mx','wi','$2b$12$75r0Kek7LX/IyLPSOFQTU.HqW16dPkNeT5wY9rdwx5NYKy1wiIkke','usuario','2026-12-01 05:27:55');
/*!40000 ALTER TABLE `Login` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `Notificaciones`
--

DROP TABLE IF EXISTS `Notificaciones`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `Notificaciones` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `usuario_id` int(11) NOT NULL,
  `comentario_id` int(11) NOT NULL,
  `leida` tinyint(1) NOT NULL DEFAULT 0,
  `fecha_notificacion` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`),
  KEY `usuario_id` (`usuario_id`),
  KEY `comentario_id` (`comentario_id`),
  CONSTRAINT `Notificaciones_ibfk_1` FOREIGN KEY (`usuario_id`) REFERENCES `Usuario` (`id`),
  CONSTRAINT `Notificaciones_ibfk_2` FOREIGN KEY (`comentario_id`) REFERENCES `Comentarios` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Notificaciones`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `Notificaciones` WRITE;
/*!40000 ALTER TABLE `Notificaciones` DISABLE KEYS */;
INSERT INTO `Notificaciones` VALUES
(1,3,1,1,'2026-11-24 08:57:47'),
(2,3,2,1,'2026-11-24 10:57:47'),
(3,3,7,0,'2026-11-27 06:57:47'),
(4,4,3,0,'2026-11-25 06:57:47'),
(5,4,4,0,'2026-11-25 09:57:47'),
(6,4,8,0,'2026-11-28 07:57:47'),
(7,5,5,0,'2026-11-26 05:57:47'),
(8,5,6,0,'2026-11-26 08:57:47'),
(9,5,9,0,'2026-11-29 08:57:47'),
(10,5,10,0,'2026-11-29 10:57:47'),
(11,4,11,0,'2026-12-01 03:05:18'),
(12,5,12,0,'2026-12-01 05:13:44'),
(13,3,13,0,'2026-12-01 05:25:27'),
(14,3,14,0,'2026-12-01 05:37:21'),
(15,7,16,0,'2026-12-01 07:44:20');
/*!40000 ALTER TABLE `Notificaciones` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `Publicacion`
--

DROP TABLE IF EXISTS `Publicacion`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `Publicacion` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `Usuario_id` int(11) NOT NULL,
  `Contenido` text DEFAULT NULL,
  `Foto_publicacion` varchar(3000) DEFAULT NULL,
  `Fecha_publicacion` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`),
  KEY `Usuario_id` (`Usuario_id`),
  CONSTRAINT `Publicacion_ibfk_1` FOREIGN KEY (`Usuario_id`) REFERENCES `Usuario` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Publicacion`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `Publicacion` WRITE;
/*!40000 ALTER TABLE `Publicacion` DISABLE KEYS */;
INSERT INTO `Publicacion` VALUES
(1,3,'Mi monstera sacó su primera hoja con cortes. Llevaba meses esperando este momento.','https://picsum.photos/seed/pub-monstera/600/400','2026-11-24 04:57:47'),
(2,4,'Cosecha de albahaca de este fin de semana. Ya no compro hierbas en el súper.','https://picsum.photos/seed/pub-albahaca/600/400','2026-11-25 04:57:47'),
(3,5,'¿Alguien sabe por qué las hojas de mi orquídea se están poniendo flácidas? Riego una vez por semana.',NULL,'2026-11-26 04:57:47'),
(4,3,'Tip: antes de regar una suculenta, mete un dedo en la tierra. Si sigue húmeda, espera unos días.',NULL,'2026-11-27 04:57:47'),
(5,4,'El cempasúchil ya empezó a florecer en mi patio. Se viene temporada de ofrendas.','https://picsum.photos/seed/pub-cempasuchil/600/400','2026-11-28 04:57:47'),
(6,5,'Mi lavanda sobrevivió al verano. Gracias a todos por los consejos.','https://picsum.photos/seed/pub-lavanda/600/400','2026-11-29 04:57:47'),
(7,3,'se me antojo un tamalitos de hierba santa',NULL,'2026-12-01 03:06:17'),
(8,7,'que antojo de unos tacos de 2x1',NULL,'2026-12-01 05:38:05'),
(9,7,'saaa',NULL,'2026-12-01 08:29:47');
/*!40000 ALTER TABLE `Publicacion` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `Usuario`
--

DROP TABLE IF EXISTS `Usuario`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `Usuario` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `login_id` int(11) NOT NULL,
  `nombre_usuario` varchar(60) NOT NULL,
  `foto_perfil` varchar(500) DEFAULT NULL,
  `biografia` varchar(250) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `login_id` (`login_id`),
  UNIQUE KEY `nombre_usuario` (`nombre_usuario`),
  CONSTRAINT `fk_usuario_login` FOREIGN KEY (`login_id`) REFERENCES `Login` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Usuario`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `Usuario` WRITE;
/*!40000 ALTER TABLE `Usuario` DISABLE KEYS */;
INSERT INTO `Usuario` VALUES
(1,2,'prueba',NULL,NULL),
(2,3,'willians',NULL,NULL),
(3,4,'ana_plantas',NULL,'amante de los pugs y el tomate con tierra'),
(4,5,'luis_verde',NULL,'Cuido un huerto pequeño en mi patio.'),
(5,6,'sofi_jardin',NULL,'Aprendiendo a cuidar orquídeas y aromáticas.'),
(6,7,'willians21',NULL,NULL),
(7,8,'wil',NULL,NULL);
/*!40000 ALTER TABLE `Usuario` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*M!100616 SET NOTE_VERBOSITY=@OLD_NOTE_VERBOSITY */;

-- Dump completed on 2026-12-03 21:42:33
