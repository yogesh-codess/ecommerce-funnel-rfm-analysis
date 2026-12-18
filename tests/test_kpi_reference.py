import sqlite3
import unittest
from src.kpi_reference import ordered_funnel, tie_scores, cohort_cells

class KPIRegression(unittest.TestCase):
    def test_order_and_session(self):
        with sqlite3.connect(":memory:") as con:
            con.execute("CREATE TABLE events(user_id,session_id,event_name,event_time)")
            con.executemany("INSERT INTO events VALUES(?,?,?,?)", [
                (1,'a','product_view','01'),(1,'a','add_to_cart','02'),
                (1,'a','begin_checkout','03'),(1,'a','purchase','04'),
                (2,'b','add_to_cart','01'),(2,'b','product_view','02'),
                (2,'c','add_to_cart','03'),(2,'b','purchase','04'),
                (3,'d','product_view','01'),(3,'d','add_to_cart','02'),
                (3,'d','purchase','03')])
            self.assertEqual(ordered_funnel(con),[3,2,1,1])
    def test_ties(self):
        scores=tie_scores([1,1,1,2,3])
        self.assertEqual(scores[:3],[2,2,2])
        self.assertEqual(tie_scores([7,7]),[3,3])
        self.assertEqual(tie_scores([]),[])
    def test_cohort_boundary(self):
        self.assertEqual(cohort_cells('2025-04','2025-06',{0:10,2:2}),[10,0,2])
        self.assertEqual(cohort_cells('2025-06','2025-06',{0:4}),[4])
