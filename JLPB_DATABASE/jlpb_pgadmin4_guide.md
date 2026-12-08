# JLPB Database Guide (pgAdmin 4)

Nasa folder na ito (`JLPB_DATABASE`) ang SQL setup file para sa database ng project.

## Detalye ng Database
- **Database Name:** `jlpb_school_db`
- **Host:** `localhost`
- **Port:** `5432`
- **Username:** `postgres`
- **Tables:**
  - `jlpb_students`
  - `jlpb_teachers`

## Paano Makita sa pgAdmin 4
1. Buksan ang **pgAdmin 4**.
2. Sa kaliwang panel, i-expand ang **Servers** -> **PostgreSQL** -> **Databases**.
3. I-right-click ang **Databases** at piliin ang **Refresh...** para makita ang `jlpb_school_db`.
4. I-expand ang `jlpb_school_db` -> **Schemas** -> **public** -> **Tables** para makita ang `jlpb_students` at `jlpb_teachers`.
5. Kung gusto mong i-run ulit nang mano-mano ang SQL script, buksan ang `jlpb_create_database.sql` sa **Query Tool** ng pgAdmin 4.
