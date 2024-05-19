CREATE USER 'luca' @'localhost' IDENTIFIED BY '0608';

GRANT ALL PRIVILEGES ON *.* TO 'luca' @'localhost' WITH GRANT OPTION;

FLUSH PRIVILEGES;

CREATE DATABASE teaching_management_system;