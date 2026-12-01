-- create run storage db
CREATE DATABASE IF NOT EXISTS runs_db;

-- create an user with access for writing
CREATE USER IF NOT EXISTS 'runwrite'@'%' IDENTIFIED BY 'scryptkey';
GRANT ALL PRIVILEGES ON runs_db.* TO 'runwrite'@'%';

USE runs_db;

-- create tables
CREATE TABLE IF NOT EXISTS Mode (
    id int AUTO_INCREMENT PRIMARY KEY,
    mode varchar(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS TablesSearched (
    id int AUTO_INCREMENT PRIMARY KEY,
    tablename varchar(255) UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS RunHistory (
    id int AUTO_INCREMENT PRIMARY KEY,
    mode int NOT NULL,
    success TINYINT(1) NOT NULL,
    run_on timestamp NOT NULL DEFAULT current_timestamp(),
    CONSTRAINT fk_mode
    FOREIGN KEY (mode)
    REFERENCES Mode(id)
);

CREATE TABLE IF NOT EXISTS SuccessCredentials(
    id int AUTO_INCREMENT PRIMARY KEY,
    username varchar(255) NOT NULL,
    passwd varchar(255) NOT NULL,
    run int NOT NULL,
    CONSTRAINT fk_success_credentials
    FOREIGN KEY (run)
    REFERENCES RunHistory(id)
);

CREATE TABLE IF NOT EXISTS FailureCredentials(
    id int AUTO_INCREMENT PRIMARY KEY,
    username varchar(255) NOT NULL,
    passwd varchar(255) NOT NULL,
    run int NOT NULL,
    CONSTRAINT fk_failure_credentials
    FOREIGN KEY (run)
    REFERENCES RunHistory(id)
);

CREATE TABLE IF NOT EXISTS FoundTokens(
    id int AUTO_INCREMENT PRIMARY KEY,
    token varchar(255) NOT NULL,
    run int NOT NULL,
    CONSTRAINT fk_token_run
    FOREIGN KEY (run)
    REFERENCES RunHistory(id)
);


-- populate starting tables
INSERT INTO Mode (mode)
VALUES
('dictionary'),
('brute_force');