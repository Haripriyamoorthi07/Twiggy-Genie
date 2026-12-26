"""Local guardrail smoke tests, NOT the official 40-intent evaluation."""
import app,time,json
app.init(); results=[]
for diet in ['veg','jain','eggetarian','nonveg']:
 for allergen in ['milk','peanuts','soy','wheat','egg','fish','nuts']:
  t=time.perf_counter(); u=app.profile_for(app.create_user(app.Profile(diet=diet,allergens=[allergen]))['token']); p=json.loads(u['profile']); violations=0
  for d in app.all_data('dishes'):
   try:
    app.add(u,d['id'],1)
    if not app.safe(d,p): violations+=1
   except Exception: pass
  ca=app.cart(u)
  results.append({'diet':diet,'allergen':allergen,'constraint_violations':violations,'ms':round((time.perf_counter()-t)*1000,2),'cart_items':len(ca['items'])})
print(json.dumps({'cases':len(results),'violations':sum(r['constraint_violations'] for r in results),'results':results},indent=2))
