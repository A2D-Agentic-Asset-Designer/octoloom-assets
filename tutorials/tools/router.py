#!/usr/bin/env python3
"""Generate the Model Router tutorials (octoloom#538), in the style of the broker tutorials (build.py).

Usage: python3 tutorials/tools/router.py <path-to-octoloom-repo> [--no-shots] [ids...]
Reads media/router-templates (index.json, agent-network.yaml, exchange.json, README.md) and writes
tutorials/<id>/README.md plus screenshots taken with the repo's headless harness
(.claude/skills/octoloom-screenshot/shot.mjs, needs `npm run build` first). Three paths, like every
template tutorial: Just use it, Learn step by step, Build it from scratch (staged states of the same
router, from New Project -> Model Router -> Blank router). Only template data, no org data: URLs in
screenshots are gateway.example.com.
"""
import copy, json, os, re, shutil, subprocess, sys, tempfile
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)                      # tutorials/
ASSETS = 'https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials'
args = [a for a in sys.argv[1:] if not a.startswith('--')]
REPO = os.path.abspath(args[0]); ONLY = set(args[1:])
SHOTS = '--no-shots' not in sys.argv
T = os.path.join(REPO, 'media', 'router-templates')
INDEX = json.load(open(os.path.join(T, 'index.json')))['templates']
NS = '68ef9520-24e9-4cf2-b2f5-620025690913'
PNAME = {'openai': 'OpenAI', 'anthropic': 'Anthropic', 'gemini': 'Google Gemini'}
FMT = {'openai': 'OpenAI (`/chat/completions`)', 'anthropic': 'Anthropic (`/messages`)', 'gemini': 'Gemini (`/models/<model>:generateContent`)'}
STAGES = ['callers', 'access', 'classify', 'pick', 'guard', 'route', 'provider']
STAGE_LABEL = {'callers': 'Callers', 'access': 'Access', 'classify': 'Read the prompt', 'pick': 'Pick the model', 'guard': 'Guard', 'route': 'Route', 'provider': 'Provider'}
# The first chat sample (rule 1) asks "In two sentences, what can you help me with?": an illustrative answer per use case.
HELLO = {
    'router-support-desk': 'I can help with billing questions, password resets and the status of your orders. Ask me anything about your account.',
    'router-dev-copilot': 'I can explain code, write small functions and tests, and review a diff. Paste the code and tell me what you need.',
    'router-clinic-notes': 'I can summarise visit notes, draft referral letters and turn notes into plain words for patients. I never store records.',
    'router-claims-triage': 'I can read a claim, sort it as simple, complex or legal, and draft the next step for the handler.',
    'router-multi-provider': 'I can answer questions, draft short texts and summarise long ones. Your app picks the provider by the model name.',
    'router-enterprise-gateway': 'I can answer questions, write code, analyse numbers and summarise long documents. Your request goes to the model that suits the task.',
    'router-any-client': 'I can answer in whichever format your SDK speaks: OpenAI, Anthropic or Gemini. Ask me anything.',
    'router-hr-helpdesk': 'I can answer questions about leave, benefits and HR policies, and draft letters for you to review.',
    'router-shopping-assistant': 'I can suggest products, compare them and write short descriptions. Tell me who you are shopping for.',
    'router-travel-concierge': 'I can book or change trips, plan itineraries and help with complaints such as delays or lost luggage.',
    'router-finance-analyst': 'I can explain financial ratios, build simple models and draft report summaries. I do not act on non-public information.',
    'router-public-records': 'I can summarise public records and rewrite them in plain language. Sealed cases stay out of reach.',
}

# ---------- data ----------
def meta():
    """Router key, chat models, sample prompts, chat path and the Blank router of every template, from the repo's own code."""
    src = open(os.path.join(HERE, 'router_meta.ts')).read().replace("'REPO/", f"'{REPO}/")
    tmp = tempfile.mkdtemp(prefix='octo-rt-')
    ts, js = os.path.join(tmp, 'm.ts'), os.path.join(tmp, 'm.cjs')
    open(ts, 'w').write(src)
    nm = os.path.join(REPO, 'node_modules')
    subprocess.run([os.path.join(nm, '.bin', 'esbuild'), ts, '--bundle', '--platform=node', '--format=cjs', '--outfile=' + js, '--log-level=warning', '--alias:yaml=' + os.path.join(nm, 'yaml')], check=True)
    out = json.loads(subprocess.run(['node', js, REPO], check=True, capture_output=True, text=True).stdout)
    shutil.rmtree(tmp)
    return out

def readme_parts(text):
    secs, cur = {}, '_head'
    for line in text.splitlines():
        m = re.match(r'^## (.+)', line)
        if m: cur = m.group(1).strip(); secs[cur] = []; continue
        secs.setdefault(cur, []).append(line)
    return {k: '\n'.join(v).strip() for k, v in secs.items()}

