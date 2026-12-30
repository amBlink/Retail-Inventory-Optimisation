import csv, sqlite3, math
from pathlib import Path
ROOT=Path(__file__).parent

def metrics(r):
    target=math.ceil(r['daily_demand']*(r['lead_days']+r['buffer_days']))
    position=r['on_hand']+r['on_order']
    return dict(r,target=target,position=position,reorder=max(0,target-position),excess=max(0,position-2*target),risk=int(r['on_hand']<r['daily_demand']*r['lead_days']))

def load():
    with (ROOT/'inventory.csv').open() as f:
        return [dict(r,**{k:int(r[k]) for k in ['daily_demand','lead_days','buffer_days','on_hand','on_order','unit_cost']}) for r in csv.DictReader(f)]

if __name__=='__main__':
    rows=list(map(metrics,load()))
    db=sqlite3.connect(':memory:'); db.executescript((ROOT/'schema.sql').read_text()); db.executemany('INSERT INTO inventory VALUES (?,?,?,?,?,?,?,?)',[tuple(r.values()) for r in load()]); result=db.execute((ROOT/'queries.sql').read_text()).fetchall()
    totals=(len(rows),sum(r['risk'] for r in rows),sum(r['reorder']*r['unit_cost'] for r in rows),sum(r['excess']*r['unit_cost'] for r in rows))
    assert result==[totals],(result,totals)
    assert metrics(dict(daily_demand=5,lead_days=3,buffer_days=2,on_hand=15,on_order=10))['reorder']==0
    print(totals,'SQL/Python checks passed')
