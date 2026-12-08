-- ============================================================
-- JLPB School Management Database Setup Script (pgAdmin 4)
-- Database Name: jlpb_school_db
-- ============================================================

-- 1. Create the database (run this while connected to 'postgres' database in pgAdmin 4)
CREATE DATABASE jlpb_school_db
    WITH
    OWNER = postgres
    ENCODING = 'UTF8'
    CONNECTION LIMIT = -1;

-- 2. After creating jlpb_school_db, connect to 'jlpb_school_db' in pgAdmin 4
--    and run `python manage.py migrate` in Django, or inspect the tables below:
--    - jlpb_students (id, jlpb_student_id, jlpb_first_name, jlpb_last_name, jlpb_email, jlpb_course, jlpb_year_level)
--    - jlpb_teachers (id, jlpb_teacher_id, jlpb_first_name, jlpb_last_name, jlpb_email, jlpb_department, jlpb_specialization)
