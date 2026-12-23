import json
import unittest
from pathlib import Path
import pandas as pd
from analyze import normalize, report

class TestReport(unittest.TestCase):
    def test_sales_and_credits(self):
        frame = pd.DataFrame([
            ('001','a','2011-01-01',10,2,None,'United Kingdom'),
            ('001','b','2011-01-01',3.5,1,1,'United Kingdom'),
            ('c002','a','2011-01-01',10,-1,1,'United Kingdom'),
            ('003','a','2011-01-01',10,-1,1,'Ireland'),
            ('C004','a','2011-01-01',10,1,1,'Ireland'),
            ('005','a','2011-02-01',0,1,1,'Ireland'),
        ],columns=['InvoiceNo','StockCode','InvoiceDate','UnitPrice','Quantity','CustomerID','Country'])
        r = report(normalize(frame))
        uk = next(x for x in r['monthly'] if x['region']=='UK')
        self.assertEqual((uk['gross'],uk['credits'],uk['net'],uk['orders']), (2350,1000,1350,1))
        self.assertEqual(r['qa']['missing_customer'],1)
        self.assertEqual(r['qa']['cancelled_positive'],1)
        self.assertEqual(r['qa']['unmarked_credits'],1)
        self.assertEqual(sum(x['excluded'] for x in r['monthly']),2)

    def test_published_aggregates(self):
        raw = Path(__file__).with_name('metrics.js').read_text().strip()
        r = json.loads(raw.removeprefix('const REPORT = ').removesuffix(';'))
        self.assertEqual(r['qa']['source_rows'],541909)
        self.assertEqual(r['qa']['missing_month'],0)
        self.assertEqual(r['qa']['source_rows'], r['qa']['sales_rows'] + r['qa']['credit_rows'] + sum(x['excluded'] for x in r['monthly']))
        for x in r['monthly']:
            self.assertEqual(x['net'],x['gross']-x['credits'])
        self.assertEqual(min(x['month'] for x in r['monthly']),'2010-12')
        self.assertEqual(max(x['month'] for x in r['monthly']),'2011-12')
