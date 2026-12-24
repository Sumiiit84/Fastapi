create database exam;
use exam;
create table postoffice(office_id int primary key, name varchar(50), city varchar(20), state varchar(50), pincode varchar(20), opening_date date);
create table employee(emp_id int primary key, name varchar(50), designation varchar(50), salary int , hire_data date, office_id int, foreign key(office_id) references postoffice(office_id));
drop table employee;
insert into postoffice(office_id, name, city, state, pincode, opening_date)
values
(1 , 'marketyard', 'pune','Maharashtra', '411037', '2005-08-15'),
(2 , 'salisburypark', 'pune','Maharashtra', '411036', '2004-07-25'),
(3 , 'swarget', 'pune','Maharashtra', '411030', '2003-03-14'),
(4 , 'kothrud', 'pune','Maharashtra', '411004', '2001-08-15'),
(5 , 'marketyard', 'pune','Maharashtra', '411037', '2005-08-15');

insert into employee(emp_id, name , designation, salary, hire_data, office_id)
values
(101 , 'Sumit', 'HR', 20000 , '2026-01-01', 1),
(102 , 'Manas', 'Software Engineer', 30000 , '2026-02-02', 2),
(103 , 'Kartik', 'Manager', 40000 , '2026-03-03', 3),
(104 , 'Mahesh', 'Watchmen', 50000 , '2026-04-04', 4),
(105, 'Rohan', 'HR', 20000 , '2026-01-01', 5);

select \* from employee where hire_data> '2020-12-31';

select designation ,avg(salary) as Average_salary from employee group by designation;

select \* from employee where name like 'M%';

select \* from employee order by salary desc limit 3;

select substr(name , 1, 3) as three_latters from employee;

select name ,instr(name , 'a') from employee;

select \* from employee where salary >= 30000 and salary <= 50000;

update postoffice set state = 'Haryana' where office_id = 1;
select \* from employee as e
inner join postoffice as p on e.office_id = p.office_id;

select _ from employee;
select _ from postoffice;

insert into employee values(106, 'Rohan', 'HR', 20000 , '2026-01-01', null);
select \* from employee as e
left join postoffice as p on e.office_id = p.office_id where e.office_id is null;
