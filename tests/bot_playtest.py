import asyncio,sys
from playwright.async_api import async_playwright
BOT='''(lv)=>{ save.un=10; startLevel(lv); let t=0,games=0,jt=0,stuckX=0,stuckT=0,calls=0;
 while(t<300&&state!=='win'){
   if(state==='dead'){games++; if(games>6)break; startLevel(lv);}
   pressed={}; down.right=true;down.throw=true;down.left=false;down.jump=false;
   if(G.pick)pressed.friend=true; else if(Math.random()<.02)pressed.friend=true;
   if(S){let best=null;for(const o of S.ob){const dy=o.y-S.dist;if(dy>0&&dy<120&&(o.t==='rock'||o.t==='mine'||o.t==='drone')&&Math.abs(o.x-S.x)<40){best=o;break}}
     down.right=false;if(best){if(best.x>S.x&&S.x>60||S.x>W-60)down.left=true;else down.right=true;if(Math.abs(best.y-S.dist)<40)pressed.jump=true}
   } else {
     jt-=1/60;const ahead=Math.floor((p.x+p.w+10)/T), fr=Math.floor((p.y+p.h+4)/T);
     const gap=!sol(ahead,fr)&&!sol(ahead,fr+1)&&!sol(ahead,fr+2);
     const wall=sol(ahead,fr-1)||tile(ahead,fr-1)===5||tile(ahead+1,fr-1)===5;
     if((gap||wall||Math.random()<.02)&&jt<=0){pressed.jump=true;down.jump=true;jt=.28}
     if(jt>0)down.jump=true;
     if(jt<=0&&!p.gnd&&p.vy>100&&p.jumps<2&&(gap||wall)){pressed.jump=true;down.jump=true;jt=.3}
     if(G.bossDead){down.right=G.goal.x>p.x;down.left=!down.right}
     else if(G.bossOn&&G.boss){const bx=G.boss.x+G.boss.w/2;down.right=bx>p.x+120;down.left=bx<p.x-120;if(Math.random()<.05)pressed.jump=true;
        for(const s of G.strikes)if(Math.abs(s.x-p.x)<40){down.right=s.x<p.x;down.left=!down.right}}
     if(Math.abs(p.x-stuckX)<2){stuckT+=1/60;if(stuckT>1)pressed.jump=true;}else{stuckT=0;stuckX=p.x}
   }
   const had=!!G.fv;tick(1/60); if(!had&&G.fv)calls++; t+=1/60;
 }
 return {lv,state,t:Math.round(t),games,lives:G.lives,calls,tacosLeft:G.tacos,found:G.tacoTot};
}'''
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}),args=['--no-sandbox'])
        pg=await b.new_page();errs=[]
        pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto(''+__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()+'')
        for i in [int(a) for a in sys.argv[1:]]:
            print(await pg.evaluate("("+BOT+f")({i})"),flush=True)
        print('ERRORS',errs[:8]);await b.close()
asyncio.run(main())
