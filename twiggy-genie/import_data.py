"""Import normalized JSON; see README for expected fields."""
import argparse,json
import app
p=argparse.ArgumentParser();p.add_argument('restaurants');p.add_argument('dishes');args=p.parse_args()
rs=json.load(open(args.restaurants,encoding='utf8')); ds=json.load(open(args.dishes,encoding='utf8'))
assert isinstance(rs,list) and isinstance(ds,list)
for r in rs:
    for k in ['id','name','city','cuisine','rating','open','distance_km']: assert k in r,(k,r)
for d in ds:
    for k in ['id','restaurant_id','name','price','diet','allergens','prep_time']: assert k in d,(k,d)
    assert d['restaurant_id'] in {r['id'] for r in rs}
app.init()
with app.db() as c:
    for t in ['cart','confirmations','orders']: c.execute('DELETE FROM '+t)
    c.execute('DELETE FROM dishes');c.execute('DELETE FROM restaurants')
    for r in rs: c.execute('INSERT INTO restaurants VALUES (?,?)',(r['id'],json.dumps(r)))
    for d in ds: c.execute('INSERT INTO dishes VALUES (?,?,?)',(d['id'],d['restaurant_id'],json.dumps(d)))
print('Imported',len(rs),'restaurants and',len(ds),'dishes')
