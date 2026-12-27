import asyncio
from playwright.async_api import async_playwright
JS='''(()=>{const o=[];save.un=1;
 startLevel(2);o.push('L3 squad '+G.frs+' tacos '+G.tacos);
 pressed={friend:true};tick(1/60);o.push('picker open '+!!G.pick);
 pressed={friend:true};tick(1/60);o.push('visit '+(G.fv&&G.fv.k)+' tacos '+G.tacos+' picker '+!!G.pick);
 let pw=0,left=-1;for(let k=0;k<720;k++){pressed={};if(k%30==0)pressed.friend=true;const before=G.fv&&G.fv.cd;tick(1/60);if(G.fv&&G.fv.cd>before+.5)pw++;if(!G.fv&&left<0)left=k/60}
 o.push('powers used '+pw+' left after '+left.toFixed(1)+'s rest '+G.frest.toFixed(1)+' lv '+!!G.lv);
 pressed={friend:true};tick(1/60);o.push('pick while resting? '+!!G.pick);
 for(let k=0;k<300;k++){pressed={};tick(1/60)}G.tacos=2;pressed={friend:true};tick(1/60);pressed={friend:true};tick(1/60);o.push('broke: visit '+!!G.fv+' banner '+(banner&&banner.s));
 save.un=10;startLevel(0);o.push('L1 replay squad '+G.frs.join(','));
 startLevel(7);save.un=1;startLevel(7);o.push('surf squad '+G.frs);pressed={friend:true};tick(1/60);pressed={friend:true};tick(1/60);for(let k=0;k<40;k++){pressed={};tick(1/60)}o.push('surf visit '+(G.fv&&G.fv.k)+' cd '+(G.fv&&G.fv.cd.toFixed(1)));
 return o.join('\\n')})()'''
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}),args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':960,'height':540});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m: errs.append(m.text) if m.type=='error' and 'net::' not in m.text else None)
        await pg.goto(''+__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()+'')
        print(await pg.evaluate(JS))
        await pg.evaluate("save.un=10;startLevel(8);p.hp=99;down.right=true");await pg.wait_for_timeout(2500);await pg.evaluate("down.right=false;pressed.friend=true");await pg.wait_for_timeout(300);await pg.screenshot(path='pick.png')
        await pg.evaluate("pressed.right=true");await pg.wait_for_timeout(100);await pg.evaluate("pressed.friend=true");await pg.wait_for_timeout(1500);await pg.screenshot(path='visit.png')
        await pg.evaluate("startIntro(2)");await pg.wait_for_timeout(300);await pg.screenshot(path='intro3.png')
        print('errors',errs);await b.close()
asyncio.run(main())
