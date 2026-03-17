-- ══════════════════════════════════════════════════════════════
--  Safe migration — skips columns that already exist
-- ══════════════════════════════════════════════════════════════

-- Helper procedure to safely add a column
DROP PROCEDURE IF EXISTS safe_add_column;

DELIMITER //
CREATE PROCEDURE safe_add_column(
    IN tbl VARCHAR(64),
    IN col VARCHAR(64),
    IN col_def VARCHAR(200)
)
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM information_schema.COLUMNS
        WHERE TABLE_SCHEMA = DATABASE()
        AND TABLE_NAME = tbl
        AND COLUMN_NAME = col
    ) THEN
        SET @sql = CONCAT('ALTER TABLE `', tbl, '` ADD COLUMN `', col, '` ', col_def);
        PREPARE stmt FROM @sql;
        EXECUTE stmt;
        DEALLOCATE PREPARE stmt;
    END IF;
END //
DELIMITER ;

-- 1. site_users table
CREATE TABLE IF NOT EXISTS site_users (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    username   VARCHAR(100) NOT NULL UNIQUE,
    email      VARCHAR(150) NOT NULL UNIQUE,
    password   VARCHAR(255) NOT NULL,
    full_name  VARCHAR(200),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. feedback columns
CALL safe_add_column('feedback', 'category', "VARCHAR(100) DEFAULT 'General'");
CALL safe_add_column('feedback', 'rating',   'INT DEFAULT 0');
CALL safe_add_column('feedback', 'user_id',  'INT DEFAULT NULL');
CALL safe_add_column('feedback', 'date',     'TIMESTAMP DEFAULT CURRENT_TIMESTAMP');

-- 3. students columns
CALL safe_add_column('students', 'gender',      'VARCHAR(20)');
CALL safe_add_column('students', 'guardian',     'VARCHAR(150)');
CALL safe_add_column('students', 'contact',      'VARCHAR(20)');
CALL safe_add_column('students', 'scholarship',  'VARCHAR(20)');

-- 4. teachers columns
CALL safe_add_column('teachers', 'qualification', 'VARCHAR(100)');
CALL safe_add_column('teachers', 'contact',       'VARCHAR(20)');
CALL safe_add_column('teachers', 'email',         'VARCHAR(150)');

-- Cleanup
DROP PROCEDURE IF EXISTS safe_add_column;

SELECT 'Database updated successfully!' AS status;