def try_items(section):
    """The Try it list of a router README: prompt, curl line, You should see."""
    out, cur = [], None
    for line in section.splitlines():
        m = re.match(r'^- \*\*(.+?)\*\*\s*$', line)
        if m: cur = {'prompt': m.group(1).strip(), 'curl': '', 'see': ''}; out.append(cur); continue
        m = re.match(r'^\s+- `(curl .+)`\s*$', line)
        if m and cur: cur['curl'] = m.group(1); continue
        m = re.match(r'^\s+- You should see:\s*(.+)', line)
        if m and cur: cur['see'] = m.group(1).strip()
    return out

def secrets(ex):
    out = []
    for g, x in (ex.get('metadata', {}).get('variables') or {}).items():
        for n, d in (x or {}).items():
            if isinstance(d, dict) and d.get('secret'): out.append((f'{g}.{n}', d.get('description', '')))
    return out

def model(t):
    d = os.path.join(T, t['id'])
    y = yaml.safe_load(open(os.path.join(d, 'agent-network.yaml')))
    ex = json.load(open(os.path.join(d, 'exchange.json')))
    key = next(iter(y['modelRouters']))
    return {'yaml': y, 'ex': ex, 'readme': open(os.path.join(d, 'README.md')).read(), 'key': key, 'r': y['modelRouters'][key]}

def c(s):
    s = str(s)
    return '``' + s + '``' if '`' in s else '`' + s + '`'

def ref_name(x):
    return (x or {}).get('ref', {}).get('name') if isinstance(x, dict) else None

def model_id(m):
    if isinstance(m, str): return m
    if m.get('id'): return m['id']
    n = ref_name(m) or ''
    return n.split('/', 1)[1] if '/' in n else n

def provider_of(m):
    n = ref_name(m) or ''
    return n.split('/', 1)[0] if '/' in n else None

def when_text(w):
    w = w or {}
    parts = []
    for h in w.get('headers') or []:
        parts.append(f"header {c(h.get('name'))} = {c(h.get('equals', h.get('value', '')))}")
    mm = w.get('model') or {}
    if mm.get('ids'): parts.append('model is ' + ' or '.join(c(x) for x in mm['ids']))
    if mm.get('patterns'): parts.append('model matches ' + ' or '.join(c(x) for x in mm['patterns']))
    for k in w.get('classification') or []:
        parts.append(f"{c(k.get('classifier'))} says {c(k.get('category'))}" + (f" (score ≥ {k['minScore']})" if k.get('minScore') else ''))
    if w.get('regex'): parts.append('the prompt matches ' + ' or '.join(c(x) for x in w['regex']))
    return ' and '.join(parts) or 'always'

def providers(r):
    return [(k, ref_name(s) or k) for k, s in (r.get('services') or {}).items()]

def formats(r):
    i = r.get('interface') or {}
    f = i.get('formats')
    if isinstance(f, dict): return [(k, (v or {}).get('path', '')) for k, v in f.items()]
    if f: return [(x.get('format'), x.get('path', '')) for x in f]
    return [(i.get('format', 'openai'), '')]

# ---------- screenshots ----------
def dep_ctx(y, ex):
    deps = {d['assetId']: {'groupId': d['groupId'], 'version': d['version'], 'classifier': d['classifier']} for d in ex.get('dependencies') or [] if d.get('classifier') == 'llm-metadata'}
    return {'version': 'v2', 'declaredVars': [f'{g}.{n}' for g, x in (ex.get('metadata', {}).get('variables') or {}).items() for n in (x or {})], 'dependencies': deps}

OPEN = "[...document.querySelectorAll('.nc-btn')].find(b=>b.textContent.includes('Open'))?.click()"

def stage_js(st):
    return OPEN + f"; setTimeout(()=>document.querySelectorAll('.mr-stage')[{STAGES.index(st)}]?.click(),250)"

def net_spec(name, tid, text, ctx, after=None, size='1600,950'):
    s = {'name': name, 'view': 'network', 'size': size, 'messages': [
        {'type': 'doc', 'kind': 'network', 'fileName': 'agent-network.yaml', 'uri': f'file:///demo/{tid}/agent-network.yaml', 'text': text, 'guidesSeen': ['v1', 'v2', 'agent'], 'network': ctx}]}
    if after: s['after'] = after
    return s

