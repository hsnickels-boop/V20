
from playwright.sync_api import sync_playwright
import re
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda x:errs.append(str(x)))
    pg.goto('http://localhost:8772/index.html');pg.wait_for_timeout(600)
    pg.evaluate("""()=>{const t=today();S.accounts=[{id:'e',type:'everyday',name:'E',balance:900,updated:T0()}];S.income=[{id:'i',name:'Job',amount:1000,freq:'fortnightly',next:iso(addDays(t,3))}];
    S.bills=[{id:'b',name:'Netflix',amount:30,freq:'monthly',next:'2026-12-31',kind:'extra'}];S.spending=[{id:'s',name:'Food',amount:100,freq:'weekly'}];
    S.oneoffs=[{id:'o',name:'Perm',cost:150,date:iso(addDays(t,60)),saved:0,acct:'e'}];S.recurring=[{id:'r',name:'Clay',cost:480,freq:'sixmonthly',last:'2026-10-31',saved:0,acct:'e',kind:'extra'}];
    S.goals=[{id:'g',name:'Fund',target:1000,saved:0,contrib:10,freq:'weekly'}];S.history=[{id:'h',name:'Shoes',date:T0(),cost:50,covered:0}];UI.tab='budget';render()}""")
    print(pg.eval_on_selector_all('.crow','e=>e.map(x=>x.innerText.replace(/\\n/g," | "))'))
    btn=lambda:pg.eval_on_selector_all('main button','e=>e.map(x=>x.textContent.trim()).filter(t=>/^(Edit|Delete|−|Edit purchase)$/.test(t))')
    res={}
    for tab in ['accts','budget','big','savings']:
        pg.evaluate(f"UI.tab='{tab}';render()");res[tab]=btn()
    print(res)
    pg.evaluate("UI.tab='budget';render()")
    pg.click('.crow:has-text("Netflix")');print(pg.inner_text('.sheet h2'),pg.locator('.sheet button:has-text("Delete")').count())
    pg.click('.sheet button:has-text("Delete")');print(pg.inner_text('.sheet h2'));pg.click('.sheet .btn:has-text("Yes")')
    print(pg.evaluate("S.bills.length"))
    for sel,fn,key in [('E','acct','accounts'),]:pass
    for call,arr in [("A.acct('e')",'accounts'),("A.inc('i')",'income'),("A.spend('s')",'spending'),("A.oneoff('o')",'oneoffs'),("A.recur('r')",'recurring'),("A.goal('g')",'goals'),("A.logBuy('h')",'history')]:
        pg.evaluate(call);pg.click('.sheet button:has-text("Delete")');pg.click('.sheet .btn:has-text("Yes")');print(arr,pg.evaluate(f"S.{arr}.length"))
    print(errs);b.close()
