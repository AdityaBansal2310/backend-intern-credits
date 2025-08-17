-- Users table
CREATE TABLE IF NOT EXISTS users (
  user_id BIGINT PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  name VARCHAR(255) NOT NULL
);

-- Credits table
CREATE TABLE IF NOT EXISTS credits (
  user_id BIGINT PRIMARY KEY,
  credits INT NOT NULL DEFAULT 0,
  last_updated TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_credits_user FOREIGN KEY (user_id) REFERENCES users(user_id)
);
