import shutil
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),headless=True)
 page=b.new_page(viewport={'width':1050,'height':1000})
 errors=[]
 page.on('pageerror',lambda e: (errors.append(e),print(e)))
 page.set_default_timeout(10000)
 page.set_content('<style>body{background:#edf1f4;margin:25px;font:16px Arial;color:#243340;--primary-color:#03698a;--secondary-background-color:#eff4f7}flappulse-editor{background:white;padding:10px 20px;width:460px}</style><flappulse-card></flappulse-card><flappulse-editor></flappulse-editor>')
 page.add_script_tag(path='dist/flappulse.js')
 ev=page.evaluate
 ev(r"""()=>{
 window.card=document.querySelector('flappulse-card');window.ed=document.querySelector('flappulse-editor');
 window.h={states:{'sensor.office':{state:'21.4',attributes:{friendly_name:'Office',unit_of_measurement:'°C'}}}};
 ed.hass=card.hass=h; ed.addEventListener('config-changed',e=>{card.setConfig(e.detail.config);ed.setConfig(e.detail.config)});
 card.setConfig({message:'Æbleøen\nKøbenhavn  Århus\næ ø å',group:'Træ',material:'Valnød'});
 ed.setConfig({type:'custom:flappulse-card'})
 }""")
 page.wait_for_function("!!card.complete && !!card.player")
 assert ev("card.c.material==='Walnut'")
 print(ev('card.value'));assert 'Æ Ø Å' in ev('card.value')
 ev("card.setConfig({message:'COPENHAGEN H\\nDEPARTURE 22:45\\nPLATFORM 4'})")
 page.wait_for_function("card.complete===card.job")
 card=page.locator('flappulse-card')
 card.screenshot(path='board.jpg',type='jpeg',quality=91)
 page.get_by_text('Layout & pages',exact=True).click()
 def click(s):page.get_by_role('button',name=s,exact=True).click(timeout=2500)
 click('Start empty grid'); click('+ Clock')
 def slide(key,v):
  page.get_by_label(key,exact=True).first.evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input'))}",v)
 slide('Item width',10);slide('Item height',2);slide('Character scale',2)
 box=page.locator('.grid button').first.bounding_box()
 page.mouse.move(box['x']+8,box['y']+8);page.mouse.down();page.mouse.move(box['x']+120,box['y']+8);page.mouse.up()
 print(ev('ed.config.pages'));assert ev('ed.config.pages[0].items[0].x')==5
 click('+ Entity');page.get_by_label('Find entity',exact=True).fill('office')
 page.locator('select[aria-label=Entity]').select_option('sensor.office')
 slide('Item width',20)
 ev("card.setConfig({...ed.config,group:'Wood',material:'Walnut',speed:18})")
 page.wait_for_function("card.complete===card.job")
 card.screenshot(path='grid.jpg',type='jpeg',quality=91)
 print(ev('card.value'));assert '21.4' in ev('card.value')
 ev("card.hass={states:{'sensor.office':{...h.states['sensor.office'],state:'21.5'}}}")
 page.wait_for_function('!card.player.busy')
 assert '21.5' in ev('card.value')
 click('Duplicate');click('Remove item');slide('Display time',2);click('+ Page');click('+ Text')
 page.wait_for_function('card.index===1',timeout=5200)
 print(ev(r"""()=>{let t=performance.now();card.setConfig({group:'Frameless',rows:100,columns:100,width:30,height:300,pages:[{items:Array.from({length:50},(_,y)=>({kind:'entity',entity:'sensor.office',y,w:20}))}]});return [performance.now()-t,card.flaps.width,card.flaps.height,card.value.split(' · ').length]}"""))
 assert ev("card.value.split(' · ').length===50 && !card.player.busy")
 ev("card.setConfig({entity:'sensor.office',speed:18});card.hass={states:{'sensor.office':{state:'æøå'}}}")
 page.wait_for_function('!card.player.busy',timeout=12000)
 assert ev("card.value==='ÆØÅ'")
 # Count actual canvas writes during direct replay, excluding the initial blank.
 for rows in (25,50,100):
  result=ev(r"""async rows=>{
   card.setConfig({group:'Frameless',rows,columns:100,speed:18,direct:true,
     message:Array(rows).fill('ABCDEFGHIJ'.repeat(3)).join('\n')});
   if(card.value.replace(/ /g,'').length!==rows*30)throw Error('Incorrect board occupancy');
   const ctx=card.flaps.getContext('2d'),draw=ctx.drawImage;
   const proto=AudioBufferSourceNode.prototype,start=proto.start;
   let draws=0,lead=0;
   ctx.drawImage=function(...args){draws++;return draw.apply(this,args)};
   proto.start=function(t){lead=Math.max(lead,t-this.context.currentTime);return start.call(this,t)};
   try{
    card.unit.click();draws=0;
    for(let i=0;i<240&&card.player.busy;i++)await new Promise(requestAnimationFrame);
    const settled=draws;
    await new Promise(resolve=>setTimeout(resolve,100));
    return [settled,draws,lead,card.player.busy]
   }finally{delete ctx.drawImage;proto.start=start}
  }""",rows)
  print(rows,result)
  settled,draws,lead,busy=result
  assert not busy and rows*30<=settled==draws<=rows*165 and lead>.02
 # Reset through blank, then check the first glyph across the full board width.
 ev(r"""()=>card.setConfig({group:'Frameless',rows:25,columns:100,speed:18,
   muted:true,message:Array(8).fill('A'.repeat(100)).join('\n')})""")
 cycle=r"""async()=>{
   const ctx=card.flaps.getContext('2d'),draw=ctx.drawImage;
   const times=new Map();
   ctx.drawImage=function(...args){
    const {e,f}=this.getTransform(),key=e+','+f;
    if(!times.has(key))times.set(key,{x:e,prev:0,last:0});
    const t=times.get(key);t.prev=t.last;t.last=performance.now();
    return draw.apply(this,args)
   };
   try{
    card.unit.click();
    while(card.player.busy)await new Promise(requestAnimationFrame);
    const cells=[...times.values()],mid=card.flaps.width/2;
    const mean=list=>list.reduce((sum,c)=>sum+c.last,0)/list.length;
    return [cells.length,Math.min(...cells.map(c=>c.last))-Math.max(...cells.map(c=>c.prev)),
      mean(cells.filter(c=>c.x>=mid))-mean(cells.filter(c=>c.x<mid))]
   }finally{delete ctx.drawImage}
 }"""
 size,pause,skew=ev(cycle)
 print('Reset cells, blank interval and right-left skew (ms)',size,pause,skew)
 assert size==800 and pause>=145 and abs(skew)<55
 assert not errors, errors
 print('passed')