def chat_spec(t, m, mt):
    tid, key = t['id'], m['key']
    rel = f'media/router-templates/{tid}'
    url = f"https://gateway.example.com{m['r']['interface']['basePath']}"
    ps = mt['prompts']
    first = ps[0]
    guard = next((p for p in ps if p['group'] == 'guard' and p['expect']['status'] == 403), None)
    ask = lambda p: {'router': key, 'model': p['model'], 'prompt': p['id'], 'scenario': p['scenario'], **({'headers': p['headers']} if p.get('headers') else {})}
    turns = [{'id': 1, 'role': 'user', 'text': first['text'], 'at': 1700000000000, 'ask': ask(first)},
             {'id': 2, 'role': 'agent', 'text': HELLO.get(tid, 'Sure, ask me anything.'), 'at': 1700000001000, 'ask': ask(first),
              'reply': {'ok': True, 'text': '', 'state': 'completed', 'httpStatus': 200, 'ms': 840, 'model': first['expect'].get('model', ''), 'usage': {'input': 380, 'output': 36}}}]
    if guard:
        turns += [{'id': 3, 'role': 'user', 'text': guard['text'], 'at': 1700000002000, 'ask': ask(guard)},
                  {'id': 4, 'role': 'agent', 'text': 'HTTP 403: {"error":{"message":"The request was blocked by a content policy.","type":"prompt_blocked"}}', 'at': 1700000003000, 'ask': ask(guard),
                   'reply': {'ok': False, 'text': '', 'state': 'rejected', 'httpStatus': 403, 'ms': 95}}]
    rt = {'key': key, 'url': url, 'basePath': m['r']['interface']['basePath'], 'format': mt['format'], 'path': mt['path'], 'models': mt['models'],
          'prompts': [{k: v for k, v in p.items() if k != 'path'} for p in ps], 'authHint': mt['authHint']}
    return {'name': 'chat', 'view': 'chat', 'size': '1500,950',
            'state': {'chat:broker': 'router:' + key, 'chat:target': 'deployed', 'chat:convs': {'router:' + key: {'turns': turns}}},
            'messages': [{'type': 'chatInit', 'dir': f'/tmp/{t["assetId"]}', 'project': t['assetId'], 'version': 'v2', 'network': f'@file:{rel}/agent-network.yaml', 'brokers': [], 'routers': [rt],
                          'deployment': {'env': 'Sandbox', 'gateway': 'example-gateway', 'status': 'running', 'brokers': [], 'routers': [{'key': key, 'url': url, 'ok': True, 'http': 401}]}, 'auth': {}}]}

def specs(t, m, mt):
    tid = t['id']
    rel = f'media/router-templates/{tid}'
    ctx = dep_ctx(m['yaml'], m['ex'])
    pick = f"document.querySelectorAll('.np-style')[2]?.click(); setTimeout(()=>{{[...document.querySelectorAll('.np-tab')].find(b=>b.textContent.startsWith('{'Use cases' if t['category']=='usecase' else 'Starters'}'))?.click(); setTimeout(()=>{{const c=[...document.querySelectorAll('.np-card2')].find(b=>b.querySelector('.np-ct')?.textContent==={json.dumps(t['title'])}); c?.click(); c?.scrollIntoView({{block:'center'}});}},80)}},80)"
    sp = [{'name': 'new-project', 'view': 'newProject', 'size': '1300,1100', 'messages': [
            {'type': 'newProjectInit', 'version': 'v2', 'templates': '@json:media/router-templates/index.json#templates', 'source': 'bundled', 'folder': '/Users/demo/projects'},
            {'type': 'newProjectReadme', 'id': tid, 'text': f'@file:{rel}/README.md'}], 'after': pick},
          net_spec('canvas', tid, f'@file:{rel}/agent-network.yaml', ctx),
          net_spec('router', tid, f'@file:{rel}/agent-network.yaml', ctx, OPEN),
          net_spec('walk', tid, f'@file:{rel}/agent-network.yaml', ctx, OPEN + "; setTimeout(()=>[...document.querySelectorAll('button')].find(b=>b.textContent.includes('Walk a request'))?.click(),250)"),
          chat_spec(t, m, mt)]
    for st, *_ in path3_stages(t, m, mt):
        sp.append(net_spec('scratch-' + st, tid, _[0], _[1], stage_js(STAGE_OF[st])))
    return sp

