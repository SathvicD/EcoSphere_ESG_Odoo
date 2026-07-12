CREATE DATABASE IF NOT EXISTS ecosphere CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE ecosphere;

CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(190) NOT NULL,
  email VARCHAR(190) NOT NULL,
  phone VARCHAR(30) NOT NULL,
  password_hash VARBINARY(255) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  UNIQUE KEY uniq_users_email (email)
);

-- Optional: helpful index
CREATE INDEX idx_users_created_at ON users(created_at);

