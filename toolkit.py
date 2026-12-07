"""Offline review toolkit. No external calls."""
import csv,json,argparse
from decimal import Decimal
from datetime import date
def analyze(rows):
    seen=set(); items=[]
    for r in rows:
        k=r['subscription_id']
        if not k or k in seen: raise ValueError('Duplicate or empty subscription')
        seen.add(k)
        paid,used=int(r['paid_seats']),int(r['used_seats'])
        cost=Decimal(r['monthly_seat_cost']); date.fromisoformat(r['renewal_date'])
        if not cost.is_finite() or cost<0 or not 0<=used<=paid: raise ValueError('Invalid seat counts or cost')
        items.append(dict(subscription_id=k,review_seats=paid-used,modeled_monthly_savings=str((paid-used)*cost),renewal_date=r['renewal_date']))
    return dict(subscriptions=len(rows),potential_monthly_savings=str(sum((Decimal(x['modeled_monthly_savings']) for x in items),Decimal(0))),items=items)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input'); a=p.parse_args()
    with open(a.input,encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
    print(json.dumps(analyze(rows),indent=2))
if __name__=='__main__': main()