def shoot(tid, sp, theme):
    tmp = tempfile.mkdtemp(prefix='octo-rtut-')
    img = os.path.join(OUT, tid, 'img'); os.makedirs(img, exist_ok=True)
    files = []
    for s in sp:
        s = dict(s, themes=[theme])
        p = os.path.join(tmp, s['name'] + '.json'); json.dump(s, open(p, 'w')); files.append(p)
    subprocess.run(['node', os.path.join(REPO, '.claude/skills/octoloom-screenshot/shot.mjs'), *files], cwd=REPO, env=dict(os.environ, OUT=tmp), check=True, stdout=subprocess.DEVNULL)
    for s in sp:
        dst = os.path.join(img, s['name'] + '.png')
        shutil.copy(os.path.join(tmp, s['name'] + '.png'), dst)
        subprocess.run(['sips', '-Z', '1600', dst], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.rmtree(tmp)

# ---------- Path 3: the same router from the Blank router ----------
STAGE_OF = {'blank': 'callers', 'callers': 'callers', 'providers': 'provider', 'access': 'access', 'classify': 'classify', 'pick': 'pick', 'guard': 'guard', 'route': 'route'}

def dump(y):
    class D(yaml.SafeDumper):
        def ignore_aliases(self, data): return True
    return yaml.dump(y, Dumper=D, sort_keys=False, allow_unicode=True, width=10000)

def path3_stages(t, m, mt):
    """(stage, yaml text, network ctx, what was added) from the Blank router to the template's router."""
    fin = m['r']; key = m['key']
    blank = yaml.safe_load(mt['blank'])
    y = copy.deepcopy(blank); r = y['modelRouters'][key]
    ex = {'metadata': {'variables': {'openai': {'apiKey': {'secret': True}}}}, 'dependencies': [{'groupId': NS, 'assetId': 'openai', 'version': '1.0.0', 'classifier': 'llm-metadata'}]}
    out = [('blank', dump(y), dep_ctx(y, ex))]
    # 1 Callers: base path and format(s); the models come with the providers below
    r['interface']['basePath'] = fin['interface']['basePath']
    if fin['interface'].get('formats'):
        r['interface'].pop('format', None); r['interface']['formats'] = copy.deepcopy(fin['interface']['formats'])
    else: r['interface']['format'] = fin['interface'].get('format', 'openai')
    out.append(('callers', dump(y), dep_ctx(y, ex)))
    # 2 Providers dropped from the Asset Palette, then the models callers ask for
    for k, s in (fin.get('services') or {}).items():
        r.setdefault('services', {})[k] = copy.deepcopy(s)
        if k != 'openai':
            ex['metadata']['variables'][k] = {'apiKey': {'secret': True}}
            ex['dependencies'].append({'groupId': NS, 'assetId': k, 'version': '1.0.1', 'classifier': 'llm-metadata'})
    r['interface']['models'] = copy.deepcopy(fin['interface']['models'])
    out.append(('providers', dump(y), dep_ctx(y, ex)))
    if fin['interface'].get('access'):
        r['interface']['access'] = copy.deepcopy(fin['interface']['access']); out.append(('access', dump(y), dep_ctx(y, ex)))
    if fin.get('classifiers'):
        r['classifiers'] = copy.deepcopy(fin['classifiers']); out.append(('classify', dump(y), dep_ctx(y, ex)))
    if fin.get('overrides'):
        r['overrides'] = copy.deepcopy(fin['overrides']); out.append(('pick', dump(y), dep_ctx(y, ex)))
    if fin.get('guardrails'):
        r['guardrails'] = copy.deepcopy(fin['guardrails']); out.append(('guard', dump(y), dep_ctx(y, ex)))
    if (fin.get('routing') or {}).get('routes') or (fin.get('routing') or {}).get('defaultRoute') != (blank['modelRouters'][key].get('routing') or {}).get('defaultRoute'):
        r['routing'] = copy.deepcopy(fin['routing']); out.append(('route', dump(y), dep_ctx(y, ex)))
    return out

def img(tid, name, alt):
    return f'![{alt}]({ASSETS}/{tid}/img/{name}.png)'

def describe_classifiers(r):
    L = []
    for k, x in (r.get('classifiers') or {}).items():
        cfg = x.get('configuration') or {}
        mode = 'predicates' if x.get('predicates') else 'choice'
        fc = 'fail closed (an error blocks the request)' if cfg.get('failClosed') else 'fail open (an error lets the request through)'
        if mode == 'choice':
            cats = ', '.join(c(z.get('label')) for z in (x.get('choice') or {}).get('categories') or [])
            L.append(f"- **{k}** ({c(cfg.get('modelId'))}, {fc}): picks one category, {cats}. Question: *{(x.get('choice') or {}).get('instructions', '')}*")
        else:
            for p in x.get('predicates') or []:
                L.append(f"- **{k}** ({c(cfg.get('modelId'))}, {fc}): yes / no on {c(p.get('label'))}" + (f" (score ≥ {p['minScore']})" if p.get('minScore') else '') + f". Question: *{p.get('instructions', '')}*")
    return L

def describe_rules(r):
    ov = r.get('overrides') or {}
    L = []
    for i, x in enumerate(ov.get('mappingRules') or []):
        L.append(f"| {i + 1} | Mapping | {when_text(x.get('when'))} | {c(x.get('withModelId'))} |")
    for x in ov.get('costRules') or []:
        tg = ', '.join(c(model_id(z)) for z in x.get('targetModels') or [])
        L.append(f"| {len(L) + 1} | Cost ({x.get('tier', '').strip(chr(34)).replace('#[', '').replace(']', '').replace(chr(39), '') or 'any'} tier) | {when_text(x.get('when'))} | the cheapest good model of {tg} |")
    return L

def describe_guards(r):
    L = []
    for g in r.get('guardrails') or []:
        for x in (g.get('configuration') or {}).get('rules') or []:
            a = x.get('action', g.get('action', 'block'))
            L.append(f"| {c(g.get('name'))} | {c(x.get('name'))} | {when_text(x.get('when'))} | {'**block** (HTTP 403, no provider is called)' if a == 'block' else '**passthrough** (only reported in the log)'} |")
    return L

def describe_routes(r):
    ro = r.get('routing') or {}
    L = [f"| {when_text(x.get('when'))} | {c(ref_name(x.get('service')))} |" for x in ro.get('routes') or []]
    if ro.get('defaultRoute'): L.append(f"| anything else (default route) | {c(ref_name(ro['defaultRoute'].get('service')))} |")
    return L

def path3(t, m, mt):
    r, key, tid = m['r'], m['key'], t['id']
    st = {s for s, *_ in path3_stages(t, m, mt)}
    provs = [k for k, _ in providers(r)]
    L = ['## Path 3: Build it from scratch', '',
         f"Build the same router yourself, starting from the **Blank router**: no YAML typed, only the stage chips, the inspector, the **+** toolbox and the Asset Palette. Each screenshot shows the router after the step. At the end your `agent-network.yaml` matches the template.", '']
    n = 1
    L += [f'### Step {n}. Create a Blank router', '',
          f"**Home → New Project**, pick the **Model Router** style, the **Starters** tab and **Blank router**. Name it **{m['yaml']['info']['label']}**, pick the folder and click **Create**. Octoloom writes a router with one format, one model (`gpt-5.6-terra`) and the OpenAI provider, and its `exchange.json` with `openai.apiKey` as a secret. Open the router card (**Open**) then click **Router** in its toolbar and set **Router id** to {c(key)}.", '',
          img(tid, 'scratch-blank', 'The Blank router, opened'), '']
    n += 1
    fm = formats(r)
    L += [f'### Step {n}. Callers: base path and format', '',
          f"Click the **1 Callers** chip. Set **Base path** to {c(r['interface']['basePath'])}" + (f" and keep the format **{FMT.get(fm[0][0], fm[0][0])}**." if len(fm) == 1 else f", and under **Formats** add {', '.join(FMT.get(f, f) + ' on ' + c(p) for f, p in fm)}.") + ' **Sign-in** stays **API key**: callers send `x-api-key: <client id>:<client secret>` of a client application with a contract for the router.', '',
          img(tid, 'scratch-callers', 'Callers: base path and format'), '']
    n += 1
    extra = [p for p in provs if p != 'openai']
    models = [model_id(x) for x in r['interface']['models']]
    virt = [model_id(x) for x in r['interface']['models'] if isinstance(x, dict) and x.get('id')]
    L += [f'### Step {n}. Providers and the models callers ask for', '']
    if extra:
        L.append(f"Open the **Asset Palette**, tab **Agent Fabric**, filter **LLMs**, and drag {', '.join('**' + PNAME.get(p, p) + '**' for p in extra)} onto the router card. Each drop adds the provider under **services**, its llm-metadata dependency to `exchange.json` and its API key as a secret variable ({', '.join(c(p + '.apiKey') for p in extra)}).")
    else:
        L.append('The OpenAI provider is already there from the Blank router.')
    L += ['', f"Back in **1 Callers → Models they ask for**, add the models: " + ', '.join(c(x) for x in models) + '. ' +
          (f"{', '.join(c(x) for x in virt)} {'is a' if len(virt) == 1 else 'are'} **virtual** (**+ → Model → Virtual model**, or type a new name): a name only, a rule in *Pick the model* chooses the real model. " if virt else '') +
          'The others are provider models (**+ → Model → Provider model**): callers ask for them by their own name.' + ('' if 'gpt-5.6-terra' in models else ' Then remove `gpt-5.6-terra`: this router does not expose it.'), '',
          img(tid, 'scratch-providers', 'Providers and models'), '']
    if 'access' in st:
        n += 1
        L += [f'### Step {n}. Access', '', '**+ → Access rule** and pick which client groups may use which model.', '', img(tid, 'scratch-access', 'Access rules'), '']
    if 'classify' in st:
        n += 1
        L += [f'### Step {n}. Read the prompt: classifiers', '',
              '**+ → Classifier** adds a ready-made classifier; change its question, categories and model in the inspector (**3 Read the prompt**). A classifier asks a small model about the prompt before any rule runs:', '', *describe_classifiers(r), '',
              img(tid, 'scratch-classify', 'Classifiers'), '']
    if 'pick' in st:
        n += 1
        ov = r.get('overrides') or {}
        L += [f'### Step {n}. Pick the model: rules', '',
              '**+ → Model rule** adds a mapping rule (or **Cheapest good model**, a cost rule). In **4 Pick the model**, set each condition (**When**: model, header, classifier category) and **Use model**. Rules are checked top to bottom and the first match wins; **Move up** / **Move down** change the order.', '',
              '| # | Kind | When | Model |', '|---|---|---|---|', *describe_rules(r), '',
              (f"**Default model**: {c(ov['defaultModelId'])}: a request that matches no rule gets it." if ov.get('defaultModelId') else 'No default model: a request that matches no rule keeps the model it asked for.'), '',
              img(tid, 'scratch-pick', 'Pick the model'), '']
    if 'guard' in st:
        n += 1
        L += [f'### Step {n}. Guard: guardrails', '',
              '**+ → Guardrail** has ready-made rules (card numbers, IBANs, prompt injection, e-mail addresses and more) and the rules of your classifiers. In **5 Guard**, set each rule to **block** or **passthrough**:', '',
              '| Guardrail | Rule | When | Action |', '|---|---|---|---|', *describe_guards(r), '',
              img(tid, 'scratch-guard', 'Guardrails'), '']
    if 'route' in st:
        n += 1
        L += [f'### Step {n}. Route: which provider', '',
              '**+ → Route** adds a route by model pattern; in **6 Route** pick the provider under **Send to**. Routes are checked from the last one up, the default route takes the rest:', '',
              '| When | Provider |', '|---|---|', *describe_routes(r), '',
              img(tid, 'scratch-route', 'Routes'), '']
    n += 1
    L += [f'### Step {n}. Check it', '',
          '**Walk a request** (Path 2) now gives the same answers as the template, and the **Problems** bar is empty. Compare your `agent-network.yaml` in the **Code** view with the template file: the keys are the same. Then go on with Path 2 from *Run it locally*.', '']
    return L

# ---------- markdown ----------
def tutorial(t, m, mt, nxt, prev):
    tid, r, key = t['id'], m['r'], m['key']
    rp = readme_parts(m['readme'])
    items = try_items(rp.get('Try it', ''))
    sec = secrets(m['ex'])
    provs = providers(r)
    fm = formats(r)
    rt = t.get('router') or {}
    kind = 'Use case' if t['category'] == 'usecase' else 'Starter'
    L = [f"# Tutorial: {t['title']}", '',
         f"[All tutorials](../README.md) · [Getting started](../getting-started.md) · Model Router (Agent Network 2.0, no broker) · {kind}", '',
         f"> {t['summary']}", '',
         '| Models | Providers | Rules | Classifiers | Guardrails | Template id |', '|---|---|---|---|---|---|',
         f"| {rt.get('models', len(r['interface']['models']))} | {', '.join(PNAME.get(p, p) for _, p in provs)} | {rt.get('rules', 0)} | {rt.get('classifiers', 0)} | {rt.get('guardrails', 0)} | {c(tid)} |", '',
         'A **Model Router** is one LLM endpoint on your Agent Fabric gateway. Apps call it with their usual SDK; the router reads each request, picks the real model, checks the prompt and sends it to the right provider. It needs no broker and no agent.', '',
         'There are three ways to use this template:', '',
         '1. **[Just use it](#path-1-just-use-it)**: create the project, deploy it and chat with it in about 10 minutes.',
         '2. **[Learn step by step](#path-2-learn-step-by-step)**: the same steps, with what each stage of the router does and how Octoloom shows it.',
         '3. **[Build it from scratch](#path-3-build-it-from-scratch)**: start from the Blank router and build the same router yourself, no code, one screenshot per step.', '',
         '## Before you start', '',
         '- VS Code with **Octoloom for Agent Fabric** installed (Marketplace), version 0.9.32 or later.',
         '- An Anypoint organization with Agent Fabric, an environment, a [Small Managed Omni Gateway](https://octoloom.a2d-ai.com/start/gateway/) (Flex 1.15.1 or later) and a [connected app](https://octoloom.a2d-ai.com/start/connected-app/) (client ID and secret). New to Anypoint? **[Before you start](https://octoloom.a2d-ai.com/start/)** shows every step with videos.',
         '- An API key for ' + ' and '.join(f'**{PNAME.get(p, p)}**' for _, p in provs) + ': the router calls the provider with it.',
         '- For **Run locally**: Docker Desktop (or another Docker engine) running.', '',
         '## Path 1: Just use it', '',
         f"1. **Home → New Project**, pick the **Model Router** style, then **{'Use cases' if t['category']=='usecase' else 'Starters'}** and the card **{t['title']}**. Choose a folder and click **Create**.",
         '2. **Deploy.** In **Projects & Deploy**, click **Deploy** on the project, pick your gateway and enter the provider keys:']
    for k, d in sec: L.append(f'   - {c(k)}: {d}')
    L += ['3. **Chat.** When the status light is green, click the chat icon on the deployment box and pick a sample prompt, or paste:']
    for p in items: L.append(f"   - `{p['prompt']}`")
    L += ['', 'Done. The rest of this page explains what you just ran.', '',
          '## Path 2: Learn step by step', '',
          '### Step 1. Connect Octoloom', '',
          'Open **Setup & Connect** (Octoloom side bar) and connect **Agent Fabric**: the connected app client ID and secret and the organization. Pick the environment. The Tooling list shows Node.js, Java and anypoint-cli-v4 with its agent-network plugin (1.7.0 or later builds model routers). Use **Install** or **Repair** on any red row.', '',
          '### Step 2. Create the project from the template', '',
          f"On **Home**, click **New Project** and pick the **Model Router** style. In **{'Use cases' if t['category']=='usecase' else 'Starters'}**, click **{t['title']}**. The right side shows the template README: what the router does, **Deploy** and **Try it**. Keep the suggested name `{t['assetId']}` or type your own, pick the folder and click **Create**.", '',
          img(tid, 'new-project', f"New Project dialog with {t['title']} selected"), '',
          'Octoloom writes `agent-network.yaml` (a router-only agent network), `exchange.json` (the provider dependencies and the API keys as secret variables) and `README.md`, and opens the canvas.', '',
          '### Step 3. The router on the network canvas', '',
          img(tid, 'canvas', f"{t['title']} on the network canvas"), '',
          f"The router is one card: the models callers can ask for ({', '.join(c(model_id(x)) for x in r['interface']['models'])}) and the providers it calls ({', '.join(PNAME.get(p, p) for _, p in provs)}). Click **Open** to design what happens to each request.", '',
          '### Step 4. Seven stages, one request', '',
          img(tid, 'router', f"{t['title']} opened: the seven stages"), '',
          'Inside, a request flows through seven stages, from the callers to the provider: **1 Callers**, **2 Access**, **3 Read the prompt**, **4 Pick the model**, **5 Guard**, **6 Route**, **7 Provider**. Each chip shows whether the stage is set, optional or still missing, and opens its own inspector. **Next** at the bottom of each inspector goes to the next stage. Every change in the inspector is a change to `agent-network.yaml`, so the YAML stays the source of truth (**Code** view).', '',
          f"- **Callers**: apps call {c(r['interface']['basePath'])} " + (f"in the {FMT.get(fm[0][0], fm[0][0])} format" if len(fm) == 1 else f"in {len(fm)} formats: " + ', '.join(FMT.get(f, f) + (f' on {c(p)}' if p else '') for f, p in fm)) + ', with `x-api-key: <client id>:<client secret>`.']
    cl = describe_classifiers(r)
    if cl: L += ['- **Read the prompt**: before any rule, a small model reads the prompt:', *['  ' + x for x in cl]]
    rr = describe_rules(r)
    if rr: L += ['- **Pick the model**: the rules, top to bottom, the first match wins:', '', '  | # | Kind | When | Model |', '  |---|---|---|---|', *['  ' + x for x in rr], '']
    ov = r.get('overrides') or {}
    L.append(f"  Default model: {c(ov['defaultModelId'])}." if ov.get('defaultModelId') else '  No default model: a request that matches no rule keeps the model it asked for.')
    gg = describe_guards(r)
    if gg: L += ['- **Guard**: every prompt is checked before a provider sees it:', '', '  | Guardrail | Rule | When | Action |', '  |---|---|---|---|', *['  ' + x for x in gg], '']
    L += ['- **Route** picks the provider:', '', '  | When | Provider |', '  |---|---|', *['  ' + x for x in describe_routes(r)], '']
    L += ['### Step 5. Walk a request', '',
          img(tid, 'walk', 'Walk a request'), '',
          '**Walk a request** (the play button at the end of the stages) sends nothing: pick a model, type a prompt (and headers), and the router view shows every decision, the rule that matched, the guardrail result, the route and the provider, and lights up the path on the canvas. Use it to check a rule before you deploy.', '',
          '### Step 6. Validate and build', '',
          'In the canvas toolbar, open the CLI menu: **Validate** checks the project and lists problems in the Problems panel (click one to jump to the stage). **Build** packages the router locally with anypoint-cli-v4.', '',
          '### Step 7. Run it locally', '',
          'In **Projects & Deploy**, click **Run locally**: Octoloom starts a Flex gateway and its control center in Docker and runs the router there, with no Anypoint deploy. Leave the port empty for the default, and type the provider keys (or leave them empty to be asked). When the box turns green it lists the local router URL; the chat icon opens the chat on the local run, which uses the default key of the local control center.', '',
          '### Step 8. Deploy', '',
          'Click **Deploy** on the project. Pick your gateway (the chips show its status and space), keep **Publish before deploy** on, and enter the provider keys. Nothing you type is stored:', '']
    for k, d in sec: L.append(f'- {c(k)}: {d}')
    L += ['', 'The status light goes from blue (deploying) to green. The deployment box shows the router endpoint (gateway URL + base path) with a Copy button. Callers need a client application with a contract for the router: request access to it in Exchange, then use `<client id>:<client secret>` as the key.', '',
          '### Step 9. Chat with the router', '',
          img(tid, 'chat', f"{t['title']} in the chat"), '',
          '*The answers in the screenshot are an illustration; the real wording changes from run to run.*', '',
          'Click the chat icon on the deployment box (or on the local run). Above the input, the **sample prompts** are grouped by what they show (Pick the model, Guardrails, Routes, Models): each one sets the model and the headers, and says what should happen. Every reply shows the model that really answered, the tokens and the time; a blocked prompt shows the 403 of the guardrail. On the left, the router canvas lights the path of the reply. The **Model Router Viewer** lists the requests with their decisions, and **Monitoring** shows the tokens per client, provider and model of a deployed router.', '',
          'Or call it from any client. Set `ROUTER` to the endpoint and `KEY` to `<client id>:<client secret>`:', '', '| Prompt | Request | You should see |', '|---|---|---|']
    for p in items: L.append(f"| {p['prompt']} | `{p['curl'].replace('|', '/')}` | {p['see'].replace('|', '/')} |")
    L += ['', *path3(t, m, mt),
          '## What you learned', '',
          '- How a Model Router works: one endpoint, seven stages from the callers to the provider, and no broker.',
          '- How the canvas, the stage inspectors and the code view edit the same YAML.',
          *(['- How virtual models let apps ask for a name while the router picks the real model.'] if any(isinstance(x, dict) and x.get('id') for x in r['interface']['models']) else []),
          *(['- How classifiers read the prompt with a small model, and how rules use their answer.'] if r.get('classifiers') else []),
          *(['- How a cost rule picks the cheapest good model for the task.'] if ov.get('costRules') else []),
          *(['- How guardrails block or only report a prompt before a provider sees it.'] if r.get('guardrails') else []),
          *(['- How one endpoint reaches several providers, routed by the model name.'] if len(provs) > 1 else []),
          '- How to walk a request, run the router locally, deploy it and chat with it.', '',
          '## Next', '']
    if prev: L.append(f"- Previous: [{prev['title']}](../{prev['id']}/README.md)")
    if nxt: L.append(f"- Next: [{nxt['title']}](../{nxt['id']}/README.md)")
    L += ['- [All tutorials](../README.md)', '', '---', f'Generated from the `{tid}` template (Octoloom `media/router-templates/{tid}`). Screenshots use fake data.', '']
    return '\n'.join(L)

LEVEL = {'beginner': 0, 'intermediate': 1, 'advanced': 2, 'expert': 3}
ORDER_KEY = lambda t: (LEVEL.get(t.get('level'), 1), t.get('minutes', 0), t['title'])

def index_section():
    L = ['## Model Routers (Agent Network 2.0)', '', 'One LLM endpoint on your gateway: the router picks the real model, checks the prompt and sends it to the right provider. No broker needed.', '',
         '| Tutorial | Level | Models | Providers | Rules | Classifiers | Guardrails |', '|---|---|---|---|---|---|---|']
    for t in sorted([x for x in INDEX if x['category'] == 'usecase'], key=ORDER_KEY):
        r = model(t)['r']; rt = t.get('router') or {}
        L.append(f"| [{t['title']}]({t['id']}/README.md) | {t.get('level', '').capitalize()} | {rt.get('models', 0)} | {', '.join(PNAME.get(p, p) for _, p in providers(r))} | {rt.get('rules', 0)} | {rt.get('classifiers', 0)} | {rt.get('guardrails', 0)} |")
    return '\n'.join(L) + '\n'

def main():
    mts = meta()
    lst = sorted([x for x in INDEX if x['category'] == 'usecase'], key=ORDER_KEY)
    for i, t in enumerate(lst):
        if ONLY and t['id'] not in ONLY: continue
        m = model(t); mt = mts[t['id']]
        os.makedirs(os.path.join(OUT, t['id']), exist_ok=True)
        open(os.path.join(OUT, t['id'], 'README.md'), 'w').write(tutorial(t, m, mt, lst[i + 1] if i + 1 < len(lst) else None, lst[i - 1] if i else None))
        if SHOTS: shoot(t['id'], specs(t, m, mt), 'dark' if i % 2 == 0 else 'light')
        print('ok', t['id'])
    # the Model Routers section of tutorials/README.md, between its markers (build.py writes the rest)
    p = os.path.join(OUT, 'README.md'); s = open(p).read()
    sec = '<!-- routers -->\n' + index_section() + '<!-- /routers -->'
    s = re.sub(r'<!-- routers -->.*?<!-- /routers -->', lambda _: sec, s, flags=re.S) if '<!-- routers -->' in s else s.replace('\n---\nThe tutorials are generated', '\n' + sec + '\n\n---\nThe tutorials are generated')
    open(p, 'w').write(s)

main()
