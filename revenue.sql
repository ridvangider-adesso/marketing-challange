/*
* SQL Script to create and populate the revenue table using truncate-insert approach.
*/

-- Prepare the revenue table
CREATE TABLE IF NOT EXISTS revenue (
    sku_id TEXT,
    date_id DATE,
    price REAL,
    sales INT,
    revenue REAL
);

DELETE FROM revenue;

-- Calculate and populate the revenue table
insert into revenue 
with agg as (
	select
	s.sku_id ,
	s.orderdate_utc as date_id,
	sum(s.sales) as sales
	from sales s
	group by s.sku_id, s.orderdate_utc 
)
select
a.sku_id,
a.date_id,
p.price ,
a.sales,
a.sales * p.price as revenue
from agg a
left join product p on a.sku_id = p.sku_id 
;

-- Data Quality Check
select
count(*) as total_rows,
sum(case when sku_id is null then 1 else 0 end) as sku_id_nulls,
sum(case when date_id is null then 1 else 0 end) as date_id_nulls
from revenue;