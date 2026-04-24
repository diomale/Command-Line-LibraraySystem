-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema cli_schema
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `cli_schema` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci ;
USE `cli_schema` ;

-- -----------------------------------------------------
-- Table `cli_schema`.`authors`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `cli_schema`.`authors` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(150) NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `cli_schema`.`categories`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `cli_schema`.`categories` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `genre_name` VARCHAR(150) NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `cli_schema`.`books`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `cli_schema`.`books` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `title` VARCHAR(150) NULL,
  `isbn` VARCHAR(20) NULL,
  `status` ENUM("Available", "Borrowed") DEFAULT "Available",
  PRIMARY KEY (`id`),
  UNIQUE INDEX `title_UNIQUE` (`title` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `cli_schema`.`users`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `cli_schema`.`users` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `username` VARCHAR(150) NULL,
  `email` VARCHAR(150) NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `cli_schema`.`transaction`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `cli_schema`.`transaction` (
  `loan_id` INT NOT NULL AUTO_INCREMENT,
  `books_id` INT NOT NULL,
  `users_id` INT NOT NULL,
  `borrow_date` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `return_date` TIMESTAMP NULL,
  PRIMARY KEY (`loan_id`),
  INDEX `fk_transaction_books_idx` (`books_id` ASC) VISIBLE,
  INDEX `fk_transaction_users1_idx` (`users_id` ASC) VISIBLE,
  CONSTRAINT `fk_transaction_books`
    FOREIGN KEY (`books_id`)
    REFERENCES `cli_schema`.`books` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_transaction_users1`
    FOREIGN KEY (`users_id`)
    REFERENCES `cli_schema`.`users` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
