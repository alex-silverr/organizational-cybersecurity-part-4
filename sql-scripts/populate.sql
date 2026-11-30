-- create test db
CREATE DATABASE IF NOT EXISTS testdb;

-- create two users with access permissions to the test db
CREATE USER IF NOT EXISTS 'foo'@'%' IDENTIFIED BY 'password';
GRANT ALL PRIVILEGES ON testdb.* TO foo@'%';

CREATE USER IF NOT EXISTS 'test'@'%' IDENTIFIED BY 'cheesecake';
GRANT CREATE, ALTER, DROP, INSERT, UPDATE, DELETE, SELECT on testdb.* TO 'test'@'%';

USE testdb;

-- create table containing the token
CREATE TABLE IF NOT EXISTS Misc (
  id int AUTO_INCREMENT PRIMARY KEY,
  other varchar(255)
);

-- instert token
INSERT INTO Misc (other) VALUES ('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'); 

-- create red herring tables

CREATE TABLE IF NOT EXISTS Clients (
  id int AUTO_INCREMENT PRIMARY KEY,
  company_name varchar(255) NOT NULL,
  contact_email varchar(255),
  count int
);

CREATE TABLE IF NOT EXISTS Contacts (
  id int AUTO_INCREMENT PRIMARY KEY,
  first_name varchar(255) NOT NULL,
  last_name varchar(255) NOT NULL,
  contact_email varchar(255)
);

CREATE TABLE IF NOT EXISTS Integrations (
  id int AUTO_INCREMENT PRIMARY KEY,
  app varchar(255) NOT NULL,
  active TINYINT(1)
);

-- populate red herring tables

INSERT INTO Clients (company_name, contact_email, count)
VALUES
('Huntress', 'someone@huntress.io', 6),
('Tanium', 'contact@tanium.com', 3),
('Recorded Future', 'hrcontact@recorded.future', 2),
('HackerOne', 'inquiries@hacker.one', 1),
('Jamf', 'contact@jamf.io', 5),
('eSentire', 'placeholder@e.sentire', 2);

INSERT INTO Contacts (first_name, last_name, contact_email)
VALUES
('Athena', 'Smith', 'someone@huntress.io'),
('John', 'Silverhand', 'contact@tanium.com'),
('Yoshida', 'Mirai', 'hrcontact@recorded.future'),
('Keanu', 'Reeves', 'inquiries@hacker.one'),
('Henry Dorsett', 'Case', 'contact@jamf.io'),
('Rick', 'Deckard', 'placeholder@e.sentire');
