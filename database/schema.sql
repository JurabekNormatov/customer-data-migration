CREATE DATABASE IF NOT EXISTS faktura_db;
USE faktura_db;

CREATE TABLE IF NOT EXISTS kunde (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kname VARCHAR(255) UNIQUE,
    projectNr VARCHAR(55) UNIQUE,
    unit VARCHAR(10),
    unitSize INT,
    price DECIMAL(10,2),
    exAmount INT
);

CREATE TABLE IF NOT EXISTS alias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kunden_id INT,
    alias VARCHAR(250),
    FOREIGN KEY (kunden_id) REFERENCES kunde(id)
);

CREATE TABLE IF NOT EXISTS blocks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kunden_id INT,
    regex VARCHAR(250),
    FOREIGN KEY (kunden_id) REFERENCES kunde(id)
);

CREATE TABLE IF NOT EXISTS excludes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kunden_id INT,
    excl VARCHAR(250),
    FOREIGN KEY (kunden_id) REFERENCES kunde(id)
);