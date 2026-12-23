DROP TABLE IF EXISTS requests, fees, schedule, enrollments, courses, students;

CREATE TABLE students (
    id INT PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    department TEXT NOT NULL,
    level INT NOT NULL
);

CREATE TABLE courses (
    code TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    credit_hours INT NOT NULL,
    level INT NOT NULL,
    exam_date DATE
);

CREATE TABLE enrollments (
    student_id INT REFERENCES students(id),
    course_code TEXT REFERENCES courses(code),
    semester TEXT NOT NULL,
    grade TEXT,
    PRIMARY KEY (student_id, course_code, semester)
);

CREATE TABLE schedule (
    course_code TEXT REFERENCES courses(code),
    day TEXT NOT NULL,
    start_time TIME NOT NULL,
    room TEXT NOT NULL
);

CREATE TABLE fees (
    student_id INT REFERENCES students(id),
    semester TEXT NOT NULL,
    amount INT NOT NULL,
    paid INT NOT NULL DEFAULT 0
);

CREATE TABLE requests (
    id SERIAL PRIMARY KEY,
    student_id INT REFERENCES students(id),
    type TEXT NOT NULL,
    course_code TEXT REFERENCES courses(code),
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT NOW()
);