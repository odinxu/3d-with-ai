// SPDX-License-Identifier: MIT
(()=>{
'use strict';
const books=JSON.parse(document.querySelector('#course-data').textContent),vol=Number(document.body.dataset.volume),key='cocos3d-handbook.v1.', $=(s,p=document)=>p.querySelector(s), all=(s,p=document)=>Array.from(p.querySelectorAll(s)),pad=n=>String(n).padStart(2,'0'),pct=(a,b)=>b?Math.round(100*a/b)+'%':'—',date=n=>new Date(n).toLocaleString('zh-CN',{hour12:false}),make=(tag,t,cl)=>{let e=document.createElement(tag);if(t!=null)e.textContent=t;if(cl)e.className=cl;return e};
const warn=$('#save-warning'),memory=new Map(),corrupt=new Set(),blank=()=>({read:{},place:null,answers:[]});
function issue(t){warn.hidden=false;warn.textContent=t}
function valid(d,n){
 const ids=books[n-1].sections,stamp=t=>Number.isSafeInteger(t)&&t>0&&t<8640000000000000;
 return d&&d.read&&typeof d.read==='object'&&!Array.isArray(d.read)&&Object.entries(d.read).every(([k,v])=>ids.includes(k)&&typeof v.done==='boolean'&&stamp(v.t))&&(!d.place||(ids.includes(d.place.id)&&stamp(d.place.t)))&&Array.isArray(d.answers)&&d.answers.every(a=>/^(?:[pc][1-5]|s1)$/.test(a.id)&&typeof a.ok==='boolean'&&stamp(a.t)&&typeof a.value==='string'&&a.value.length<120&&typeof a.title==='string'&&a.title.length<500)
}
function read(n){
 if(memory.has(n))return memory.get(n);
 try{let d=JSON.parse(localStorage.getItem(key+n));if(d===null)return blank();if(valid(d,n))return d;throw Error()}catch{corrupt.add(n);issue('本地记录无法读取。本页改动仅临时保留，请检查浏览器存储权限或导入备份覆盖。');memory.set(n,blank());return memory.get(n)}
}
function write(n,d,force=false){
 try{if(!force&&corrupt.has(n))throw Error();localStorage.setItem(key+n,JSON.stringify(d));corrupt.delete(n);memory.delete(n)}catch{memory.set(n,d);issue('本地保存失败，当前改动仅保留在此页。请检查存储权限或剩余空间。')}
}
try{localStorage.setItem(key+'test','1');localStorage.removeItem(key+'test')}catch{issue('当前浏览器禁止本地存储。请允许存储后重开，或使用本地静态站点。')}
function stats(n){
 let d=read(n),b=books[n-1],count=ids=>ids.filter(k=>d.read[k]?.done).length,last={};
 for(let a of d.answers)last[a.id]=a;
 let current=Object.values(last).filter(a=>a.id!=='s1'),ok=current.filter(a=>a.ok).length;
 return {d,b,last,ok,done:count(b.sections),basic:count(b.basic),answered:current.length,wrong:Object.values(last).filter(a=>!a.ok),rate:pct(ok,current.length)}
}
function summary(s){return '交付判断 '+(!s.last.s1?'未答':s.last.s1.ok?'已通过':'待复习')+'　核心阅读 '+s.basic+'/'+s.b.basic.length+'　进阶正文 '+s.done+'/'+s.b.sections.length+'（'+pct(s.done,s.b.sections.length)+'）　技术题 '+s.answered+'/10（非研发可选）　正确率 '+s.rate}
const kindName=id=>({s:'交付判断',c:'计算',p:'预测'})[id[0]];
function anchor(h,t){let a=make('a',t);a.href=h;return a}
function next(s){let i=s.b.sections.indexOf(s.d.place?.id);return i>=0?s.b.sections[i]:s.b.basic.find(k=>!s.d.read[k]?.done)||s.b.sections[0]}
if(vol){
 let parts=all('article>section'),b=books[vol-1],qs=new Map(),visited=false,timer=0,lastPlace='';
 const modal=$('dialog'),pic=modal&&$('img',modal),closeBtn=modal&&$('button',modal);
 let opener=null;
 function openLightbox(img){
  if(!modal||!pic)return;
  opener=img;pic.src=img.src;pic.alt=img.alt;modal.dataset.fit='1';
  modal.setAttribute('aria-modal','true');modal.showModal();modal.scrollTop=0;modal.scrollLeft=0;
 }
 function bindLightbox(img){
  img.tabIndex=0;img.setAttribute('role','button');
  img.onclick=()=>openLightbox(img);
  img.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();openLightbox(img)}};
 }
 if(modal&&closeBtn){
  closeBtn.type='button';closeBtn.setAttribute('aria-label','关闭原图预览');
  closeBtn.onclick=e=>{e.stopPropagation();modal.close()};
  modal.onclick=e=>{
   const r=modal.getBoundingClientRect();
   const inBox=e.clientX>=r.left&&e.clientX<=r.right&&e.clientY>=r.top&&e.clientY<=r.bottom;
   if(!inBox)modal.close();
  };
  pic.onclick=e=>{e.stopPropagation();modal.dataset.fit=modal.dataset.fit==='1'?'0':'1'};
  modal.addEventListener('close',()=>{opener?.focus?.();opener=null});
 }
 all('article table').forEach(tbl=>{
  if(tbl.parentElement?.classList.contains('table-wrap'))return;
  const wrap=make('div',null,'table-wrap');wrap.tabIndex=0;wrap.setAttribute('role','region');wrap.setAttribute('aria-label','数据表格');
  tbl.before(wrap);wrap.append(tbl);
 });
 const obs=$('.observe');
 obs.addEventListener('toggle',()=>{
  if(!obs.open||$('img',obs))return;
  const fig=$('#'+obs.dataset.ref),src=$('img',fig),img=make('img');
  img.alt=src.alt;img.src=src.src;bindLightbox(img);$('div',obs).append(img);
  const cap=$('figcaption',fig);
  if(cap&&cap.textContent.trim())$('div',obs).append(make('p',cap.textContent.trim(),'observe-cap'))
 })
 function record(id,value,ok,title){
  let d=read(vol);
  if(id!=='s1'){
   let section=qs.get(id).el.closest('section');d.place={id:section.id,t:Date.now()};lastPlace=section.id
  }
  d.answers.push({id,value,ok,title,t:Math.max(Date.now(),(d.answers.at(-1)?.t||0)+1)});write(vol,d);render()
 }
 function savePlace(force=false){
  if(!visited&&!force)return;
  let cur=parts.filter(p=>p.getBoundingClientRect().top<Math.min(innerHeight*.4,260)).pop();
  if(!cur||cur.id===lastPlace)return;
  lastPlace=cur.id;let d=read(vol);d.place={id:cur.id,t:Date.now()};write(vol,d)
 }
 parts.forEach((p,j)=>{
  const strip=make('div',null,'read-action'),btn=make('button','标记本节已读');
  btn.type='button';btn.onclick=()=>{
   let d=read(vol),done=!d.read[p.id]?.done;
   d.read[p.id]={done,t:Date.now()};clearTimeout(timer);timer=0;visited=false;const following=j0>=0?b.basic[j0+1]:parts[j+1]?.id;
   lastPlace=done&&following?following:p.id;d.place={id:lastPlace,t:Date.now()};write(vol,d);render()
  };strip.append(btn)
  let j0=b.basic.indexOf(p.id);
  if(j0>=0){$('h2 span',p).append(make('em','核心','starter'));if(j0+1<b.basic.length)strip.append(anchor('#'+b.basic[j0+1],'下一节核心阅读 →'));else strip.append(anchor('#ai-task','回顾 AI 任务单'))}
  p.append(strip)
 })
 function bind(el,id,kind){
  el.id='review-'+id;
  let question=kind!=='c'?$('p',el).textContent:$('h3',el).textContent.replace(/^\d+ \/ 5　/,'');
  let saved=make('details',null,'prior');saved.append(make('summary','答题记录'),make('ol'));el.append(saved);
  qs.set(id,{el,saved,question})
  let a=stats(vol).last[id];
  if(kind==='c'&&a){$('input',el).value=a.value;el.dataset.correct=a.ok?'1':'0'}
  if(a)$('[role=status]',el).textContent='上次提交「'+a.value+'」'+(a.ok?'正确。':'未答对，可以再试。')
  if(kind==='s'){
   const buttons=all('button',el),status=$('[role=status]',el);
   function explain(btn){
    status.textContent=(btn.dataset.answer==='1'?'答对了。':'再想一想。')+btn.dataset.why;
    buttons.forEach(x=>x.setAttribute('aria-pressed',String(x===btn)))
   }
   buttons.forEach(btn=>{
    if(a?.value===btn.textContent)explain(btn);
    btn.onclick=()=>{explain(btn);record(id,btn.textContent,btn.dataset.answer==='1',question)}
   })
  }else if(kind==='p'){
   const buttons=all('button',el);
   buttons.forEach(btn=>{
    btn.type='button';
    btn.setAttribute('aria-pressed',String(a?.value===btn.textContent));
    btn.addEventListener('click',()=>{buttons.forEach(x=>x.setAttribute('aria-pressed',String(x===btn)));record(id,btn.textContent,btn.dataset.right==='1',question)});
   });
  }else $('button',el).addEventListener('click',()=>{let field=$('input',el);if(Number.isFinite(field.valueAsNumber))record(id,field.value,el.dataset.correct==='1',question)})
 }
 bind($('.judgment'),'s1','s');
 all('.predict').forEach((e,i)=>bind(e,'p'+(i+1),'p'));all('.solve').forEach((e,i)=>bind(e,'c'+(i+1),'c'))
 function render(){
  let s=stats(vol),d=s.d;
  $('#progress-copy').textContent=summary(s);
  $('#progress-bar').value=s.done;$('#progress-bar').max=b.sections.length;
  for(let p of parts){
   let on=!!d.read[p.id]?.done,btn=$('.read-action button',p);
   btn.textContent=on?'✓ 本节已读 · 撤销':'标记本节已读';btn.setAttribute('aria-pressed',String(on))
   $('nav a[href="#'+p.id+'"]').classList.toggle('finished',on)
  }
  let count=0;
  for(let [id,{saved,el}] of qs){
   let a=s.last[id];saved.hidden=!a;if(!a)continue;
   let rows=d.answers.filter(v=>v.id===id).reverse();
   $('summary',saved).textContent=(a.ok?'上次答对':'上次答错')+' · '+rows.length+' 次记录';
   $('ol',saved).replaceChildren(...rows.map(v=>make('li',date(v.t)+'　'+v.value+'　'+(v.ok?'正确':'错误'))));
   if(id[0]==='c'&&a.ok)count++;
  }
  $('.grade').textContent='本册计算题　'+count+' / 5 道正确（按最近提交）'+(count===5?'　全部答对，试试用自己的项目数据复算。':'');
  let jump=$('#resume-here');jump.href='#'+next(s);jump.textContent=d.place?'继续上次阅读':'读本册核心图文';
  let guided=$('#guided'),todo=b.basic.find(k=>!d.read[k]?.done);
  guided.href='#'+(todo||'ai-task');guided.textContent=todo?'继续核心阅读 · '+$('nav a[href="#'+todo+'"]').innerText:'核心阅读已完成';
  let wrong=$('#retry');wrong.replaceChildren(...s.wrong.map(a=>anchor('#review-'+a.id,'重做 '+kindName(a.id)+a.id.slice(1))))
 }
 render()
 $('.grade').setAttribute('aria-live','polite')
 all('figure img').forEach(bindLightbox)
 function reveal(){
  let id=location.hash.slice(1),el=document.getElementById(id);
  if(el&&id.startsWith('review-')){
   el.dataset.correct='0';let input=$('input',el);if(input)input.value='';
   all('details',el).forEach(x=>x.open=false);
   all('button[aria-pressed]',el).forEach(x=>x.setAttribute('aria-pressed','false'));
   $('[role=status]',el).textContent='请重新作答。提交后会更新成绩。';
   el.scrollIntoView({block:'center'});
   if(input)input.focus({preventScroll:true});
   else{el.tabIndex=-1;el.focus({preventScroll:true})}
  }
 }
 $('#retry').addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;if(a.hash===location.hash){e.preventDefault();reveal()}})
 addEventListener('hashchange',reveal);if(location.hash.startsWith('#review-'))requestAnimationFrame(reveal)
 addEventListener('scroll',()=>{visited=true;clearTimeout(timer);timer=setTimeout(savePlace,260)},{passive:true})
 addEventListener('pagehide',()=>{if(timer){clearTimeout(timer);savePlace()}})
 addEventListener('pageshow',render);addEventListener('storage',e=>{if(e.key===null||e.key===key+vol)render()})
 addEventListener('beforeprint',()=>{all('article section details:not([open]):not(.prior)').forEach(d=>{d.open=true;d.dataset.printOpen='1'})})
 addEventListener('afterprint',()=>{all('article details[data-print-open="1"]').forEach(d=>{d.open=false;delete d.dataset.printOpen})})
 $('#copy-task').onclick=async()=>{let msg=$('#copy-status');try{await navigator.clipboard.writeText($('#brief').innerText);msg.textContent='已复制'}catch{let r=document.createRange();r.selectNodeContents($('#brief'));let sel=getSelection();sel.removeAllRanges();sel.addRange(r);msg.textContent='已选中，请手动复制'}}
