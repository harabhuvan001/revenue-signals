from pathlib import Path
import collections, json, sqlite3, sys, tempfile, urllib.request, zipfile
import pandas as pd

ROOT = Path(__file__).resolve().parent
URL = 'https://archive.ics.uci.edu/static/public/352/online+retail.zip'

def normalize(frame):
    frame = frame.rename(columns={'InvoiceNo':'invoice','StockCode':'sku','InvoiceDate':'date','UnitPrice':'price','Quantity':'qty','CustomerID':'customer','Country':'market'})
    frame = frame[['invoice','sku','date','price','qty','customer','market']].copy()
    frame['invoice'] = frame.invoice.astype('string')
    frame['sku'] = frame.sku.astype('string')
    frame['date'] = pd.to_datetime(frame.date, errors='coerce')
    frame['month'] = frame.date.dt.strftime('%Y-%m')
    frame['amount_pence'] = (frame.price * frame.qty * 100).round().astype('Int64')
    frame['cancelled'] = frame.invoice.str.upper().str.startswith('C', na=False).astype(int)
    return frame

def report(frame):
    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    frame.to_sql('transactions', db, index=False)
    sql = (ROOT / 'report.sql').read_text()
    out = {'monthly':[dict(x) for x in db.execute(sql)], 'qa':dict(db.execute((ROOT/'quality.sql').read_text()).fetchone())}
    db.close()
    return out

def main():
    if len(sys.argv) > 1:
        data = pd.read_excel(sys.argv[1])
    else:
        with tempfile.TemporaryDirectory() as work:
            z = Path(work)/'source.zip'
            urllib.request.urlretrieve(URL, z)
            with zipfile.ZipFile(z) as source:
                name = next(n for n in source.namelist() if n.lower().endswith('.xlsx'))
                with source.open(name) as workbook:
                    data = pd.read_excel(workbook)
    out = report(normalize(data))
    (ROOT/'metrics.js').write_text('const REPORT = '+json.dumps(out,separators=(',',':'))+';\n',encoding='utf-8')
    print(out['qa'], len(out['monthly']))
if __name__ == '__main__':
    main()

