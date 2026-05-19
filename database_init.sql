USE passengers_db;

DROP TABLE IF EXISTS passengers;

CREATE TABLE passengers (
    passenger_id INT,
    survived BOOLEAN,
    passenger_class INT,
    full_name TEXT,
    gender VARCHAR(10),

    age FLOAT NULL,

    siblings_spouses INT,
    parents_children INT,

    ticket_number VARCHAR(50),
    fare DECIMAL(10,2),

    cabin VARCHAR(50) NULL,
    embarked VARCHAR(5) NULL
);

LOAD DATA INFILE '/data-import/titanic.csv'
INTO TABLE passengers
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(
    passenger_id,
    survived,
    passenger_class,
    full_name,
    gender,
    @temp_age,
    siblings_spouses,
    parents_children,
    ticket_number,
    fare,
    @temp_cabin,
    @temp_embarked
)
SET
    age = NULLIF(@temp_age, ''),
    cabin = NULLIF(@temp_cabin, ''),
    embarked = NULLIF(@temp_embarked, '');
