-- 1. Create a database named CompanyDB.
-- 2. Create a table Employees with the following columns:
-- Employees (EmpID (Integer, Primary Key), EmpName, Salary, JoinDate )
-- 3. Create a table Departments with:
-- Departments (DeptID (Integer, Primary Key), DeptName)

show databases;
create database CompanyDB;
drop database companydb;
use companydb;
create table Employees(emp_id int primary key, empname varchar(50), salary int, joindate date);
create table Departments(dept_id int primary key, deptname varchar(50));

-- Add a column Email (VARCHAR(100)) to the Employees table.
alter table Employees add Email varchar(100);
desc Employees;	

alter table Departments add dept_location varchar(50);

-- Add a NOT NULL Constraint to the Phone column
alter table Employees add phone_no varchar(50) not null;

-- Change the size of the EmpName column from VARCHAR (50) to VARCHAR (100).
alter table Employees modify empname varchar(100);

-- Drop the primary key Constraint from Departments
show create table Departments;
alter table Departments drop primary key;

-- Create a foreign key constraint between two tables
alter table Departments add foreign key(dept_id) references Employees(emp_id);

-- 10.Rename the column EmpName to EmployeeName.
alter table Employees rename column  empname to EmployeeName;

-- 11.Apply a CHECK constraint on the Age and Salary columns.
alter table Employees add constraint check(salary >= 18000);
alter table Employees add column Age int check(age >= 18);
show create table Employees;
desc Employees;
-- 12.Remove the Phone column from the Employees table.
alter table Employees drop column phone_no;

-- 13. Rename the table Employees to EmployeeDetails.
rename table Employees to EmployeeDetails;

show create table EmployeeDetails;
alter table EmployeeDetails drop constraint employeedetails_chk_1;

drop table Departments;
drop database company_db;