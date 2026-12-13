from pathlib import Path
import json, shutil, datetime
root=Path.cwd()
if not all((root/p).is_file() for p in ['app.js','style.css','index.html','catalog.json']):
    raise SystemExit('Запусти скрипт из корневой папки OpenSeat.')
welcome=Path(__file__).with_name('welcome.html').read_text(encoding='utf-8')
s=(root/'app.js').read_text(encoding='utf-8'); c=(root/'style.css').read_text(encoding='utf-8'); h=(root/'index.html').read_text(encoding='utf-8')
if 'function osCategory(' in s: raise SystemExit('Обновление уже установлено.')
if 'id="app"' not in h: raise SystemExit('index.html уже не каталог. Восстанови исходный каталог перед запуском.')
def rep(a,b):
    global s
    if a not in s: raise SystemExit('Исходник отличается, ничего не изменено: '+a[:100])
    s=s.replace(a,b,1)
rep("let state='loading',", "let categoryFilter='', atmosphereFilter='', categoryById={};\nlet state='loading',")
rep('function card(s,i){', '''const osCategories=['Библиотека','Коворкинг','Кафе','Офис','Учебная аудитория','Зона отдыха','Пространство'];
function osCategory(s){const name=s.category||categoryById[s.id];return osCategories.includes(name)?name:'Пространство'}
function osCategoryArt(s){const category=osCategory(s);const shapes={
'Библиотека':'<path d="M18 18Q32 12 48 22V72Q33 62 18 67ZM48 22Q64 12 78 18V67Q63 62 48 72"/><path d="M26 30l14 3m-14 8 14 3m16-11 14-3m-14 14 14-3"/>',
'Коворкинг':'<rect x="21" y="20" width="54" height="38" rx="8"/><path d="M15 66h66l-7 8H22zM39 66h18M29 30h38v20H29z"/><circle cx="48" cy="40" r="3"/>',
'Кафе':'<path d="M23 35h43v16a20 20 0 0 1-43 0zM66 39h7a9 9 0 0 1 0 18h-8M16 73h65M35 26q-7-8 0-15m13 15q7-8 0-15"/>',
'Офис':'<rect x="19" y="29" width="58" height="43" rx="9"/><path d="M36 29v-7q0-5 5-5h14q5 0 5 5v7M19 48q29 18 58 0"/><rect x="43" y="47" width="10" height="9" rx="3"/>',
'Учебная аудитория':'<rect x="15" y="17" width="66" height="44" rx="5"/><path d="M24 49l14-13 12 7 20-16M48 61v14m-15 0h30"/><circle cx="70" cy="27" r="3"/>',
'Зона отдыха':'<path d="M25 47V29q0-12 12-12h22q12 0 12 12v18M20 40q-9 0-9 9v17h74V49q0-9-9-9t-9 9v6H29v-6q0-9-9-9zM22 66v9m52-9v9"/>',
'Пространство':'<path d="M48 15l32 18v30L48 81 16 63V33zM16 33l32 19 32-19M48 52v29"/>'};return `<div class="os-category-visual"><svg class="os-category-art" viewBox="0 0 96 96" aria-hidden="true"><circle cx="48" cy="48" r="43" class="os-art-orbit"/><circle cx="48" cy="48" r="35" class="os-art-halo"/><g class="os-art-lines">${shapes[category]}</g><circle cx="79" cy="19" r="3" class="os-art-star"/><path d="M13 78h8m-4-4v8" class="os-art-lines"/></svg><span>${esc(category)}</span></div>`}
function osNoiseClass(n){return n==null?'unknown':n<=200?'quiet':n<500?'mid':'loud'}
function card(s,i){''')
rep('id:i===0?\'library\':\'demo-\'+i,name,','id:i===0?\'library\':\'demo-\'+i,name,category:[\'Библиотека\',\'Библиотека\',\'Коворкинг\',\'Зона отдыха\',\'Учебная аудитория\'][i],')
rep('${roomArt(idx)}','${osCategoryArt(s)}')
rep('${roomArt(s.illustration??spaces.indexOf(s))}','${osCategoryArt(s)}')
rep('Иллюстрация пространства</span>','Категория пространства</span>')
rep('${esc(s.name)}</a>${badge(s)}</div>','${esc(s.name)}</a></div>')
rep('''<div class="measure-number">${n!=null?fmt(n):'—'}<small>ед.</small></div>${bars(n)}<p class="measure-meta">${n!=null?classify(n):s.noise?'Показания устарели':'Ожидаем показания'}</p>''','''<div class="measure-number os-noise ${osNoiseClass(n)}">${n!=null?classify(n):'Нет данных'}</div>${bars(n)}<p class="measure-meta">${n!=null?fmt(n)+' усл. ед.':s.noise?'Показания устарели':'Ожидаем показания'}</p>''')
rep("classify(s.noise.noise_level)+' · '+fmt(s.noise.noise_level)+' ед.'","classify(s.noise.noise_level)")
rep('''<strong data-live="value" data-space="${esc(s.id)}">—</strong><span>условных единиц, не дБ</span>''','''<strong class="os-noise" data-live="category" data-space="${esc(s.id)}">—</strong><span><span data-live="value" data-space="${esc(s.id)}">—</span> усл. ед., не дБ</span>''')
rep("if(role==='category')el.textContent=n?classify(n.noise_level):'Нет данных';","if(role==='category'){el.textContent=n?classify(n.noise_level):'Нет данных';el.classList.remove('quiet','mid','loud','unknown');el.classList.add('os-noise',osNoiseClass(n?n.noise_level:null))}")
rep(':hero()+overview()', ''': '<div class="page-heading"><span class="eyebrow">OPEN SEAT / LIVE</span><h1>Найди своё место.</h1><p>Выбери пространство по атмосфере и наличию свободных мест.</p></div>'+overview()''')
rep('<select id="sort-filter"', '''<select id="category-filter" class="filter-select" aria-label="Категория"><option value="">Все категории</option>${osCategories.map(v=>`<option value="${esc(v)}" ${categoryFilter===v?'selected':''}>${esc(v)}</option>`).join('')}</select><select id="atmosphere-filter" class="filter-select" aria-label="Атмосфера"><option value="">Любая атмосфера</option>${['Тихо','Умеренно','Шумно'].map(v=>`<option value="${v}" ${atmosphereFilter===v?'selected':''}>${v}</option>`).join('')}</select><select id="sort-filter"''')
rep("&&(!quiet||(fresh(s.noise)","&&(!categoryFilter||osCategory(s)===categoryFilter)&&(!atmosphereFilter||(fresh(s.noise)&&classify(s.noise.noise_level)===atmosphereFilter))&&(!quiet||(fresh(s.noise)")
rep("function resetFilters(){query='';","function resetFilters(){categoryFilter='';atmosphereFilter='';query='';")
rep("function setMode(next){if(demo===next)return;","function setMode(next){if(demo===next)return;categoryFilter='';atmosphereFilter='';")
rep("app.addEventListener('change',e=>{","app.addEventListener('change',e=>{if(e.target.id==='category-filter'){categoryFilter=e.target.value;updateCards(true)}if(e.target.id==='atmosphere-filter'){atmosphereFilter=e.target.value;quiet=false;const q=app.querySelector('[data-filter=quiet]');if(q){q.classList.remove('on');q.setAttribute('aria-pressed','false')}updateCards(true)}")
rep("liveSpaces=parsed;if(!demo)","categoryById=Object.fromEntries(parsed.map(s=>[s.id,s.category]));liveSpaces=parsed;if(!demo)")
rep('s.id,s.name,s.building,s.floor,s.capacity,','s.id,s.name,osCategory(s),s.building,s.floor,s.capacity,')
# Preserve shared deep links and existing map/favorites routing through the original root app.
# Instead of replacing index, use welcome as a standalone page and redirect only bare root.
h=h.replace('</head>', '''<script>if(!location.hash && !new URLSearchParams(location.search).has('catalog')) location.replace('welcome.html');</script>\n</head>''',1)
h=h.replace('letovo-map-5','os-category-7')
h=h.replace('href="#catalog" aria-label="OpenSeat — каталог"','href="welcome.html" aria-label="OpenSeat — главная"')
welcome=welcome.replace('https://openseat-seven.vercel.app/','./index.html').replace('a[href^="https://openseat"]','a[href^="./index.html"]')
c+='''\n/* OpenSeat category update */
:root{--os-quiet:#83d6ae;--os-mid:#e9b475;--os-loud:#ef9184}:root[data-theme=light]{--os-quiet:#21734d;--os-mid:#94601f;--os-loud:#b7493f}
.os-noise.quiet{color:var(--os-quiet)}.os-noise.mid{color:var(--os-mid)}.os-noise.loud{color:var(--os-loud)}.os-noise.unknown{color:var(--muted)}
.card-measures .measure-number.os-noise{font-size:clamp(20px,2.1vw,30px);font-weight:800;letter-spacing:-.045em;white-space:normal;line-height:1.15;overflow-wrap:normal}.card-measures .measure-number.os-noise.unknown{font-size:17px}.card-measures .measure-meta{font-size:11px;color:var(--muted)}
.card .card-visual{height:112px;min-height:112px;aspect-ratio:auto;background:radial-gradient(ellipse at 15% 50%,var(--soft),var(--surface2));overflow:hidden}.card-visual>a{display:block;width:100%;height:100%}.card .card-tag,.card .card-art-label{display:none}.os-category-visual{display:flex;align-items:center;gap:15px;height:100%;padding:14px 52px 14px 16px;color:var(--accent);font-weight:700;letter-spacing:-.025em;font-size:16px}.os-category-art{flex-shrink:0;width:76px;height:76px;overflow:visible}.os-art-orbit{fill:none;stroke:currentColor;stroke-width:.7;stroke-dasharray:3 7;opacity:.5;transform-origin:center;animation:os-orbit 22s linear infinite}.os-art-halo{fill:currentColor;opacity:.07;stroke:currentColor;stroke-width:.6}.os-art-lines{fill:none;stroke:currentColor;stroke-width:1.65;stroke-linecap:round;stroke-linejoin:round}.os-art-star{fill:currentColor;filter:drop-shadow(0 0 5px currentColor)}.card:hover .os-category-art{transform:translateY(-3px) rotate(-3deg)}.os-category-art{transition:transform .35s ease}.detail-visual{min-height:150px;height:180px;aspect-ratio:auto}.detail-visual .os-category-visual{justify-content:center;padding:24px;flex-direction:column;gap:4px;font-size:23px}.detail-visual .os-category-art{width:95px;height:95px}.detail-visual-label{display:none}.filters{flex-wrap:wrap}.list-view .card .card-visual{height:112px;min-width:0}.list-view .os-category-visual{padding:8px;flex-direction:column;justify-content:center;gap:2px;font-size:11px;text-align:center}.list-view .os-category-art{width:56px;height:56px}@keyframes os-orbit{to{transform:rotate(360deg)}}@media(prefers-reduced-motion:reduce){.os-art-orbit{animation:none}.os-category-art{transition:none}}@media(max-width:600px){.card-measures .measure-number.os-noise{font-size:22px}.os-category-visual{font-size:14px}.filters select{max-width:100%}}\n'''
cat=json.loads((root/'catalog.json').read_text(encoding='utf-8'))
for item in cat: item.setdefault('category','Пространство')
# Backup outside repository to avoid committing old source files.
backup=root.parent/(root.name+'-backup-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));backup.mkdir()
for p in ['app.js','style.css','index.html','catalog.json','welcome.html']:
    if (root/p).exists(): shutil.copy2(root/p,backup/p)
for p,v in [('app.js',s),('style.css',c),('index.html',h),('welcome.html',welcome),('catalog.json',json.dumps(cat,ensure_ascii=False,indent=2)+'\n')]: (root/p).write_text(v,encoding='utf-8')
print('Готово. Изменены index.html, app.js, style.css, catalog.json; добавлен welcome.html. Резервная копия:',backup)
