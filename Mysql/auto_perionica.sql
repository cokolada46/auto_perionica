-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3308
-- Generation Time: Feb 24, 2026 at 04:57 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET FOREIGN_KEY_CHECKS=0;
SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `auto_perionica`
--
CREATE DATABASE IF NOT EXISTS `auto_perionica` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE `auto_perionica`;

-- --------------------------------------------------------

--
-- Table structure for table `klijenti`
--

DROP TABLE IF EXISTS `klijenti`;
CREATE TABLE IF NOT EXISTS `klijenti` (
  `id` int(11) NOT NULL,
  `ime` varchar(100) NOT NULL,
  `prezime` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `slika` varchar(255) NOT NULL,
  `datum_rodjenja` date NOT NULL,
  `telefon` varchar(20) NOT NULL,
  `drzava` varchar(100) NOT NULL,
  `adresa` varchar(100) NOT NULL,
  `grad` varchar(100) NOT NULL,
  `postanski_broj` varchar(100) NOT NULL,
  `vozila` varchar(255) NOT NULL,
  `registracija` varchar(255) NOT NULL,
  `tip_vozila` varchar(255) NOT NULL,
  KEY `fk_klijenti_korisnici` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `klijenti`
--

INSERT INTO `klijenti` (`id`, `ime`, `prezime`, `email`, `slika`, `datum_rodjenja`, `telefon`, `drzava`, `adresa`, `grad`, `postanski_broj`, `vozila`, `registracija`, `tip_vozila`) VALUES
(49, 'Pavle', 'Milosevic', 'pavlemilosevic@gmail.com', '1b81e11032724a19b1f8076b0b41e168_Masked.jpg', '2007-09-27', '063-1223-449', 'Srbija', 'Dušanova 23', 'Niš', '18000', '2', 'NS 231-RV\r\nBG 512-RV', 'Golf 4\r\nFord F-150'),
(51, 'Radivoje', 'Zivkovic', 'rada.zivkovic@outlook.com', '908f7cb4d410413e836084731ef6073d_Magic.jpg', '2008-11-27', '061-2234-991', 'Srbija', 'Vožda Karađorđa', 'Niš', '18000', '1', 'NS 231-RV', 'BMW X3'),
(52, 'Vojislav', 'Nikolic', 'vojanikolic871@gmail.com', '', '2009-03-15', '061-2751-235', 'Srbija', 'Nade Tomić 2', 'Niš', '18000', '2', 'NS 310-RV\r\nNS 354-RV', 'Audi S5\r\nVolkswagen Taos');

-- --------------------------------------------------------

--
-- Table structure for table `korisnici`
--

DROP TABLE IF EXISTS `korisnici`;
CREATE TABLE IF NOT EXISTS `korisnici` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `ime` varchar(100) NOT NULL,
  `prezime` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `lozinka` varchar(255) NOT NULL,
  `rola` varchar(50) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=58 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `korisnici`
--

INSERT INTO `korisnici` (`id`, `ime`, `prezime`, `email`, `lozinka`, `rola`) VALUES
(1, 'Nikola', 'Mitic', 'nikolamitic@gmail.com', 'scrypt:32768:8:1$KUSFXyiGkHuznpUD$a7069562f58a7a504d0c0f676f990a38857cd181ac695ac21e3a0a9910d2fee258bc4e491c779c84fd451b97b4dce7a2c230cc8e544a17e500dba8602eacedce', 'Administrator'),
(45, 'Igor', 'Mikic', 'igor.mikic@gmail.com', 'scrypt:32768:8:1$pWHfPUAW3Wy2aeEz$56b1af031f64e7e8d60d847d2b25bf6b40f866c7c608cfcd074fdddc1ca3137abbebc7ae401fdab63c6e7293b8a041669f352fe2da4ad479a1488b41ff061072', 'Administrator'),
(46, 'Stefan', 'Stefanovic', 'stefanstefanovic@gmail.com', 'scrypt:32768:8:1$mAbB9S7Dm9eVdzQn$f9e9a0b11fd16f8f8836903b183c626fd93a9a125beb904faaa02e3daf18e1837426abcdf2ac3b570cdd410f5060c3a97a91eb2519bf65a8dc469acdbb28c5a3', 'Radnik'),
(47, 'Marko', 'Rasic', 'marko.rasic12@hotmail.com', 'scrypt:32768:8:1$neVQxXSQykEBNNJ4$c2a2e31a7cb019f1180bc24757ac3095ec25024391b01912849d50f0c28b2f5593c4db915e3cdcf8e305c999f460b4f9621c62d0aef3c1e613b51aa841199254', 'Klijent'),
(48, 'Lazar', 'Petrovic', 'laza762@outlook.com', 'scrypt:32768:8:1$VbkFu2kO20JzRHCE$bb12ca1a05297bb8e15d5effdcb96b2dc124334f26f506efd906969219ebeeb9249778d19006c44fcc10708bdda9f8ce41df731c3c80fd8f8cbf244941e1146b', 'Radnik'),
(49, 'Pavle', 'Milosevic', 'pavlemilosevic@gmail.com', 'scrypt:32768:8:1$UpfRTuJ211NNNvxz$a444ff0a545f29c5111171582429b21611cfe7007f057cb79f87192fe65a6e8b3809314685938a0c62c7b7e060206bd25a4b874592fa7b1375057e9c04ca93d2', 'Klijent'),
(50, 'Bogdan', 'Ilic', 'bogdanilic@hotmail.com', 'scrypt:32768:8:1$pDZtEYZefSBcM9os$0fcbe0ab60a8f41f11a8e7c4106270d1c0e17ee0c1e891082eb1ead5fd4d5a8f404cc5cd26f80ddc194b72d2f5fa6282e2ee28f9060feddac7d235fcf76d3a0b', 'Radnik'),
(51, 'Radivoje', 'Zivkovic', 'rada.zivkovic@outlook.com', 'scrypt:32768:8:1$GVtboMWGMUDTI8Lb$3a81611a6ea77f5aff98a5165d80972f74afae8d89d1225ad2244f9ef0236a34713535047496d536c658a000c92132b054c8811866151206cdbf6fee471d33f7', 'Klijent'),
(52, 'Vojislav', 'Nikolic', 'vojanikolic871@gmail.com', 'scrypt:32768:8:1$C5fM7hXMMu8H1D4k$052b9298b70ced7863b479f3313254be144516c66d4a343f34b966c0d13e922c122dfea1bb4e5eaf977422c43b543069b4dfdef7fd1bca5b2272967a0f28bb35', 'Klijent'),
(53, 'Luka', 'Pasic', 'luka.pasic@hotmail.com', 'scrypt:32768:8:1$6JzF9c2IR11hFyGd$ae7ae49622395df5384f1d4defd5fe6972764e79d3bbc2fa50ef4d033f1c931f57c500c4d98997cb72508ad2751de7d04afac6a7cc77936030a023d1c34f282e', 'Radnik'),
(54, 'Ilija', 'Djordjevic', 'ilijacar72@gmail.com', 'scrypt:32768:8:1$IohUKlS6uBFpSykw$79f7ffd2f605dc73d5ca2ffc04fb24667944a2e76cc6c081a6569b94deeed4c8a77fd7795c41eb75ec2d0ec2d03b9fe8c5034cf41d416582bac48919126538fb', 'Radnik'),
(55, 'Uros', 'Zlatkovic', 'uroszlatkovic@hotmail.com', 'scrypt:32768:8:1$RIPRF3FuHAUyoQZS$927c387a645e02dea779c37490bb3374e1524232821ae38f767ffd37269189c76590a3154074880434684da370604ca4f8a9214f15ca06cce1054fe9051ac5d7', 'Klijent'),
(56, 'Vasilije', 'Mitic', 'vasa.mitke87@outlook.com', 'scrypt:32768:8:1$E0gOCLPSuj8vdiev$cc8bd6cb15e5448800028dad6befd66409c82dcdab34e6fecd386a4a27731584f115c2165620eec57433e8ca8dc7e3a72f91e1ea9c3f3d82e8e6363040e565db', 'Radnik');

-- --------------------------------------------------------

--
-- Table structure for table `radnici`
--

DROP TABLE IF EXISTS `radnici`;
CREATE TABLE IF NOT EXISTS `radnici` (
  `id` int(11) NOT NULL,
  `ime` varchar(100) NOT NULL,
  `prezime` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `slika` varchar(255) NOT NULL,
  `datum_rodjenja` date NOT NULL,
  `telefon` varchar(20) NOT NULL,
  `datum_zaposlenja` date NOT NULL,
  `pozicija` varchar(100) NOT NULL,
  `radno_vreme` varchar(100) NOT NULL,
  `plata` varchar(100) NOT NULL,
  `grad` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  `napomena` varchar(255) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `radnici`
--

INSERT INTO `radnici` (`id`, `ime`, `prezime`, `email`, `slika`, `datum_rodjenja`, `telefon`, `datum_zaposlenja`, `pozicija`, `radno_vreme`, `plata`, `grad`, `status`, `napomena`) VALUES
(46, 'Stefan', 'Stefanovic', 'stefanstefanovic@gmail.com', '1a82766b651b4f9dbded123012fda08f_Snoopy.jpg', '1998-12-04', '061-2564-165', '2018-11-17', 'Perač', '12:30-17:30', '500', 'Niš', 'Aktivan', 'Timski rad'),
(53, 'Luka', 'Pasic', 'luka.pasic@hotmail.com', '', '1992-11-26', '061-1218-671', '2009-01-16', 'Polirač', '8:30-13:30', '900', 'Novi Sad', 'Na odmoru', ''),
(54, 'Ilija', 'Djordjevic', 'ilijacar72@gmail.com', '827fb25435d540298b6c26b3a1baecaa_Galaxzzy.jpg', '2001-06-22', '063-2521-314', '2016-07-19', 'Usisivač', '17:30-22:30', '500', 'Suspendovan', 'Bolovanje', 'Ima dobru komunikaciju sa klijentima.\r\nPoštuje radno vreme i interne procedure.\r\nPokazuje profesionalan odnos prema poslu.'),
(56, 'Vasilije', 'Mitic', 'vasa.mitke87@outlook.com', 'facf961ffa804689a6c5c7b551d94cd9_music_girl.jpg', '2003-08-19', '061-2245-231', '2021-09-28', 'Perač', '12:30-17:30', '700', 'Beograd', 'Suspendovan', 'Neposlusan.');

-- --------------------------------------------------------

--
-- Table structure for table `radnik_klijent`
--

DROP TABLE IF EXISTS `radnik_klijent`;
CREATE TABLE IF NOT EXISTS `radnik_klijent` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `radnik_id` int(11) NOT NULL,
  `klijent_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `unique_radnik_klijent` (`radnik_id`,`klijent_id`),
  KEY `fk_klijent_radnik` (`klijent_id`)
) ENGINE=InnoDB AUTO_INCREMENT=61 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `radnik_klijent`
--

INSERT INTO `radnik_klijent` (`id`, `radnik_id`, `klijent_id`) VALUES
(57, 46, 49),
(60, 46, 52),
(58, 54, 49),
(59, 56, 51);

--
-- Constraints for dumped tables
--

--
-- Constraints for table `klijenti`
--
ALTER TABLE `klijenti`
  ADD CONSTRAINT `fk_klijenti_korisnici` FOREIGN KEY (`id`) REFERENCES `korisnici` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `radnici`
--
ALTER TABLE `radnici`
  ADD CONSTRAINT `fk_radnici_korisnici` FOREIGN KEY (`id`) REFERENCES `korisnici` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `radnik_klijent`
--
ALTER TABLE `radnik_klijent`
  ADD CONSTRAINT `fk_klijent_radnik` FOREIGN KEY (`klijent_id`) REFERENCES `klijenti` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_radnik_klijent` FOREIGN KEY (`radnik_id`) REFERENCES `radnici` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;
SET FOREIGN_KEY_CHECKS=1;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
