from base_pipeline import Pipeline

OUTPUT_TBL = "revenue"

class Revenue(Pipeline):
    name = "pl-revenue"
    consumes = ["product", "sales"]
    produces = ["revenue"]

    def run(self):
        output_exists = self.session.check_table_exists(OUTPUT_TBL)
        if not output_exists:
            stmt = """
CREATE TABLE revenue (
    sku_id TEXT,
    date_id DATE,
    price REAL,
    sales INT,
    revenue REAL
)"""
            self.session.cursor.execute(stmt)

        query = """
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
"""
        self.session.cursor.execute(query)