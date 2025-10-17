Select sum(salary) as total_salary from Dept
inner join Employee on Dept.E_id = Employee.E_id
where Employee.Gender = 'M' and Employee.Hiredate > '2023-1-1'
group by Dept.Dept;
