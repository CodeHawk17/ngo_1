-- ══════════════════════════════════════════════════════════════
--  Run: mysql -u root -p flask_login < update_db2.sql
-- ══════════════════════════════════════════════════════════════

DROP PROCEDURE IF EXISTS safe_add_column;
DELIMITER //
CREATE PROCEDURE safe_add_column(IN tbl VARCHAR(64), IN col VARCHAR(64), IN col_def VARCHAR(200))
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM information_schema.COLUMNS
        WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = tbl AND COLUMN_NAME = col
    ) THEN
        SET @sql = CONCAT('ALTER TABLE `', tbl, '` ADD COLUMN `', col, '` ', col_def);
        PREPARE stmt FROM @sql; EXECUTE stmt; DEALLOCATE PREPARE stmt;
    END IF;
END //
DELIMITER ;

-- Activities column (comma-separated list)
CALL safe_add_column('students', 'activities',   'TEXT');

-- Grades/marks columns
CALL safe_add_column('students', 'marks_math',    'INT DEFAULT NULL');
CALL safe_add_column('students', 'marks_english', 'INT DEFAULT NULL');
CALL safe_add_column('students', 'marks_science', 'INT DEFAULT NULL');
CALL safe_add_column('students', 'marks_hindi',   'INT DEFAULT NULL');
CALL safe_add_column('students', 'marks_sst',     'INT DEFAULT NULL');
CALL safe_add_column('students', 'total_marks',   'INT DEFAULT NULL');
CALL safe_add_column('students', 'grade',         'VARCHAR(5)');
CALL safe_add_column('students', 'remarks',       'TEXT');
CALL safe_add_column('students', 'created_at',    'TIMESTAMP DEFAULT CURRENT_TIMESTAMP');

DROP PROCEDURE IF EXISTS safe_add_column;
SELECT 'update_db2 done!' AS status;