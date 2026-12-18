# Write your MySQL query statement below

-- with sec_high_sal as(
--     select 
--         *,
--         dense_rank() over(order by salary desc) as rnk
--     from Employee
-- )
-- select
--     max(salary) as SecondHighestSalary 
-- from sec_high_sal
-- where rnk = 2;

select
    max(salary) as SecondHighestSalary
from Employee
where salary < (
    select max(salary)
    from Employee
)