const engBtn=$('.copy-eng'),engBox=$('.eng-brief'),engMsg=$('#copy-eng-status');
if(engBtn&&engBox)engBtn.onclick=async()=>{const full=$('#brief').innerText+'\n\n'+engBox.innerText;try{await navigator.clipboard.writeText(full);if(engMsg)engMsg.textContent='已复制完整工程版'}catch{let r=document.createRange();r.selectNodeContents(engBox);let sel=getSelection();sel.removeAllRanges();sel.addRange(r);if(engMsg)engMsg.textContent='已选中工程护栏，请手动复制'}}
 return
}
if(location.protocol==='file:'){
 const hub=$('#study');
 if(hub&&!$('.file-note',hub))hub.append(make('p','提示：当前通过本地文件（file://）直接打开，部分浏览器（如 Safari / Firefox）会按文件隔离进度。如需长期跨页同步，建议启动本地静态服务后访问 http://127.0.0.1:8040/ 。','lab-note file-note'));
}
const cards=all('main>section>a'),find=$('#find'),wrongList=$('#mistakes'),history=$('#attempts');
function validLab(l){
 const stamp=t=>Number.isSafeInteger(t)&&t>0;
 return l&&typeof l==='object'&&!Array.isArray(l)&&stamp(l.t)&&
  (l.checks===undefined||(Array.isArray(l.checks)&&l.checks.length===5&&l.checks.every(v=>typeof v==='boolean')))&&
  (l.memo===undefined||(typeof l.memo==='string'&&l.memo.length<=1800))&&
  (l.answers===undefined||(Array.isArray(l.answers)&&l.answers.every(a=>[0,1,2].includes(a.i)&&stamp(a.t))))
}
function lab(){
 if(memory.has('lab'))return memory.get('lab');
 try{const l=JSON.parse(localStorage.getItem(key+'lab'));if(validLab(l))return l}catch{}
}
function dashboard(){
 const draft=lab(),scores=draft?.answers||[],passedLab=scores.at(-1)?.i===1;
 $('#lab-summary').textContent='实战检查 '+(draft?.checks?.filter(Boolean).length||0)+'/5　交付裁决 '+(!scores.length?'未答':passedLab?'通过':'待复习')+' →';
 let allWrong=[],allHistory=[],latest=null,done=0,total=0,ok=0,answered=0;
 cards.forEach((card,j)=>{
  let n=j+1,s=stats(n),b=s.b;
  done+=s.done;total+=b.sections.length;ok+=s.ok;answered+=s.answered;
  let out=$('.card-status',card)||make('small',null,'card-status');out.textContent=summary(s)+(s.wrong.length?'　待复习 '+s.wrong.length:'');$('div',card).append(out)
  card.href=b.file
  if(s.d.place&&(!latest||s.d.place.t>latest.t))latest={t:s.d.place.t,href:b.file+'#'+next(s),n}
  for(let a of s.wrong)allWrong.push({...a,n})
  for(let a of s.d.answers)allHistory.push({...a,n})
 })
 const results=books.map((_,i)=>stats(i+1).last.s1);
 const passed=results.filter(v=>v?.ok).length,submitted=results.filter(Boolean).length;
 const recent=results.reduce((idx,v,i)=>v&&(!results[idx]||v.t>results[idx].t)?i:idx,-1);
 const route=books[Math.max(0,recent)].track;
 const pending=route.find(n=>!results[n-1]?.ok)||results.findIndex(v=>!v?.ok)+1;
 const track=$('#continue-track');track.href=pending?books[pending-1].file+'#ai-task':'#review-list';
 track.textContent=pending?(recent<0?'开始':'继续')+'小课 · 第 '+pad(pending)+' 册 →':'小课全部通过 · 查看复习记录';
 $('#overall').textContent='交付判断通过 '+passed+'/25　正确率 '+pct(passed,submitted)+'　'+'全书已读 '+done+'/'+total+' 节　技术题已答 '+answered+'/250 题　最近答对 '+ok+' 题　正确率 '+pct(ok,answered);
 let resume=$('#resume');resume.href=latest?latest.href:books[0].file;resume.textContent=latest?'继续阅读第 '+pad(latest.n)+' 册 →':'从第一册开始 →'
 for(const a of scores){
  const item={n:0,id:'lab',title:'A、B 两版能否发布？',value:['直接发布','确认网页规则并补证','重画礼盒'][a.i],ok:a.i===1,t:a.t};
  allHistory.push(item);if(a===scores.at(-1)&&!item.ok)allWrong.push(item)
 }
 $('#wrongcount').textContent='待复习错题 · '+allWrong.length;
 $('#historycount').textContent='全部答题记录 · '+allHistory.length
 function rows(root,items,wrong){
  root.replaceChildren();if(!items.length){root.textContent=wrong?'暂无待复习题。答错后会自动出现在这里。':'还没有提交过答案。';return}
  items.sort((a,b)=>b.t-a.t)
  let start=0;
  function more(){
   let old=$('button',root);if(old)old.remove()
   for(let a of items.slice(start,start+30)){
    let row=make('div',null,'attempt'),book=books[a.n-1];
    row.append(!a.n?anchor('first-game.html#checks','实战篇 · '+a.title):anchor(book.file+'#review-'+a.id,'第 '+pad(a.n)+' 册 · '+kindName(a.id)+' '+a.id.slice(1)+'　'+a.title),make('small',date(a.t)+'　作答 '+a.value+'　'+(a.ok?'正确':'错误')))
    root.append(row)
   }
   start+=30;if(start<items.length){let btn=make('button','继续显示');btn.type='button';btn.onclick=more;root.append(btn)}
  }more()
 }
 rows(wrongList,allWrong,true);rows(history,allHistory,false);
}
find.oninput=()=>{let n=0,q=find.value.trim().toLowerCase();for(let [i,card] of cards.entries()){card.hidden=!(card.textContent+' '+card.dataset.key+' '+books[i].search).toLowerCase().includes(q);if(!card.hidden)n++}for(let el of all('main>section'))el.hidden=!$('a:not([hidden])',el);$('output').textContent=n?'显示 '+n+' / 25 册':'没有匹配的册目，试试更短的关键词。'}
dashboard();addEventListener('storage',dashboard);addEventListener('pageshow',dashboard)
$('#export').onclick=()=>{let link=make('a'),url=URL.createObjectURL(new Blob([JSON.stringify({format:key,lab:lab(),books:books.map((_,i)=>read(i+1))})],{type:'application/json'}));link.href=url;link.download='3D手册学习记录-'+new Date().toISOString().slice(0,10)+'.json';document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),3000)}
$('#import').onchange=async e=>{
 let msg=$('#transfer'),file=e.target.files[0];if(!file)return;
 try{
  let json=JSON.parse(await file.text());if((json.lab!==undefined&&!validLab(json.lab))||json.format!==key||!Array.isArray(json.books)||json.books.length!==25||!json.books.every((d,i)=>valid(d,i+1)))throw Error()
  if(json.lab){
   const here=lab(),merged={...((here?.t||0)>json.lab.t?here:json.lab)};
   merged.answers=Array.from(new Map([...(here?.answers||[]),...(json.lab.answers||[])].map(a=>[a.t+'/'+a.i,a])).values()).sort((a,b)=>a.t-b.t)
   write('lab',merged,true)
  }
  json.books.forEach((other,i)=>{
   let d=read(i+1);for(let [k,v] of Object.entries(other.read))if(!d.read[k]||d.read[k].t<v.t)d.read[k]=v;
   if(other.place&&(!d.place||other.place.t>d.place.t))d.place=other.place;
   d.answers=Array.from(new Map([...d.answers,...other.answers].map(v=>[[v.t,v.id,v.value].join('/'),v])).values()).sort((a,b)=>a.t-b.t);
   write(i+1,d,true)
  });dashboard();msg.textContent=memory.size?'部分内容只能暂存，请立即导出备份。':'已按时间合并记录，重复记录已跳过。'
 }catch{msg.textContent='未能导入，请选择本手册导出的 JSON 备份。'}e.target.value=''
}
})();
