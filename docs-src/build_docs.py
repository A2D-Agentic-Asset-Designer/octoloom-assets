import re
#!/usr/bin/env python3
"""Generate the Octoloom documentation site (octoloom#301) into docs/ and mkdocs.yml.

Usage: python3 docs-src/build_docs.py <path-to-octoloom-repo>

Sources (nothing is written by hand twice):
  - the Octoloom README (highlights, feature tour, getting started, reference sections)
  - src/model/guides.ts (EXPLAIN cards and the guided tours, the same texts as the in-app Explain button)
  - package.json (commands, settings, version)
  - templates/, tutorials/ and skills/ of this repo
The site is built and published by .github/workflows/docs.yml (MkDocs Material, GitHub Pages).
"""
import html, json, os, re, shutil, subprocess, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_meta import SECTIONS, F, REF_SHOT, CARD_IMG, KEY_SHOT, SHOT_STEP, CARD_SHOT
import changelog_page
import kb
import usage_page

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, 'docs')
REPO = os.path.abspath(sys.argv[1])
RAW = 'https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main'
BLOB = 'https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets/blob/main'
TREE = 'https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets/tree/main'
SITE = 'https://a2d-agentic-asset-designer.github.io/octoloom-assets/'
PUBLIC = 'https://octoloom.a2d-ai.com/'   # the public domain, for link previews (og:url / og:image, octoloom#514)
MARKET = 'https://marketplace.visualstudio.com/items?itemName=octoloom.octoloom'

README = open(os.path.join(REPO, 'README.md')).read()
PKG = json.load(open(os.path.join(REPO, 'package.json')))
INDEX = json.load(open(os.path.join(REPO, 'media', 'templates', 'index.json')))['templates']
TUTS = os.path.join(ROOT, 'tutorials')
TPLS = os.path.join(ROOT, 'templates')
SKILLS = os.path.join(ROOT, 'skills')
UI = os.path.join(HERE, 'img', 'ui')
SHOTS = json.load(open(os.path.join(UI, 'index.json'))) if os.path.exists(os.path.join(UI, 'index.json')) else {}


def market_stats():
    """Install count etc. from the VS Code Marketplace (baked in; marketplace.js refreshes it live)."""
    try:
        req = urllib.request.Request('https://marketplace.visualstudio.com/_apis/public/gallery/extensionquery',
            data=json.dumps({'filters': [{'criteria': [{'filterType': 7, 'value': 'octoloom.octoloom'}]}], 'flags': 914}).encode(),
            headers={'Content-Type': 'application/json', 'Accept': 'application/json;api-version=3.0-preview.1'})
        try:
            raw = urllib.request.urlopen(req, timeout=20).read()
        except Exception:  # local Python without CA certs: fall back to curl
            import subprocess
            raw = subprocess.run(['curl', '-s', '-X', 'POST', req.full_url, '-H', 'Content-Type: application/json',
                                  '-H', 'Accept: application/json;api-version=3.0-preview.1', '--data-binary', req.data.decode()],
                                 capture_output=True, check=True, timeout=30).stdout
        x = json.loads(raw)['results'][0]['extensions'][0]
        st = {t['statisticName']: t['value'] for t in x['statistics']}
        return {'installs': int(st.get('install', 0)), 'rating': st.get('averagerating', 0), 'ratings': int(st.get('ratingcount', 0)),
                'version': x['versions'][0]['version']}
    except Exception as e:
        print('marketplace stats unavailable:', e)
        return {'installs': 0, 'rating': 0, 'ratings': 0, 'version': PKG['version']}


MK = None
SHOT_CAP = {}
for _m in F.values():
    for _sh, _cap in _m.get('shots') or []: SHOT_CAP.setdefault(_sh, _cap)


def img(name, up, caption=None, theme_pair=True, cls=''):
    """A screenshot in light and dark (the one matching the site theme shows)."""
    alt = (caption or name).replace('"', "'")
    base = f'{up}assets/ui/{name}'
    c = f'{{ loading=lazy {cls}}}' if cls else '{ loading=lazy }'
    if theme_pair and os.path.exists(os.path.join(UI, f'{name}-dark.webp')):
        out = f'![{alt}]({base}-light.webp#only-light){c}\n![{alt}]({base}-dark.webp#only-dark){c}'
    else:
        out = f'![{alt}]({base}-light.webp){c}'
    if caption: out = f'<figure markdown>\n{out}\n<figcaption>{caption}</figcaption>\n</figure>'
    return out


CTL_DESC = {
    'Network': 'Open the Agent Network view of the deployed network', 'exchange.json': 'Open the Exchange asset form of this project',
    'Build & Deploy': 'Validate, build, publish and deploy this network', 'Save': 'Save the file (the YAML stays the source of truth)',
    'Collapse card': 'Collapse or expand the card body', 'Edit': 'Edit the linked agents or MCP servers of this broker',
    'Add to the network': 'Add a broker, agent, MCP server, LLM or policy', 'Auto layout': 'Arrange the cards automatically',
    'Zoom out': 'Zoom the canvas out', 'Zoom in': 'Zoom the canvas in', 'Fit to screen': 'Fit all cards into the view',
    'Hide the minimap': 'Show or hide the minimap', 'Overview': 'One row per agent network', 'Policies': 'Policy coverage per network',
    'Governance': 'Governance results per network', 'Authentication': 'Upstream authentication per connection',
    'Origins': 'Where the assets come from', 'Lifecycle': 'Validated, built, published, deployed', 'LLMs': 'LLM providers per network',
    'Code': 'YAML / AgentScript source view',
    'Use another URL': 'Chat with a broker at a different URL', 'Show raw JSON for every reply': 'Show the raw A2A JSON under each reply',
    'Running': 'Show only the running deployments', 'Not deployed': 'Show only the projects that are not deployed',
    'Copy URL': 'Copy the broker URL', 'Check status': 'Ask Agent Fabric for the deployment status',
    'Check deployment status': 'Ask Agent Fabric for the deployment status', 'Workspace report': 'Open the HTML report of all findings',
    'Unpublish from Exchange': 'Remove this version from Exchange', 'Undeploy': 'Stop the deployment (asks first)',
    'Show details': 'Show the full details', 'Setup gateways': 'Pick the Flex gateways to deploy to',
    'Setup & Connect': 'Connect Anypoint, A²D and IDMC', 'Reload the ruleset catalogs and projects': 'Read the rulesets and projects again',
    'Publish to Exchange': 'Publish the assets to Exchange', 'Projects & Deploy': 'The projects list with status lights',
    'Project': 'Project settings', 'Preview': 'Preview the result before you apply it', 'Open folder…': 'Open the project folder',
    'New Version': 'Bump the asset version', 'New project': 'Create a project from a template', 'JSON': 'Show the JSON source',
    'Hide the rulesets': 'Hide the rulesets column', 'Hide the findings': 'Hide the findings column', 'Hide explorer': 'Hide the flow explorer',
    'Governed services': 'The services the rulesets checked', 'Deploy': 'Deploy the network to Agent Fabric',
    'Configuration': 'Deployment settings: environment, gateway, variables', 'Canvas': 'Show the canvas', 'Cancel': 'Close without changes',
    'Add subagent': 'Add a subagent step to the flow', 'Add node': 'Add a step to the flow', 'Add a ruleset YAML file': 'Use a local ruleset file',
    'Unlock to edit': 'Unlock the generated file to edit it by hand', 'Select environment': 'Pick the Anypoint environment',
    'Revert': 'Undo the unsaved changes', 'Remove group': 'Remove this group', 'Re-check': 'Run the checks again',
    'Probabilistic': 'v1 networks: the LLM picks the next agent', 'Deterministic': 'v2 networks: an AgentScript flow decides',
    'Open in text editor': 'Open the file as text', 'Load the trace again': 'Reload the trace', 'Hide the tracer': 'Hide the tracer panel',
    'Form': 'Show the form view', 'Download and open': 'Download the asset and open it as a project',
    'Disconnect from Agent Fabric': 'Sign out of Anypoint', 'Disconnect from A²D': 'Remove the A²D API key',
    'Deployed': 'Show only deployed projects', 'Create from template': 'Create the project', 'Connect': 'Connect with these settings',
    'Cards': 'Show the results as cards', 'Rows': 'Show the results as rows', 'Browse…': 'Pick a folder', 'Back to the network': 'Return to the network canvas',
    'Any status': 'Filter by status', 'All': 'Show all', 'All styles': 'Show v1 and v2 networks', 'MCP': 'Show MCP servers', 'Visual': 'Visual canvas', 'Refresh': 'Read the data again', 'Send': 'Send the message to the broker',
}


# Office Wars (octoloom#513): a series of 35-second shorts, in its own videos repo (octoloom-office-wars, ow/), trailer first
OFFICE_WARS = [
    ('office-wars-trailer', 'Trailer', 'Shadow AI has taken over the office. The Octoloom squad moves in.'),
    ('office-wars-hidden-offices', 'Hidden Offices', 'Whole floors of agents nobody has registered.'),
    ('office-wars-hidden-tools-and-agents', 'Hidden Tools and Agents', 'Agents and tools running where no one can see them.'),
    ('office-wars-register-your-agents', 'Register your agents', 'Find them, register them, bring them into one network.'),
    ('office-wars-coffee-machine', 'Coffee Machine', 'Even the coffee machine runs an agent now.'),
    ('office-wars-not-enough-munition', 'Not enough munition', 'Fighting shadow AI one agent at a time does not scale.'),
    ('office-wars-policy-violation', 'Policy Violation', 'An agent breaks the rules, and the policies catch it.'),
    ('office-wars-governance', 'Governance', 'Rulesets keep every agent in line.'),
    ('office-wars-governed-agents', 'Governed Agents', 'Agents with policies, authentication and governance on.'),
    ('office-wars-enterprise-governance', 'Enterprise Governance', 'One governed agent network for the whole company.'),
    ('office-wars-operation-octo-control', 'Operation Octo Control', 'The final level: every agent found, governed and traced.'),
]


# Videos (octoloom#396): every video lives in octoloom-videos (tut/ tutorials, feat/ feature videos), listed in remote_videos.json;
# docs-src/videos is only a fallback for a video not published there yet (<name>.mp4 + <name>.png poster).
VIDS = os.path.join(HERE, 'videos')
VIDEO_TITLES = {
    'starter': ('Why does your organization need Agent Fabric + Octoloom?', 'Agentforce, Copilot Studio and LangChain agents plus FastMCP servers, found by the Agent Scanners and orchestrated in one network.'),
    'docsite': ('A tour of this site', 'Templates, tutorials, the Video Gallery, Quick Starts and Before you start: what is here and how to run a workshop or hackathon with it.'),
    'pitch': ('Octoloom in 3 minutes', 'Design-first agent orchestration: the whole tool in one tour.'),
    'promo-60': ('Octoloom short: the 1-minute cut', 'Vertical short: from the pain to a governed network with a router, deployed, chatted with and traced in the Agent Network Tracer.'),
    'promo-120': ('Octoloom short: the 2-minute cut', 'Vertical short: templates, Exchange, policies, governance, run locally, chat, Tracer, Share, the coverage map and Explain.'),
    'promo-180': ('Octoloom short: the 3-minute cut', 'Vertical short: the full tour, from onboarding and flow patterns to problems and fixes, local Tracer and Setup & Connect.'),
    'governance': ('Governance', 'Rulesets, findings, Fix and Fix all, the report and the canvas marks.'),
    'chat-traces-tracer': ('Chat, traces and the Agent Network Tracer', 'Talk to a broker, read every span, follow a task through the network.'),
    'exploratory': ('Exploratory sessions', 'Share a broker with testers through A²D, collect ratings and comments, continue in the chat.'),
    'coverage-map': ('Coverage map', 'Policy, authentication and governance coverage of every network on this machine.'),
    'explain': ('The Explain button', 'Ask Octoloom what any button, card or field does, without leaving the view.'),
    'sidebar': ('The side bar', 'Setup & Connect, Projects & Deploy and the Asset Palette.'),
    'prob-vs-det': ('Probabilistic vs Deterministic networks', 'What each style does and when to use which.'),
    'exchange': ('Load from Exchange', 'Open an agent network from Exchange; when it is deployed, the chat is ready.'),
    'templates': ('Templates', 'Use cases, technical use cases and fully mocked templates: create, run locally, deploy and chat.'),
    # feature videos (octoloom#470)
    'feat-no-code-values': ('Values from earlier steps, no code', 'Insert value, pills with the last run values, the When condition builder and the and / or hint.'),
    'feat-broker-data-flow': ('Data flow and Traceability', 'Dotted lines from the step that produces a value to every step that uses it, and both directions for one step.'),
    'feat-network-dropdowns': ('Network canvas dropdowns', 'The inspector pickers as the same menus as the broker flow editor.'),
    'feat-chat-live-network': ('Live network and Replay', 'Watch which agent, tool and model runs while the broker answers, then play the last interaction again.'),
    'feat-tracer-data-flow': ('Data flow in the Tracer and the chat', 'The values one task carried on the Tracer graph, and which agent, tool or model got which value.'),
    'feat-tracer-request-response': ('Request and response of every call', 'Pick a call in the chat sequence to see what it sent and what came back: LLM calls at DEBUG, tool calls stored by the broker, and calls logged by the gateway.'),
    'feat-llm-jwt-bearer': ('OAuth 2.0 JWT bearer for LLMs', 'A version 2 LLM connection that signs a JWT with your key and trades it for an access token: Signing key, Issuer, Mode and the optional claims.'),
    # Model Router videos (octoloom#519)
    'feat-model-router-intro': ('Model Routers: an introduction', 'One OpenAI-, Anthropic- or Gemini-compatible endpoint on your gateway: callers ask for a name, the router picks the model, guards it and sends it to a provider.'),
    'feat-model-router-design': ('Design a Model Router', 'From New Project to the seven stages: models, access, classifiers, model rules, guardrails, routes and a second provider, and Walk a request.'),
    'feat-model-router-run-local': ('Run a Model Router locally', 'Build the router and run it on this machine with Docker, then check it answers.'),
    'feat-model-router-chat-local': ('Chat with a local Model Router', 'Send prompts to the locally running router and see which model and provider answered each one.'),
    'feat-model-router-deploy': ('Deploy a Model Router', 'Publish the router to Exchange and deploy it to your Omni Gateway.'),
    'feat-model-router-chat-platform': ('Chat with a deployed Model Router', 'Talk to the router on the platform, open the request and response of each call and compare the models it picked.'),
}
# feature page slug -> the videos shown on it
FEATURE_VIDEOS = {
    'governance-rulesets-for-brokers-agents-and-mcp-servers': ['governance'],
    'broker-chat': ['chat-traces-tracer', 'feat-chat-live-network', 'feat-tracer-data-flow', 'feat-tracer-request-response', 'exploratory'],
    'agent-network-tracer': ['chat-traces-tracer', 'feat-tracer-data-flow'],
    'coverage-map': ['coverage-map'],
    'explain-anything': ['explain'],
    'setup-connect': ['sidebar'],
    'projects-deploy': ['sidebar'],
    'asset-palette-agent-fabric-and-a2d': ['sidebar'],
    'network-canvas-agent-network-yaml': ['prob-vs-det', 'feat-network-dropdowns'],
    'broker-flow-editor-brokers-agent': ['prob-vs-det', 'feat-no-code-values', 'feat-broker-data-flow'],
    'agent-network-from-exchange': ['exchange'],
    'new-project-from-templates': ['templates'],
    'llm-authentication-api-key-or-oauth-2-0-jwt': ['feat-llm-jwt-bearer'],
    'model-routers': ['feat-model-router-intro', 'feat-model-router-design', 'feat-model-router-run-local', 'feat-model-router-chat-local', 'feat-model-router-deploy', 'feat-model-router-chat-platform'],
}


# Tutorial videos are hosted in their own repo (A2D-Agentic-Asset-Designer/octoloom-videos, its own GitHub Pages site),
# so the docs site stays far below the 1 GB Pages limit. remote_videos.json lists them: {name: {"dur": seconds, "mb": size}}.
REMOTE_BASE = 'https://a2d-agentic-asset-designer.github.io/octoloom-videos/tut/'
try: REMOTE = json.load(open(os.path.join(HERE, 'remote_videos.json'))).get('videos', {})
except FileNotFoundError: REMOTE = {}


def has_video(name): return name in REMOTE or os.path.exists(os.path.join(VIDS, name + '.mp4'))


def vsrc(name, up, ext):
    """URL of a video file (ext 'mp4' / 'png'): its videos repo for remote ones (each entry may name its own
    'base', so the videos can spread over octoloom-videos, octoloom-videos-2, ... when one Pages site is full),
    else the docs site's assets."""
    if name in REMOTE:
        r = REMOTE[name]; base = r.get('base', REMOTE_BASE)
        if r.get('dir') and r['dir'] != 'tut': base = base.rstrip('/').rsplit('/', 1)[0] + '/' + r['dir'] + '/'   # feature videos: feat/
        return f"{base}{name}.{ext}"
    return f'{up}assets/videos/{name}.{ext}'


def video(name, up, label):
    # raw HTML is not rewritten by mkdocs: up is relative to the served page (<page>/index.html)
    return (f'<video controls playsinline preload="none" poster="{vsrc(name, up, 'png')}" src="{vsrc(name, up, 'mp4')}" '
            f'aria-label="{label}" style="width:100%;border-radius:8px"></video>')


# Video Gallery (octoloom#396): one card per video (thumbnail, duration, tags), a player overlay (gallery.js),
# the whole gallery on the root page and filtered subsets on the module / tutorial / template pages.
VIDEO_MODULES = [('start', 'Start', ['templates', 'exchange']), ('design', 'Design', ['prob-vs-det', 'feat-no-code-values', 'feat-broker-data-flow', 'feat-network-dropdowns', 'feat-llm-jwt-bearer']),
                 ('govern', 'Govern', ['governance', 'coverage-map']), ('deploy', 'Deploy and run', ['sidebar']),
                 ('chat', 'Chat and observe', ['chat-traces-tracer', 'feat-chat-live-network', 'feat-tracer-data-flow', 'feat-tracer-request-response', 'exploratory']), ('routers', 'Model Routers', ['feat-model-router-intro', 'feat-model-router-design', 'feat-model-router-run-local', 'feat-model-router-chat-local', 'feat-model-router-deploy', 'feat-model-router-chat-platform']), ('help', 'Help', ['explain'])]
TPL_KINDS = [('use-cases', 'Use cases', lambda t: t['category'] == 'usecase' and not t.get('mocked')),
             ('technical', 'Technical use cases', lambda t: t['category'] == 'technical'),
             ('fully-mocked', 'Fully mocked', lambda t: bool(t.get('mocked')))]


def vdur(name):
    if name in REMOTE:
        d = REMOTE[name].get('dur') or 0
        return f'{int(d // 60)}:{int(d % 60):02d}' if d else ''
    try:
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                  os.path.join(VIDS, name + '.mp4')], capture_output=True, text=True).stdout)
        return f'{int(d // 60)}:{int(d % 60):02d}'
    except Exception:
        return ''


def gallery_items():
    """Every video with its groups: product, module:<id>, tutorial:<v1|v2>, template:<kind>."""
    items = []
    if has_video('starter'):
        items.append(dict(name='starter', title=VIDEO_TITLES['starter'][0], text=VIDEO_TITLES['starter'][1], tags=['Product tour'], groups=['product'], links=[]))
    if has_video('docsite'):
        items.append(dict(name='docsite', title=VIDEO_TITLES['docsite'][0], text=VIDEO_TITLES['docsite'][1], tags=['Product tour'], groups=['product'], links=[]))
    if has_video('pitch'):
        items.append(dict(name='pitch', title=VIDEO_TITLES['pitch'][0], text=VIDEO_TITLES['pitch'][1], tags=['Product tour'], groups=['product'], links=[]))
    for pv in ('promo-60', 'promo-120', 'promo-180'):
        if has_video(pv):
            items.append(dict(name=pv, title=VIDEO_TITLES[pv][0], text=VIDEO_TITLES[pv][1], tags=['Product tour'], groups=['product'], links=[]))
    # What's New (octoloom#433): one narrated video per release, newest first, in Product tour and What's New
    wn = sorted((n for n in REMOTE if n.startswith('whats-new-')), key=lambda n: changelog_page.vt(n[len('whats-new-'):]), reverse=True)
    for n in wn:
        v = n[len('whats-new-'):]
        items.append(dict(name=n, title=f"What's New in {v}", text=f'The new and changed features of Octoloom {v}, shown live in the UI.',
                          tags=['Product tour', "What's New"], groups=['product', 'whatsnew'], links=[('Version history', 'version.md')]))
    for n, t, d in OFFICE_WARS:
        if has_video(n):
            items.append(dict(name=n, title=f'Office Wars: {t}', text=d, tags=['Office Wars'], groups=['officewars'], links=[]))
    for mid, mt, names in VIDEO_MODULES:
        for n in names:
            if not has_video(n): continue
            pages = [s_ for s_, v in FEATURE_VIDEOS.items() if n in v]
            items.append(dict(name=n, title=VIDEO_TITLES[n][0], text=VIDEO_TITLES[n][1], tags=[mt], groups=['module:' + mid],
                              links=[((F.get(s_) or {}).get('nav') or s_, f'features/{s_}.md') for s_ in pages[:2]]))
    for t in INDEX:
        n = 'tut-' + t['id']
        if not has_video(n) or not os.path.exists(os.path.join(TUTS, t['id'], 'README.md')): continue
        kind = next(k for k, _, f in TPL_KINDS if f(t))
        style = 'Probabilistic' if t['version'] == 'v1' else 'Deterministic'
        items.append(dict(name=n, title=t['title'], text='Build it from scratch, step by step, then deploy and chat.',
                          tags=[style, dict((k, l) for k, l, _ in TPL_KINDS)[kind]], groups=['tutorial:' + t['version'], 'template:' + kind],
                          links=[('Tutorial', f'tutorials/{t["id"]}.md'), ('Template', f'catalog/{t["id"]}.md')]))
    return items


def gallery_html(items, rel, search=False):
    """The card grid for the page at docs/<rel> (raw HTML, so paths are relative to the served page)."""
    depth = rel.count('/') + (0 if rel.endswith('index.md') else 1)
    up = '../' * depth
    md_up = '../' * rel.count('/')
    out = []
    if search:
        out += ['<div class="ol-vg-bar" markdown="0"><input type="search" class="ol-vg-search" placeholder="Search videos" aria-label="Search videos">'
                '<span class="ol-vg-chips" role="group" aria-label="Filter"></span><span class="ol-vg-count" aria-live="polite"></span></div>', '']
    out.append('<div class="ol-vg" markdown="0">')
    for it in items:
        n = it['name']; d = vdur(n)
        links = ''.join(f'<a href="{up}{html.escape(re.sub(r"(index)?\.md$", "", h))}">{html.escape(l)}</a>' for l, h in it['links'])
        tags = ''.join(f'<span class="ol-vg-tag">{html.escape(x)}</span>' for x in it['tags'])
        out.append(f'<figure class="ol-vg-item" data-tags="{html.escape("|".join(it["tags"]))}" data-q="{html.escape((it["title"] + " " + it["text"] + " " + " ".join(it["tags"])).lower())}">'
                   f'<a class="ol-vg-card" href="{vsrc(n, up, 'mp4')}" data-poster="{vsrc(n, up, 'png')}" data-title="{html.escape(it["title"])}">'
                   f'<img src="{vsrc(n, up, 'png')}" alt="" loading="lazy"><span class="ol-vg-play" aria-hidden="true"></span>'
                   + (f'<span class="ol-vg-dur">{d}</span>' if d else '') +
                   f'</a><figcaption><b>{html.escape(it["title"])}</b><span class="ol-vg-text">{html.escape(it["text"])}</span>'
                   f'<span class="ol-vg-tags">{tags}</span>' + (f'<span class="ol-vg-links">{links}</span>' if links else '') + '</figcaption></figure>')
    out.append('</div>')
    return '\n'.join(out)


def gpage(rel, pill, title, lede, items, search=False, groups=None):
    first = (items or [None])[0] if not groups else next((gi[0] for _, gi in groups if gi), None)
    fm = []
    if first:   # link preview (octoloom#514): the page's first video poster and its lede
        img = vsrc(first['name'], PUBLIC, 'png')   # remote: its videos repo; local: PUBLIC + assets/videos/
        fm = ['---', f'image: "{img}"', 'description: "' + re.sub(r'<[^>]+>', '', lede).replace('"', "'") + '"', '---', '']
    md = fm + [f'<span class="ol-pill">{pill}</span>', '', f'# {title}', '', f'<p class="lede">{lede}</p>', '']
    if groups:
        for gt, gi in groups:
            if gi: md += [f'## {gt}', '', gallery_html(gi, rel, search=False), '']
    else:
        md += [gallery_html(items, rel, search), '']
    write(rel, '\n'.join(md))
    return rel


def video_gallery():
    """The Video Gallery nav section, plus the video pages of the Tutorials and Templates sections."""
    items = gallery_items()
    if not items: return None, None, None
    sel = lambda g: [i for i in items if any(x == g or x.startswith(g + ':') for x in i['groups'])]
    nav = [('All videos', gpage('video-gallery/index.md', 'Video Gallery', 'Video Gallery',
            '<strong>Every Octoloom video in one place.</strong> Short feature videos, three to five minutes each, and one walkthrough per tutorial. '
            'Click a card to play it; search or pick a filter to narrow the list.', items, search=True))]
    if sel('product'):
        nav.append(('Product tour', gpage('video-gallery/product-tour.md', 'Video Gallery', 'Product tour', 'Octoloom in one tour.', sel('product'))))
    if sel('whatsnew'):
        nav.append(("What's New", gpage('video-gallery/whats-new.md', 'Video Gallery', "What's New", 'One narrated video per release: its new and changed features, shown live in Octoloom. Newest first.', sel('whatsnew'))))
    if sel('officewars'):
        nav.append(('Office Wars', gpage('video-gallery/office-wars.md', 'Video Gallery', 'Office Wars',
                    '<strong>Shadow AI has taken over the office.</strong> A series of 35-second shorts: the Octoloom squad finds the hidden agents, '
                    'registers them and brings them under Agent Fabric governance. Start with the trailer.', sel('officewars'))))
    mods = []
    for mid, mt, _ in VIDEO_MODULES:
        if sel('module:' + mid):
            mods.append((mt, gpage(f'video-gallery/module-{mid}.md', 'Video Gallery · Modules', mt, f'The videos of the <strong>{mt}</strong> module.', sel('module:' + mid))))
    if mods:
        nav.append(('Modules', [('All modules', gpage('video-gallery/modules.md', 'Video Gallery', 'Modules', 'Every feature video, by module.', sel('module'),
                                                      groups=[(mt, sel('module:' + mid)) for mid, mt, _ in VIDEO_MODULES]))] + mods))
    tg = [('Probabilistic', 'v1'), ('Deterministic', 'v2')]
    if sel('tutorial'):
        nav.append(('Tutorials', [('All tutorial videos', gpage('video-gallery/tutorials.md', 'Video Gallery', 'Tutorial videos',
                                   'One walkthrough per tutorial: build the network from scratch, then deploy and chat.', sel('tutorial'), groups=[(l, sel('tutorial:' + v)) for l, v in tg]))]
                    + [(l, gpage(f'video-gallery/tutorials-{v}.md', 'Video Gallery · Tutorials', f'{l} tutorial videos', f'The walkthroughs of the {l.lower()} tutorials.', sel('tutorial:' + v))) for l, v in tg if sel('tutorial:' + v)]))
        nav.append(('Templates', [('All template videos', gpage('video-gallery/templates.md', 'Video Gallery', 'Template videos',
                                   'Every template, built from scratch on video, by kind.', sel('template'), groups=[(l, sel('template:' + k)) for k, l, _ in TPL_KINDS]))]
                    + [(l, gpage(f'video-gallery/templates-{k}.md', 'Video Gallery · Templates', l, f'The videos of the <strong>{l.lower()}</strong> templates.', sel('template:' + k))) for k, l, _ in TPL_KINDS if sel('template:' + k)]))
    # Agent Networks > <style> > Templates / Tutorials > ... videos (octoloom#419)
    tut, tpl = {}, {}
    for l, v in tg:
        vi = sel('tutorial:' + v)
        if not vi: continue
        tut[v] = gpage(f'networks/{v}/tutorial-videos.md', f'Agent Networks · {l}', f'{l} tutorial videos',
                       f'Every {l.lower()} tutorial on video: build it from scratch, then deploy and chat.', vi)
        tpl[v] = gpage(f'networks/{v}/template-videos.md', f'Agent Networks · {l}', f'{l} template videos',
                       f'Every {l.lower()} template on video, by kind.', vi,
                       groups=[(kl, [i for i in sel('template:' + k) if i in vi]) for k, kl, _ in TPL_KINDS])
    return nav, tut, tpl


def controls_table(shot, E_titles=None):
    ctl = SHOTS.get(shot, {}).get('controls') or []
    if not ctl: return ''
    rows = ['| # | Control | What it does |', '|---|---|---|']
    for c in ctl:
        t, txt = c['title'] or '', c['text'] or ''
        pre = t.split(':')[0].split('(')[0].strip() if ':' in t else ''
        name = pre if pre and len(pre) <= 40 else (txt if txt and len(txt) <= 32 else (t.split('(')[0].strip()[:40] or txt))
        name = re.sub(r'\d+\s*·\s*\d+\s*nets?$', '', name).strip()
        what = t if t and t != name else ''
        m = re.match(r'^(.*?[a-z…])([A-Z][a-z].*)$', name)
        if m and ' ' in name and not what: name, what = m.group(1), m.group(2)
        if not what: what = CTL_DESC.get(name, '')
        what = what.replace('|', '/').replace('\n', ' ')
        rows.append(f'| <span class="ol-n">{c["n"]}</span> | **{name.replace("|", "/")}** | {what} |')
    return '\n'.join(rows)


def indent(block, n=4):
    """A block inside a list item (so the screenshot belongs to that step)."""
    return '\n'.join((' ' * n + l) if l else l for l in block.split('\n'))


def annotated(shot, up, caption):
    if not SHOTS.get(shot, {}).get('controls'): return img(shot, up, caption)
    return img(f'{shot}-annot', up, caption) + '\n\n' + controls_table(shot)


def explain():
    out = '/tmp/octoloom-docs-guides.cjs'
    subprocess.run(['npx', 'esbuild', 'src/model/guides.ts', '--bundle', '--format=cjs', '--platform=node',
                    '--outfile=' + out, '--log-level=error'], cwd=REPO, check=True)
    js = subprocess.run(['node', '-e', f'const g=require({json.dumps(out)});process.stdout.write(JSON.stringify({{E:g.EXPLAIN,G:g.GUIDES}}))'],
                        check=True, capture_output=True, text=True).stdout
    return json.loads(js)


def clean(s):
    # The reply / project icon that opens the Agent Network Tracer is named by what it opens.
    s = re.sub(r'\*\*[A-Z]{3}\*\* (icon|button)', r'**Tracer** \1', s)
    s = re.sub(r'\bThe \*\*[A-Z]{3}\*\* icon', 'The **Tracer** icon', s)
    s = re.sub(r'\b' + 'A' + 'NT' + r' (icon|button)\b', r'Tracer \1', s)
    # The octoloom source repo is private: no page links to it (octoloom#389). Drop "Decision record" pointers,
    # keep the text of any other link, and fail if a link survives (octoloom-assets, public, is fine).
    priv = r'https://github\.com/A2D-Agentic-Asset-Designer/octoloom(?![-\w])[^)\s]*'
    s = re.sub(r' ?(Decision record:|The decision is recorded in) \[[^\]]*\]\(' + priv + r'\)\.', '', s)
    s = re.sub(r'\[([^\]]*)\]\(' + priv + r'\)', r'\1', s)
    if re.search(priv, s):
        raise SystemExit('docs: link to the private octoloom repo left in a page')
    return s


def write(rel, text):
    p = os.path.join(DOCS, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(clean(text).rstrip() + '\n')


def sections(text, level):
    """Split markdown by headings of one level: [(title, body)]."""
    out, cur, buf = [], None, []
    h = '#' * level + ' '
    for line in text.splitlines():
        if line.startswith(h) and not line.startswith(h + '#'):
            if cur is not None: out.append((cur, '\n'.join(buf).strip()))
            cur, buf = line[len(h):].strip(), []
        elif cur is not None:
            buf.append(line)
    if cur is not None: out.append((cur, '\n'.join(buf).strip()))
    return out


def readme_section(title):
    for t, b in sections(README, 2):
        if re.sub(r'<[^>]+>', '', t).strip() == title: return b
    raise SystemExit(f'README section missing: {title}')


def slug(t):
    t = re.sub(r'`|\(|\)|:|&|²', lambda m: '2' if m.group(0) == '²' else '', t.lower())
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def site_links(md, here):
    """Point links into this repo at the site pages. `here` is the page folder relative to docs/."""
    up = '../' * here.count('/') if here else ''
    def rep(m):
        url = m.group(1)
        mm = re.match(re.escape(BLOB) + r'/tutorials/(README\.md|getting-started\.md|([\w-]+)/README\.md)$', url)
        if mm:
            if mm.group(1) == 'README.md': return f']({up}tutorials/index.md)'
            if mm.group(1) == 'getting-started.md': return f']({up}getting-started.md)'
            return f']({up}tutorials/{mm.group(2)}.md)'
        return m.group(0)
    md = re.sub(r'\]\(https://octoloom\.a2d-ai\.com/start/(?:([\w-]+)/)?\)', lambda m: f']({up}start/{m.group(1) or "index"}.md)', md)
    return re.sub(r'\]\((https://github\.com/[^)\s]+)\)', rep, md)


# ---------------------------------------------------------------- pages

FEATURE_EXPLAIN = {
    'welcome-page': ['welcome', 'welcomeTutorials', 'octoloomVersion'],
    'coverage-map': ['coverage', 'coverageKpis', 'coverageOrigins', 'coverageTable', 'coverageDetail'],
    'new-project-from-templates': ['newProject'],
    'agent-network-from-exchange': ['exchangeImport'],
    'network-canvas-agent-network-yaml': ['networkCanvas', 'broker', 'agent', 'mcp', 'llm', 'connection', 'inspector', 'canvasTools', 'problems'],
    'broker-llm-provider': ['llm'],
    'llm-authentication-api-key-or-oauth-2-0-jwt': ['llm', 'connection'],
    'policies-and-p4a': ['policy'],
    'broker-flow-editor-brokers-agent': ['flowCanvas', 'trigger', 'generator', 'router', 'subagent', 'orchestrator', 'executor', 'echo', 'flowOutline', 'patterns', 'dataFlow'],
    'code-view-yaml-agentscript-json': ['codeView', 'tbVisualCode'],
    'asset-editor-exchange-json': ['exchangeEditor', 'tbExchangeJson'],
    'asset-palette-agent-fabric-and-a2d': ['palette', 'llmFromExchange'],
    'projects-deploy': ['projects', 'pjBuild', 'pjPublish', 'pjRunLocal', 'pjSetupGateways', 'pjUndeploy', 'pjUnpublish', 'pjRemove', 'validate', 'preDeploy', 'deployForm'],
    'setup-connect': ['setupConnect'],
    'governance-rulesets-for-brokers-agents-and-mcp-servers': ['governance', 'ruleset', 'governanceReport'],
    'minimize-to-icons': ['minimize'],
    'explain-anything': ['explainAnything'],
    'broker-chat': ['chat', 'chatNetwork', 'chatTrace', 'chatAuth', 'chatPortal', 'errorDetail'],
    'agent-network-tracer': ['tracer', 'tracerDataFlow'],
    'model-routers': ['modelRouter', 'routerStages', 'routerToolbox', 'routerModel', 'routerCallers', 'routerAccess', 'routerClassify', 'routerClassifyPredicates', 'routerClassifyChoice', 'routerPick', 'routerGuard', 'routerRoute', 'routerProvider', 'routerWalk', 'routerYaml', 'routerChat', 'routerViewer', 'routerSequence', 'routerTokens', 'routerMonitoring'],
}

GROUPS = [
    ('flow-nodes', 'Broker flow nodes', 'The steps of an AgentScript flow (`brokers/*.agent`), as cards on the broker canvas.',
     ['trigger', 'generator', 'router', 'subagent', 'orchestrator', 'executor', 'echo']),
    ('network-components', 'Network components', 'The cards of the network canvas (`agent-network.yaml`).',
     ['broker', 'agent', 'mcp', 'llm', 'connection', 'connectionsRow', 'policy']),
    ('canvases-editors', 'Canvases and editors', 'The editors, the canvas tools and the panels around them.',
     ['networkCanvas', 'flowCanvas', 'inspector', 'dataFlow', 'canvasTools', 'flowOutline', 'problems', 'codeView', 'exchangeEditor', 'minimize', 'patterns', 'toolbar']),
    ('toolbar-buttons', 'Toolbar buttons', 'The buttons at the top of every Octoloom editor.',
     [k for k in ['tbVisualCode', 'tbExplorer', 'tbOpenNetwork', 'tbNetworkSettings', 'tbPreview', 'tbNewVersion', 'tbCommitVersion', 'tbBumpPatch', 'tbExchangeJson', 'tbBuildDeploy', 'tbSave']]),
    ('projects-deploy', 'Projects & Deploy buttons', 'The project card in the side bar: build, validate, publish, deploy, run locally.',
     ['projects', 'validate', 'pjBuild', 'pjPublish', 'pjRunLocal', 'pjSetupGateways', 'pjUndeploy', 'pjUnpublish', 'pjRemove', 'preDeploy', 'deployForm']),
    ('side-bar-home', 'Side bar, Home and New project', 'Setup & Connect, the Asset Palette, Home, the Coverage map and the New Project dialog.',
     ['setupConnect', 'toolVersions', 'palette', 'llmFromExchange', 'welcome', 'welcomeTutorials', 'octoloomVersion', 'coverage', 'coverageKpis', 'coverageOrigins', 'coverageTable', 'coverageDetail', 'newProject', 'exchangeImport']),
    ('chat-tracer', 'Chat, Share and Tracer', 'Talk to a deployed broker, share it and see what it did.',
     ['chat', 'chatNetwork', 'chatTrace', 'chatAuth', 'chatPortal', 'errorDetail', 'tracer', 'tracerDataFlow']),
    ('model-routers', 'Model Routers', 'One LLM endpoint on your gateway: the router card, the seven stages of the Model Router view, Walk a request and the router chat.',
     ['modelRouter', 'routerStages', 'routerToolbox', 'routerModel', 'routerCallers', 'routerAccess', 'routerClassify', 'routerClassifyPredicates', 'routerClassifyChoice', 'routerPick', 'routerGuard', 'routerRoute', 'routerProvider', 'routerWalk', 'routerYaml', 'routerChat', 'routerViewer', 'routerSequence', 'routerTokens', 'routerMonitoring']),
    ('governance', 'Governance', 'Local compliance checks with rulesets.', ['governance', 'ruleset', 'governanceReport']),
    ('help', 'Help', 'The floating Explain button, the guided tours and Send feedback.', ['explainAnything', 'feedback']),
]


def card(e, level='###', up='../', key=None, shot=False):
    out = [f'{level} {e["title"]}', '']
    pic = CARD_IMG.get(key) if key else None
    full = cap = None
    if shot and key and not pic:
        full = KEY_SHOT.get(key)
        if not full and key in CARD_SHOT: full, cap = CARD_SHOT[key]
    if pic and os.path.exists(os.path.join(UI, f'{pic}-light.webp')):
        out += ['<div class="grid" markdown>', '', img(pic, up, None), '', f'{e["what"]}\n\n**When to use it:** {e["when"]}', '', '</div>', '']
    else:
        out += [e['what'], '', f'**When to use it:** {e["when"]}', '']
        # A whole view is too wide to sit beside the text: it goes right under it (#349).
        if full and os.path.exists(os.path.join(UI, f'{full}-light.webp')):
            out += [img(full, up, cap or SHOT_CAP.get(full, e['title'])), '']
    if e.get('examples'):
        out += ['**Examples and details:**', ''] + [f'- {x}' for x in e['examples']] + ['']
    if e.get('snippet'):
        lang = 'yaml' if re.match(r'^\s*[\w-]+:\s', e['snippet']) and 'transition to' not in e['snippet'] and '->' not in e['snippet'] else 'text'
        out += ['??? note "In the file"', '', f'    ```{lang}'] + ['    ' + l for l in e['snippet'].splitlines()] + ['    ```', '']
    return '\n'.join(out)


def home(version):
    hl = readme_section('Highlights')
    rows = [l for l in hl.splitlines() if l.startswith('| **')]
    cards = []
    for r in rows:
        m = re.match(r'\| \*\*(.+?)\*\* \| (.+) \|$', r)
        if m: cards.append(f'-   **{m.group(1)}**\n\n    ---\n\n    {m.group(2)}')
    mk = MK
    n_v1 = sum(1 for t in INDEX if t['version'] == 'v1'); n_v2 = len(INDEX) - n_v1
    def tile(slug_, title, shot, text):
        return (f'-   **[{title}](features/{slug_}.md)**\n\n    ![{title}](assets/ui/{shot}-light.webp){{ loading=lazy }}\n\n    {text}\n')
    tour = [
        ('new-project-from-templates', 'Start from a template', 'new-project', f'{len(INDEX)} ready-to-run networks, every upstream mocked.'),
        ('network-canvas-agent-network-yaml', 'Design on the canvas', 'network-v2', 'Brokers, agents, MCP servers and LLMs as cards; the YAML stays in sync.'),
        ('broker-flow-editor-brokers-agent', 'Write broker flows', 'agent-flow', 'AgentScript flows: steps, branches, replies and live progress.'),
        ('governance-rulesets-for-brokers-agents-and-mcp-servers', 'Govern locally', 'governance', 'Rulesets from Agent Fabric, P4A and your org, with Fix all.'),
        ('projects-deploy', 'Build, publish, deploy', 'projects-deploy', 'Validate, build, publish to Exchange and deploy to your gateways.'),
        ('broker-chat', 'Chat and trace', 'chat-progress', 'Talk to the broker over A2A and see every call it made.'),
        ('agent-network-tracer', 'Agent Network Tracer', 'tracer', 'The path each task took through the flow, from the logs.'),
        ('coverage-map', 'Coverage map', 'coverage-map', 'Policy, auth and governance coverage of every network.'),
        ('setup-connect', 'Setup & Connect', 'setup-connect', 'Connections, CLI tools and theme in one place.'),
    ]
    def starter_card():
        t, d = VIDEO_TITLES['starter']; du = vdur('starter')
        return (f'<div class="ol-hero-video" markdown="0"><a class="ol-vg-card" href="{vsrc("starter", "", "mp4")}" data-poster="{vsrc("starter", "", "png")}" '
                f'data-title="{html.escape(t)}" aria-label="Play: {html.escape(t)}"><img src="{vsrc("starter", "", "png")}" alt="">'
                f'<span class="ol-vg-play" aria-hidden="true"></span>' + (f'<span class="ol-vg-dur">{du}</span>' if du else '') +
                f'</a><div class="ol-hero-video-text"><h2 class="ol-starter">{html.escape(t)}</h2><p>{html.escape(d)}</p>'
                f'<p><a href="video-gallery/">More in the Video Gallery</a> · <a href="video-gallery/office-wars/">Office Wars</a></p></div></div>\n\n')
    starter_block = starter_card() if has_video('starter') else ''
    return f'''---
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

![Loomi, the Octoloom octopus](assets/loomi.png){{ .hero-logo }}

<span class="ol-pill">VS Code extension for Agent Fabric</span>

# Octoloom for Agent Fabric

<p class="lede"><strong>Design, govern, deploy and observe agent networks, visually, in VS Code.</strong>
Octoloom turns <code>agent-network.yaml</code> and AgentScript <code>.agent</code> flows into canvases, checks them with governance rulesets on your machine,
deploys them with the Anypoint CLI and lets you chat with the deployed broker and trace every call. Meet Loomi, the octopus who weaves your agents together.</p>

<div class="ol-stats">
<a class="ol-stat" href="{MARKET}"><b class="ol-installs" data-fallback="{mk['installs']:,}">{mk['installs']:,}</b><span>Marketplace installs</span></a>
<a class="ol-stat" href="{MARKET}&ssr=false#review-details"><b><span class="ol-rating">{mk['rating']:.1f}</span> ★</b><span><span class="ol-ratings">{mk['ratings']}</span> ratings</span></a>
<div class="ol-stat"><b class="ol-version">{mk['version']}</b><span>Latest version</span></div>
<a class="ol-stat" href="networks/"><b>{len(INDEX)}</b><span>Templates ({n_v1} v1 · {n_v2} v2)</span></a>
<a class="ol-stat" href="networks/"><b>{len(INDEX)}</b><span>Tutorials</span></a>
</div>

[Install from the Marketplace]({MARKET}){{ .md-button .md-button--primary }}
[Getting started](getting-started.md){{ .md-button }}
[Features](features/index.md){{ .md-button }}
[Agent Networks](networks/index.md){{ .md-button }}

{starter_block}</div>

![The deterministic network canvas with the inspector](assets/ui/network-v2-light.webp#only-light)
![The deterministic network canvas with the inspector](assets/ui/network-v2-dark.webp#only-dark)

## Tour of Octoloom

<div class="grid cards" markdown>

{chr(10).join(tile(*t) for t in tour)}
</div>

## Where to start

<div class="grid cards" markdown>

-   :material-microsoft-visual-studio-code: **[Install from the VS Code Marketplace]({MARKET})**

    ---

    Search **Octoloom** in the Extensions view, or open the Marketplace page. Version {mk['version']}, {mk['installs']:,} installs.

-   :material-rocket-launch: **[Getting started](getting-started.md)**

    ---

    A 20-minute tour: install, connect, create a project from a template, deploy and chat.

-   :material-sitemap: **[Agent Networks](networks/index.md)**

    ---

    Probabilistic and Deterministic: templates, tutorials, tips and troubleshooting for each.

-   :material-school: **Tutorials: [Probabilistic](networks/v1/tutorials.md) · [Deterministic](networks/v2/tutorials.md)**

    ---

    One per template, each with three paths: *Just use it*, *Learn step by step* and *Build it from scratch*.

-   :material-view-grid: **Templates: [Probabilistic](networks/v1/templates.md) · [Deterministic](networks/v2/templates.md)**

    ---

    Ready-to-run agent networks: use cases, governed, secured, fully mocked and Informatica IDMC.

-   :material-movie-open: **[Office Wars](video-gallery/office-wars.md)**

    ---

    Shadow AI has taken over the office: a series of 35-second shorts on finding, registering and governing your agents.

-   :material-lifebuoy: **Help: [Tips](networks/v2/tips.md) · [Troubleshooting](networks/v2/troubleshooting.md)**

    ---

    Good practices with Octoloom, and every error we met with what it means and how to solve it.

-   :material-gesture-tap-button: **[UI reference](reference/index.md)**

    ---

    Every button, card, canvas and panel on a screenshot, with what it does. The same texts as the in-app **Explain** button.

-   :material-robot: **[Skills for your AI assistant](skills/index.md)**

    ---

    Skills that teach Claude Code, Cursor and others to build agent networks the way the templates are built.

</div>

## Highlights

<div class="grid cards" markdown>

{chr(10).join(cards)}

</div>
'''


def features(E):
    tour = dict((slug(t), (t, b)) for t, b in sections(readme_section('Feature tour'), 3))
    nav = []
    idx = ['<span class="ol-pill">Using Octoloom</span>', '', '# Features', '',
           '<p class="lede"><strong>Every view of Octoloom, with screenshots.</strong> Each page says what the view is for, why you use it, '
           'where to find it and how to use it step by step. Every numbered control is explained under its screenshot.</p>', '']
    for sec, slugs in SECTIONS:
        idx += [f'## {sec}', '', '<div class="grid cards" markdown>', '']
        sub = []
        for s_ in slugs:
            if s_ not in tour: continue
            title, body = tour[s_]; m = F.get(s_, {})
            shots = m.get('shots') or []
            first = shots[0][0] if shots else None
            md = [f'<span class="ol-pill">{sec}</span>', '', f'# {m.get("nav") or title}', '']
            if m.get('what'): md += [f'<p class="lede"><strong>{m["what"]}</strong> {m.get("why", "")}</p>', '']
            if m.get('where'): md += [f'!!! info "Where to find it"', f'    {m["where"]}', '']
            for v_ in FEATURE_VIDEOS.get(s_, []):
                if has_video(v_): md += [f'!!! example "Watch: {VIDEO_TITLES[v_][0]}"', f'    {VIDEO_TITLES[v_][1]}', '', indent(video(v_, "../../", VIDEO_TITLES[v_][0])), '']
            if first: md += [annotated(first, '../', shots[0][1]) if SHOTS.get(first, {}).get('controls') else img(first, '../', shots[0][1]), '']
            # Every other screenshot sits next to the step it shows, never in a section of its own (#347).
            how = m.get('how') or []
            at = {}
            for sh, cap in shots[1:]:
                st = SHOT_STEP.get(sh, 0)
                at.setdefault(st if 0 <= st <= len(how) else 0, []).append((sh, cap))
            for sh, cap in at.get(0, []): md += [img(sh, '../', cap), '']
            if how:
                md += ['## How to use it', '']
                for i, x in enumerate(how, 1):
                    md += [f'{i}. {x}', '']
                    for sh, cap in at.get(i, []): md += [indent(img(sh, '../', cap)), '']
            md += ['## In detail', '', site_links(re.sub(r'!\[[^\]]*\]\([^)]*\)\s*', '', body), 'features/'), '']
            keys = FEATURE_EXPLAIN.get(s_, [])
            if keys:
                md += ['## Buttons and components', '', 'The same text as the in-app **Explain** button (click the floating **i**, then the item).', '']
                md += [card(E[k], '###', '../', k, shot=True) for k in keys if k in E]
            write(f'features/{s_}.md', '\n'.join(md))
            thumb = f'![{m.get("nav", title)}](../assets/ui/{first}-light.webp){{ loading=lazy }}' if first else ''
            idx += [f'-   **[{m.get("nav") or title}]({s_}.md)**', '', f'    {thumb}', '', f'    {m.get("what", "")}', '']
            sub.append((m.get('nav') or title.replace('`', ''), f'features/{s_}.md'))
        idx += ['</div>', '']
        nav.append((sec, sub))
    write('features/index.md', '\n'.join(idx))
    return nav


def reference(E, G):
    nav, used = [], set()
    idx = ['<span class="ol-pill">UI reference</span>', '', '# UI reference', '',
           '<p class="lede"><strong>Every button, card, canvas and panel of Octoloom, on a screenshot.</strong> What it is, when to use it and examples: '
           'the texts of the in-app <b>Explain</b> button. The file syntax is folded under <i>In the file</i>, for when you need it.</p>', '',
           '<div class="grid cards" markdown>', '']
    for gid, title, intro, keys in GROUPS:
        md = ['<span class="ol-pill">UI reference</span>', '', f'# {title}', '', f'<p class="lede">{intro}</p>', '']
        shots = REF_SHOT.get(gid, [])
        for sh in shots[:1]:
            md += [annotated(sh, '../', SHOT_CAP.get(sh, '')), '']
        for k in keys:
            if k not in E: continue
            md.append(card(E[k], '##', '../', k)); used.add(k)
            sh = KEY_SHOT.get(k)
            if sh and sh not in shots[:1] and not CARD_IMG.get(k): md += [img(sh, '../', SHOT_CAP.get(sh, E[k]['title'])), '']
        for sh in shots[1:]:
            if not any(KEY_SHOT.get(k) == sh for k in keys): md += [f'## {SHOT_CAP.get(sh, sh)}', '', annotated(sh, '../', SHOT_CAP.get(sh, '')), '']
        write(f'reference/{gid}.md', '\n'.join(md))
        sh0 = (REF_SHOT.get(gid) or [None])[0]
        th = f'![{title}](../assets/ui/{sh0}-light.webp){{ loading=lazy }}' if sh0 else ''
        idx += [f'-   **[{title}]({gid}.md)**', '', f'    {th}', '', '    ' + ', '.join(E[k]['title'] for k in keys if k in E), '']
        nav.append((title, f'reference/{gid}.md'))
    # Everything not in a group (the Quick Start entry) lives on the Quick Starts pages, not on a "More" page.
    rest = [k for k in E if k not in used and k not in QS_KEYS]
    if rest:  # octoloom#441: a new Explain entry must get a Reference page, or it silently drops off the site
        sys.exit(f'STOP: Explain entries on no page: {rest}. Add each key to a group in GROUPS (docs-src/build_docs.py) '
                 f'and its screenshot to KEY_SHOT (docs-src/ui_meta.py) and SHOTS (docs-src/shots/make.py).')
    # guided tours
    md = ['# Guided tours', '', 'Each canvas shows a short tour the first time you open it (*Don\'t show again* hides it). '
          'Replay it with **Guide** in the toolbar or **Start the guide** on the Explain button.', '']
    for g in G.values():
        md += [f'## {g["title"]}', ''] + [f'{i}. **{s["title"]}**: {s["body"]}' for i, s in enumerate(g['steps'], 1)] + ['']
    write('reference/guided-tours.md', '\n'.join(md))
    nav.append(('Guided tours', 'reference/guided-tours.md')); idx.append('- **[Guided tours](guided-tours.md)**: the first-time tour of each canvas')
    # commands and settings
    write('reference/commands.md', '# Commands\n\n' + readme_section('Commands'))
    write('reference/settings.md', '# Settings\n\n' + readme_section('Settings'))
    nav += [('Commands', 'reference/commands.md'), ('Settings', 'reference/settings.md')]
    idx += ['- **[Commands](commands.md)**: every command in the command palette', '- **[Settings](settings.md)**: every `agentNetwork.*` setting']
    idx.insert(idx.index('<div class="grid cards" markdown>') + 2, '')
    # close the card grid before the plain list items
    out, closed = [], False
    for l in idx:
        if not closed and l.startswith('- **['): out += ['</div>', '']; closed = True
        out.append(l)
    write('reference/index.md', '\n'.join(out))
    return nav


KIND = {'usecase': 'Use case', 'technical': 'Technical'}


def tkind(t):
    i = t['id']
    if t.get('mocked'): return 'Fully mocked'
    if '-idmc-' in i: return 'Informatica IDMC'
    if i.endswith('-governed'): return 'Governed'
    if i.endswith('-secured'): return 'Secured'
    return 'Use case'


# Template filter facets (octoloom#322): from the catalog entry, else the octoloom-assets catalog, else the
# same rule as the extension (templateFacets.ts): mocked -> beginner, other use cases -> advanced, technical -> expert.
FACET_LABELS = {
    'level': ('Level', [('beginner', 'Beginner'), ('advanced', 'Advanced'), ('expert', 'Expert')]),
    'industry': ('Industry', [('customer-service', 'Customer service'), ('data', 'Data management'), ('field-service', 'Field service & utilities'),
                              ('finance', 'Finance & insurance'), ('healthcare', 'Healthcare'), ('hr', 'HR'), ('it', 'IT'), ('marketing', 'Marketing'),
                              ('public-sector', 'Public sector'), ('retail', 'Retail & supply chain'), ('travel', 'Travel & hospitality')]),
    'needs': ('Needs', [('none', 'Nothing else'), ('llm-key', 'LLM key'), ('idmc', 'Informatica IDMC')]),
    'time': ('Time', [('10', '≤ 10 min'), ('20', '≤ 20 min'), ('30+', '30 min +')]),
}


def tfacets(t):
    try:
        remote = {x['id']: x for x in json.load(open(os.path.join(TPLS, 'index.json')))['templates']}
    except Exception:
        remote = {}
    r = remote.get(t['id'], {})
    g = lambda k: t.get(k, r.get(k))
    level = g('level') or ('beginner' if t.get('mocked') else 'advanced' if t['category'] == 'usecase' else 'expert')
    needs = g('needs')
    if needs is None: needs = ([] if t.get('mocked') else ['llm-key']) + (['idmc'] if 'idmc' in (t.get('requires') or []) else [])
    mins = g('minutes') or (10 if t.get('mocked') else 45 if t.get('requires') else 30 if t['id'].endswith('-secured') else 20 if t['category'] == 'technical' else 15)
    return {'level': [level], 'industry': [g('industry') or ('data' if '-idmc-' in t['id'] else None)] if (g('industry') or '-idmc-' in t['id']) else [], 'needs': needs or ['none'],
            'time': ['10' if mins <= 10 else '20' if mins <= 20 else '30+']}


def templates():
    style = {'v1': 'Probabilistic (Agent Network 1.0)', 'v2': 'Deterministic (Agent Network 2.0, AgentScript)'}
    idx = ['# Templates', '',
           f'Octoloom ships **{len(INDEX)} ready-to-run templates**. Open one with **New Project** (Home → *New Probabilistic / Deterministic Network* → *Use cases* or *Technical*). '
           'Every upstream is a public A²D mock, so a template deploys and answers without any backend of yours. '
           'You need an Anypoint organization with Agent Fabric, a gateway and a connected app: see [Before you start](../start/index.md).', '',
           '| Kind | What it is |', '|---|---|',
           '| Use case | A business network: agents, MCP servers and an LLM broker or an AgentScript flow. |',
           '| Governed | The same use case with built-in Agent Fabric gateway policies. |',
           '| Secured | A use case whose agents, MCP servers or LLM need authentication (client credentials, API key, OAuth 2.0). |',
           '| Fully mocked | The LLM is an A²D LLM mock too: deploy and chat without an OpenAI key. |',
           '| Informatica IDMC | Uses Informatica IDMC MCP servers (needs an IDMC org). |', '']
    nav = []
    idx[0:0] = ['<span class="ol-pill">Templates</span>', '']
    facets = {t['id']: tfacets(t) for t in INDEX}
    idx += ['## Filter the templates', '',
            '<div class="ol-tf" id="ol-tf" markdown="0" data-labels="' + html.escape(json.dumps(FACET_LABELS), quote=True) + '" data-facets="' + html.escape(json.dumps(facets), quote=True) + '">'
            '<noscript>Filters need JavaScript; all templates are listed below.</noscript></div>', '']
    for v in ('v1', 'v2'):
        lst = [t for t in INDEX if t['version'] == v]
        idx += [f'## {style[v]}', '', '<div class="grid cards" markdown>', '']
        for t in lst:
            th = f'{RAW}/tutorials/{t["id"]}/img/canvas.png'
            idx += [f'-   **[{t["title"]}]({t["id"]}.md)**', '', f'    ![{t["title"]}]({th}){{ loading=lazy }}', '',
                    f'    <small>{tkind(t)} · {t.get("agents", 0)} agents · {t.get("mcps", 0)} MCP · {len(t.get("policies") or [])} policies</small>', '',
                    f'    {t.get("summary", "")}', '']
        idx += ['</div>', '', '| Template | Kind | Agents | MCP | Policies | Tutorial |', '|---|---|---|---|---|---|']
        sub = []
        for t in lst:
            idx.append(f'| [{t["title"]}]({t["id"]}.md) | {tkind(t)} | {t.get("agents", 0)} | {t.get("mcps", 0)} | {len(t.get("policies") or [])} | [Tutorial](../tutorials/{t["id"]}.md) |')
            src = os.path.join(TPLS, t['id'], 'README.md')
            body = open(src).read() if os.path.exists(src) else open(os.path.join(REPO, 'media', 'templates', t['id'], 'README.md')).read()
            body = re.sub(r'^# .*\n', '', body, count=1)
            img = os.path.join(TUTS, t['id'], 'img')
            shots = []
            for f, cap in (('canvas.png', 'The network canvas'), ('flow.png', 'The broker flow (AgentScript)'), ('chat.png', 'Chat with the deployed broker')):
                if os.path.exists(os.path.join(img, f)): shots.append(f'![{cap}]({RAW}/tutorials/{t["id"]}/img/{f})\n<small>{cap}</small>\n')
            pol = ', '.join(p if isinstance(p, str) else p.get('name', '') for p in (t.get('policies') or [])) or 'none'
            files = f'{TREE}/templates/{t["id"]}' if os.path.isdir(os.path.join(TPLS, t['id'])) else None
            md = [f'# {t["title"]}', '', f'> {t.get("summary", "")}', '',
                  '| | |', '|---|---|', f'| Style | {style[v]} |', f'| Kind | {tkind(t)} |',
                  f'| Agents / MCP servers | {t.get("agents", 0)} / {t.get("mcps", 0)} |',
                  f'| A2A protocol | {", ".join(t.get("protocols") or [])} |', f'| Policies | {pol} |',
                  f'| Asset prefix | `{t.get("prefix", "")}` |',
                  f'| Tutorial | [{t["title"]}: tutorial](../tutorials/{t["id"]}.md) |']
            if files: md.append(f'| Files | [templates/{t["id"]}]({files}) |')
            if has_video('tut-' + t['id']):
                md += ['', '## Watch it built', '', video('tut-' + t['id'], '../../', t['title'] + ': build it from scratch'), '',
                       f'The walkthrough of the [tutorial](../tutorials/{t["id"]}.md), Path 3: Build it from scratch.']
            md += ['', '\n'.join(shots), body]
            write(f'catalog/{t["id"]}.md', '\n'.join(md))
            sub.append((t['title'], f'catalog/{t["id"]}.md'))
        idx.append('')
        nav.append((v, sub))
        # Agent Networks > <style> > Templates (octoloom#419): the same cards and table for this style only.
        lab = style[v].split(' (')[0]
        pv = [f'<span class="ol-pill">Agent Networks · {lab}</span>', '', f'# {lab} templates', '',
              f'<p class="lede">The {len(lst)} ready-to-run {lab.lower()} templates ({style[v]}). Open one with **New Project**; every upstream is a public A²D mock. '
              'You need an Anypoint organization with Agent Fabric, a gateway and a connected app: see [Before you start](../../start/index.md).</p>', '',
              '<div class="grid cards" markdown>', '']
        for t in lst:
            th = f'{RAW}/tutorials/{t["id"]}/img/canvas.png'
            pv += [f'-   **[{t["title"]}](../../catalog/{t["id"]}.md)**', '', f'    ![{t["title"]}]({th}){{ loading=lazy }}', '',
                   f'    <small>{tkind(t)} · {t.get("agents", 0)} agents · {t.get("mcps", 0)} MCP · {len(t.get("policies") or [])} policies</small>', '',
                   f'    {t.get("summary", "")}', '']
        pv += ['</div>', '', '| Template | Kind | Agents | MCP | Policies | Tutorial |', '|---|---|---|---|---|---|']
        pv += [f'| [{t["title"]}](../../catalog/{t["id"]}.md) | {tkind(t)} | {t.get("agents", 0)} | {t.get("mcps", 0)} | {len(t.get("policies") or [])} | [Tutorial](../../tutorials/{t["id"]}.md) |' for t in lst]
        pv += ['', '---', '', '**Before you deploy:** read the [Tips](tips.md). **Something failed?** See [Troubleshooting](troubleshooting.md). '
               'All templates of both styles, with filters: [All templates](../../catalog/index.md).', '']
        write(f'networks/{v}/templates.md', '\n'.join(pv))
    write('catalog/index.md', '\n'.join(idx))
    return dict(nav)


# The Quick Start prerequisites of the extension (media/onboarding/steps), one page each (#349).
PREREQ = [('account', 'Anypoint account'), ('gateway', 'Small Managed Omni Gateway'), ('connected-app', 'Connected app Octoloom-CA'),
          ('connect-anypoint', 'Connect Octoloom to Agent Fabric'), ('connect-a2d', 'Connect to A²D (optional)'), ('connect-p4a', 'Connect to P4A (optional)')]
CORE_PREREQ = PREREQ[:4]


def prereqs():
    ob = os.path.join(REPO, 'media', 'onboarding')
    if not os.path.isdir(os.path.join(ob, 'steps')): return []
    out = os.path.join(DOCS, 'assets', 'onboarding'); os.makedirs(out, exist_ok=True)
    for f in os.listdir(ob):
        if f.endswith('.png'): shutil.copyfile(os.path.join(ob, f), os.path.join(out, f))
    vids = os.path.join(ob, 'videos')
    if os.path.isdir(vids):
        os.makedirs(os.path.join(out, 'videos'), exist_ok=True)
        for f in os.listdir(vids):
            if f.endswith(('.mp4', '.png')): shutil.copyfile(os.path.join(vids, f), os.path.join(out, 'videos', f))
    nav, idx = [], ['<span class="ol-pill">Get started</span>', '', '# Before you start', '',
                    '<p class="lede"><strong>What every tutorial needs, step by step.</strong> The same steps as the <b>Quick Start</b> tabs on the Octoloom Home page. '
                    'Do the first four once; A²D and P4A only for the tutorials that use them.</p>', '']
    for i, (slug_, title) in enumerate(PREREQ, 1):
        p = os.path.join(ob, 'steps', f'{slug_}.md')
        if not os.path.exists(p): continue
        md = open(p).read()
        md = re.sub(r'!\[([^\]]*)\]\(\.\./videos/([\w-]+)\.mp4\)',
                    lambda m: f'<video controls muted playsinline preload="none" poster="../../assets/onboarding/videos/{m.group(2)}.png" '
                              f'src="../../assets/onboarding/videos/{m.group(2)}.mp4" aria-label="{m.group(1)}" style="width:100%"></video>', md)
        md = re.sub(r'\]\(\.\./([\w-]+\.png)\)', r'](../assets/onboarding/\1)', md)
        # In-app wording: the step list and its buttons are not on this page.
        md = re.sub(r' ?This step ticks itself off[^.]*\.', '', md)
        md = re.sub(r'^# .*\n', f'<span class="ol-pill">Before you start · {i} of {len(PREREQ)}</span>\n\n# {title}\n', md, count=1)
        nxt = PREREQ[i] if i < len(PREREQ) else None
        md += '\n\n---\n\n' + (f'**Next:** [{nxt[1]}]({nxt[0]}.md)' if nxt else '**Next:** [pick a template and its tutorial](../networks/index.md)') + '\n'
        write(f'start/{slug_}.md', md)
        idx.append(f'{i}. [{title}]({slug_}.md)')
        nav.append((title, f'start/{slug_}.md'))
    write('start/index.md', '\n'.join(idx))
    return [('Overview', 'start/index.md')] + nav


# Quick Starts: the three onboarding journeys of the extension (src/model/onboarding.ts), one page each,
# every step with its screenshot of the onboarding tab and of the Octoloom view it opens.
QS_KEYS = {'welcomeQuickStart'}
QS = [('beginner', 'Beginner', '~30 min', 'walk', 'Anypoint',
       'Pick a fully mocked template, learn the canvas, run a Deterministic network locally, then deploy it to your Omni Gateway and chat with it. No LLM key needed.',
       [('beginner-style', 'A fully mocked template', ['new-project']), ('canvas', 'Learn the canvas', ['network-v2']),
        ('run-local', 'Run it locally (Deterministic)', ['run-local-vars']), ('deploy', 'Deploy to your Omni Gateway', ['deploy-form']),
        ('chat', 'Chat and trace', ['chat-progress', 'chat-trace'])]),
      ('advanced', 'Advanced', '~45 min', 'run', 'Anypoint and A²D',
       'Connect A²D, build a use-case network from A²D mock agents and MCP servers, deploy it, then chat, trace and share it in an A²D session.',
       [('connect-a2d', 'Connect to A²D', []), ('advanced-template', 'A use-case network', ['new-project']),
        ('advanced-a2d', 'Build with A²D mocks', ['assets-a2d-llm']), ('deploy', 'Deploy to your Omni Gateway', ['deploy-form']),
        ('advanced-share', 'Chat, trace and share', ['chat-progress', 'chat-share-a2d'])]),
      ('expert', 'Expert', '~60 min', 'climb', 'Anypoint, A²D and P4A',
       'Connect A²D and P4A, start from a governed or secured technical template, add P4A and Agent Fabric policies, validate governance and check the Coverage map.',
       [('connect-a2d', 'Connect to A²D', []), ('connect-p4a', 'Connect to P4A', []), ('expert-template', 'A technical network', ['new-project']),
        ('expert-policies', 'Agent Fabric and P4A policies', ['policy-picker']), ('expert-governance', 'Validate the governance', ['governance']),
        ('expert-coverage', 'Deploy and check the coverage', ['coverage-map'])])]
QS_TPL = {'beginner': lambda t: bool(t.get('mocked')) or 'fully mocked' in (t.get('summary') or '').lower(),
          'advanced': lambda t: t['category'] == 'usecase', 'expert': lambda t: t['category'] == 'technical'}


def step_md(slug_, up):
    p = os.path.join(REPO, 'media', 'onboarding', 'steps', f'{slug_}.md')
    md = open(p).read()
    md = re.sub(r'!\[([^\]]*)\]\(\.\./videos/([\w-]+)\.mp4\)',
                lambda m: f'<video controls muted playsinline preload="none" poster="{up}assets/onboarding/videos/{m.group(2)}.png" '
                          f'src="{up}assets/onboarding/videos/{m.group(2)}.mp4" aria-label="{m.group(1)}" style="width:100%"></video>', md)
    md = re.sub(r'\]\(\.\./([\w-]+\.png)\)', rf']({up}assets/onboarding/\1)', md)
    md = re.sub(r' ?This step ticks itself off[^.]*\.', '', md)
    md = md.replace('**Templates for this journey** below', '**Templates for this journey** in the tab (listed at the end of this page)')
    md = re.sub(r'^# .*\n', '', md, count=1)
    return re.sub(r'^(#+) ', lambda m: '#' * (len(m.group(1)) + 2) + ' ', md, flags=re.M)


def quick_starts(E):
    if not os.path.isdir(os.path.join(REPO, 'media', 'onboarding', 'steps')): return []
    nav = [('Overview', 'quick-starts/index.md')]
    idx = ['<span class="ol-pill">Get started</span>', '', '# Quick Starts', '',
           '<p class="lede"><strong>Three guided journeys, from your first network to governed production.</strong> '
           'The same journeys as the <b>Quick Start</b> cards on the Octoloom Home page: each opens as its own Octoloom tab with the steps on the left, '
           'the page of the step on the right, short videos and buttons that open the right view. Every journey starts with the four '
           '<a href="../start/index.md">prerequisites</a>.</p>', '',
           img('welcome', '../', 'Home → Quick Start: the Beginner, Advanced and Expert cards'), '',
           '<div class="grid cards" markdown>', '']
    for jid, level, time, icon, needs, text, steps in QS:
        n = len(CORE_PREREQ) + len(steps)
        idx += [f'-   **[{level}]({jid}.md)** · {time}', '', f'    ![{level}](../assets/ui/qs-{jid}-{len(CORE_PREREQ)}-light.webp){{ loading=lazy }}', '',
                f'    {text}', '', f'    <small>{n} steps · needs {needs}</small>', '']
    idx += ['</div>', '', '| Journey | Time | Needs | Steps | Templates |', '|---|---|---|---|---|']
    for jid, level, time, icon, needs, text, steps in QS:
        tl = [t for t in INDEX if QS_TPL[jid](t)]
        idx.append(f'| [{level}]({jid}.md) | {time} | {needs} | {len(CORE_PREREQ) + len(steps)} | {len(tl)} |')
    e = E.get('welcomeQuickStart')
    if e: idx += ['', '## How the Quick Start tab works', '', card(e, '###')]
    write('quick-starts/index.md', '\n'.join(idx))
    for jid, level, time, icon, needs, text, steps in QS:
        n = len(CORE_PREREQ) + len(steps)
        md = [f'<span class="ol-pill">Quick Start · {level} · {time}</span>', '', f'# {level} journey', '', f'<p class="lede">{text}</p>', '',
              f'**Needs:** {needs}. **Steps:** {n}. Open it in VS Code with **Home → Quick Start → {level}**, or *Octoloom: Quick Start* in the Command Palette.', '',
              '## The journey at a glance', '']
        allsteps = [(s_, t, None) for s_, t in CORE_PREREQ] + steps
        for i, (s_, t, _) in enumerate(allsteps, 1):
            md.append(f'{i}. [{t}](#{i}-{slug(t)})')
        md += ['', f'## Steps 1–{len(CORE_PREREQ)}: the prerequisites', '',
               'Every journey starts with the same four steps. Each is explained step by step, with videos, under **Before you start**:', '']
        for i, (s_, t) in enumerate(CORE_PREREQ, 1):
            md += [f'### {i}. {t}', '', f'See [{t}](../start/{s_}.md).', '']
        for k, (s_, t, shots) in enumerate(steps):
            i = len(CORE_PREREQ) + k + 1
            md += [f'### {i}. {t}', '', img(f'qs-{jid}-{i - 1}', '../', f'{level} onboarding tab, step {i} of {n}: {t}'), '', step_md(s_, '../'), '']
            for sh in shots:
                md += [img(sh, '../', SHOT_CAP.get(sh) or t), '']
        tl = [t for t in INDEX if QS_TPL[jid](t)]
        md += ['## Templates for this journey', '', f'The {level} tab lists these templates; click one to create the project right in the tab.', '',
               '| Template | Style | Agents | MCP | Tutorial |', '|---|---|---|---|---|']
        for t in sorted(tl, key=lambda t: (t['version'] != 'v2', t['title'])):
            md.append(f'| [{t["title"]}](../catalog/{t["id"]}.md) | {"Deterministic" if t["version"] == "v2" else "Probabilistic"} | {t.get("agents", 0)} | {t.get("mcps", 0)} | [Tutorial](../tutorials/{t["id"]}.md) |')
        nxt = {'beginner': ('advanced', 'Advanced'), 'advanced': ('expert', 'Expert')}.get(jid)
        md += ['', '---', '', f'**Next:** [the {nxt[1]} journey]({nxt[0]}.md)' if nxt else '**Next:** [pick a template and its tutorial](../networks/index.md)', '']
        write(f'quick-starts/{jid}.md', '\n'.join(md))
        nav.append((level, f'quick-starts/{jid}.md'))
    return nav


def prereq_line(up='../'):
    links = ' · '.join(f'[{t}]({up}start/{s_}.md)' for s_, t in CORE_PREREQ)
    return f'- **Not set up yet?** The Quick Start prerequisites, step by step with pictures: {links}.'


def tutorials():
    def fix(md, page_dir_is_tutorials=True):
        md = re.sub(r'\]\(\.\./README\.md\)', '](index.md)', md)
        md = re.sub(r'\]\(\.\./getting-started\.md\)', '](../getting-started.md)', md)
        md = re.sub(r'\]\(\.\./([\w-]+)/README\.md\)', r'](\1.md)', md)
        md = re.sub(r'\]\(([\w-]+)/README\.md\)', r'](\1.md)', md)
        md = re.sub(r'\]\(getting-started\.md\)', '](../getting-started.md)', md)
        return site_links(md, 'tutorials/')
    nav = {'v1': [], 'v2': []}
    for t in INDEX:
        p = os.path.join(TUTS, t['id'], 'README.md')
        if not os.path.exists(p): continue
        body = fix(open(p).read())
        if os.path.isdir(os.path.join(REPO, 'media', 'onboarding', 'steps')):
            if '](../start/' not in body.split('## Path 1')[0]:
                body = re.sub(r'(## Before you start\n\n(?:- .*\n)+)', lambda m: m.group(1) + prereq_line() + '\n', body, count=1)
        if has_video('tut-' + t['id']):
            body = re.sub(r'(## Path 3: Build it from scratch\n)', lambda m: m.group(1) + '\n' + video('tut-' + t['id'], '../../', t['title'] + ': build it from scratch') + '\n', body, count=1)
        write(f'tutorials/{t["id"]}.md', body)
        nav[t['version']].append((t['title'], f'tutorials/{t["id"]}.md'))
    # Model Router tutorials (octoloom#538): tutorials/router-*/README.md, generated by tutorials/tools/router.py
    nav['routers'] = []
    for d in sorted(os.listdir(TUTS)):
        p = os.path.join(TUTS, d, 'README.md')
        if not d.startswith('router-') or not os.path.exists(p): continue
        body = fix(open(p).read())
        m = re.match(r'#\s+(.+)', body.lstrip())
        write(f'tutorials/{d}.md', body)
        nav['routers'].append(((m.group(1).strip() if m else d), f'tutorials/{d}.md'))
    ti = fix(open(os.path.join(TUTS, 'README.md')).read())
    grid = ['', '## Pick a tutorial', '', '<div class="grid cards" markdown>', '']
    for t in INDEX:
        if not os.path.exists(os.path.join(TUTS, t['id'], 'README.md')): continue
        th = f'{RAW}/tutorials/{t["id"]}/img/canvas.png'
        grid += [f'-   **[{t["title"]}]({t["id"]}.md)**', '', f'    ![{t["title"]}]({th}){{ loading=lazy }}', '',
                 f'    <small>{"Probabilistic (v1)" if t["version"] == "v1" else "Deterministic (v2)"} · {tkind(t)}</small>', '']
    grid += ['</div>', '']
    ti = re.sub(r'^(# .*\n)', r'<span class="ol-pill">Tutorials</span>\n\n\1', ti, count=1)
    write('tutorials/index.md', ti + '\n'.join(grid))
    gs = open(os.path.join(TUTS, 'getting-started.md')).read()
    gs = re.sub(r'\]\(README\.md\)', '](tutorials/index.md)', gs)
    gs = re.sub(r'\]\(([\w-]+)/README\.md\)', r'](tutorials/\1.md)', gs)
    write('getting-started.md', site_links(gs, ''))
    for v, lab in (('v1', 'Probabilistic'), ('v2', 'Deterministic')):
        lst = [t for t in INDEX if t['version'] == v and os.path.exists(os.path.join(TUTS, t['id'], 'README.md'))]
        pv = [f'<span class="ol-pill">Agent Networks · {lab}</span>', '', f'# {lab} tutorials', '',
              f'<p class="lede">One tutorial per {lab.lower()} template, each with three paths: <em>Just use it</em>, <em>Learn step by step</em> and '
              '<em>Build it from scratch</em>.</p>', '', '<div class="grid cards" markdown>', '']
        for t in lst:
            th = f'{RAW}/tutorials/{t["id"]}/img/canvas.png'
            pv += [f'-   **[{t["title"]}](../../tutorials/{t["id"]}.md)**', '', f'    ![{t["title"]}]({th}){{ loading=lazy }}', '',
                   f'    <small>{tkind(t)} · [template](../../catalog/{t["id"]}.md)</small>', '']
        pv += ['</div>', '', '---', '', '**Stuck?** See [Tips](tips.md) and [Troubleshooting](troubleshooting.md). '
               'All tutorials of both styles: [All tutorials](../../tutorials/index.md).', '']
        write(f'networks/{v}/tutorials.md', '\n'.join(pv))
    return nav


def skills():
    if not os.path.isdir(SKILLS): return []
    nav = []
    readme = open(os.path.join(SKILLS, 'README.md')).read()
    readme = re.sub(r'\]\(\.?/?([\w-]+)/SKILL\.md\)', r'](\1.md)', readme)
    readme = re.sub(r'\]\(\.\./tutorials/getting-started\.md\)', '](../getting-started.md)', readme)
    readme = re.sub(r'\]\(\.\./(templates|tutorials)/?(README\.md)?\)', lambda m: f']({TREE}/{m.group(1)})', readme)
    readme = re.sub(r'\]\(\.\./([^)]+)\)', lambda m: f']({BLOB}/{m.group(1)})', readme)
    for d in sorted(os.listdir(SKILLS)):
        f = os.path.join(SKILLS, d, 'SKILL.md')
        if not os.path.exists(f): continue
        text = open(f).read()
        fm = re.match(r'(?s)^---\n(.*?)\n---\n', text)
        desc = ''
        if fm:
            m = re.search(r'(?m)^description:\s*(.+)$', fm.group(1)); desc = (m.group(1).strip().strip('"\'') if m else '')
            text = text[fm.end():]
        text = re.sub(r'\]\(\.\./([\w-]+)/SKILL\.md\)', r'](\1.md)', text)
        head = [f'!!! tip "Use this skill"', f'    {desc}' if desc else '', '',
                f'    Source: [`skills/{d}/SKILL.md`]({BLOB}/skills/{d}/SKILL.md) · [raw]({RAW}/skills/{d}/SKILL.md). '
                f'Copy the folder into `.claude/skills/` of your project (or `~/.claude/skills/`).', '']
        body = text.lstrip()
        if body.startswith('# '):
            first, _, rest = body.partition('\n'); body = first + '\n\n' + '\n'.join(head) + rest
        else:
            body = f'# {d}\n\n' + '\n'.join(head) + body
        write(f'skills/{d}.md', body)
        nav.append((d, f'skills/{d}.md'))
    write('skills/index.md', readme)
    return nav


def team():
    t = readme_section('Meet the Octoloomies') if 'Meet the Octoloomies' in README else ''
    write('team.md', '# Meet the Octoloomies\n\n' + t)


def ref_pages():
    for title, rel in (('Requirements', 'requirements.md'), ('Privacy and security', 'privacy.md'), ('Known limitations', 'limitations.md')):
        body = readme_section(title)
        # The README links the event catalog next to itself; on the site it is published under assets (#347).
        if os.path.exists(os.path.join(REPO, 'telemetry.json')):
            shutil.copyfile(os.path.join(REPO, 'telemetry.json'), os.path.join(DOCS, 'assets', 'telemetry.json'))
            body = body.replace('](telemetry.json)', '](../assets/telemetry.json)')
        if rel == 'requirements.md' and '### Tooling versions' in body:
            # Tooling versions get their own page (octoloom#379); Requirements links to it.
            body, tv = body.split('### Tooling versions', 1)
            tv = tv.strip().split('\n### ', 1)
            if len(tv) > 1: body += '### ' + tv[1]
            body = body.rstrip() + '\n\nThe minimum, tested and installed versions of each tool are on [Tooling versions](tooling-versions.md).'
            write('about/tooling-versions.md', '# Tooling versions\n\n' + tv[0].strip() + '\n')
        write(f'about/{rel}', f'# {title}\n\n' + body)


def agent_networks(tpl_nav, tut_nav, tpl_vid, tut_vid):
    """Agent Networks > Probabilistic / Deterministic > Templates, Tutorials, Tips, Troubleshooting (octoloom#419)."""
    out = [('Overview', 'networks/index.md')]
    ov = ['<span class="ol-pill">Agent Networks</span>', '', '# Agent Networks', '',
          '<p class="lede">Octoloom builds two kinds of Agent Fabric networks. Each has its own templates, tutorials, tips and troubleshooting.</p>', '',
          '<div class="grid cards" markdown>', '']
    for v, lab, what in (('v1', 'Probabilistic', 'Agent Network 1.0: an LLM broker picks the agents and MCP tools from its instructions.'),
                         ('v2', 'Deterministic', 'Agent Network 2.0: the broker follows an AgentScript flow you draw step by step.')):
        nt, nu = len(tpl_nav.get(v, [])), len(tut_nav.get(v, []))
        ov += [f'-   **[{lab}]({v}/index.md)**', '', '    ---', '', f'    {what}', '',
               f'    [Templates]({v}/templates.md) ({nt}) · [Tutorials]({v}/tutorials.md) ({nu}) · [Tips]({v}/tips.md) · [Troubleshooting]({v}/troubleshooting.md)', '']
        pg = [f'<span class="ol-pill">Agent Networks · {lab}</span>', '', f'# {lab} networks', '', f'<p class="lede">{what}</p>', '',
              '| | |', '|---|---|',
              f'| [Templates](templates.md) | {nt} ready-to-run {lab.lower()} networks' + (f', also on [video](template-videos.md)' if v in tpl_vid else '') + ' |',
              f'| [Tutorials](tutorials.md) | {nu} tutorials, one per template' + (f', also on [video](tutorial-videos.md)' if v in tut_vid else '') + ' |',
              '| [Tips](tips.md) | Good practices: Problems bar, tooling, connectivity, business groups and environments, deployment |',
              '| [Troubleshooting](troubleshooting.md) | Every error we met: what it means and how to solve it |', '',
              f'The canvas of this style: [Network canvas](../../features/network-canvas-agent-network-yaml.md). Both styles: '
              '[All templates](../../catalog/index.md) · [All tutorials](../../tutorials/index.md).', '']
        write(f'networks/{v}/index.md', '\n'.join(pg))
        write(f'networks/{v}/tips.md', kb.tips_md(v, img))
        write(f'networks/{v}/troubleshooting.md', kb.trouble_md(v))
        tpls = [(f'All {lab.lower()} templates', f'networks/{v}/templates.md')] + ([('Template videos', tpl_vid[v])] if v in tpl_vid else []) + tpl_nav.get(v, [])
        tuts = [(f'All {lab.lower()} tutorials', f'networks/{v}/tutorials.md')] + ([('Tutorial videos', tut_vid[v])] if v in tut_vid else []) + tut_nav.get(v, [])
        out.append((lab, [('Overview', f'networks/{v}/index.md'), ('Templates', tpls), ('Tutorials', tuts),
                          ('Tips', f'networks/{v}/tips.md'), ('Troubleshooting', f'networks/{v}/troubleshooting.md')]))
    ov += ['</div>', '', 'Both styles in one list: [All templates](../catalog/index.md) (with filters) · [All tutorials](../tutorials/index.md).', '']
    write('networks/index.md', '\n'.join(ov))
    return out + [('All templates', 'catalog/index.md'), ('All tutorials', 'tutorials/index.md')]


def nav_yaml(items, ind=2):
    out = []
    for title, x in items:
        t = json.dumps(title, ensure_ascii=False)
        if isinstance(x, list):
            out.append(' ' * ind + f'- {t}:'); out += nav_yaml(x, ind + 4)
        else:
            out.append(' ' * ind + f'- {t}: {x}')
    return out


def main():
    data = explain()
    E, G = data['E'], data['G']
    # docs/assets/usage.json and docs/assets/usage/ are written by the usage Action (octoloom#333), not by this
    # generator: keep them across the regeneration.
    keep = {}
    for rel in ('assets/usage.json', 'assets/usage'):
        p_ = os.path.join(DOCS, rel)
        if os.path.exists(p_):
            tmp = os.path.join(ROOT, '.usage-keep-' + os.path.basename(rel)); shutil.rmtree(tmp, ignore_errors=True)
            (shutil.copytree if os.path.isdir(p_) else shutil.copy)(p_, tmp); keep[rel] = tmp
    if os.path.isdir(DOCS): shutil.rmtree(DOCS)
    os.makedirs(os.path.join(DOCS, 'assets'))
    for rel, tmp in keep.items():
        shutil.move(tmp, os.path.join(DOCS, rel))
    shutil.copy(os.path.join(REPO, 'media', 'octoloom.png'), os.path.join(DOCS, 'assets', 'loomi.png'))
    shutil.copy(os.path.join(HERE, 'social.png'), os.path.join(DOCS, 'assets', 'social.png'))   # link-preview card (octoloom#514)
    shutil.copy(os.path.join(HERE, 'extra.css'), os.path.join(DOCS, 'assets', 'extra.css'))
    shutil.copy(os.path.join(HERE, 'marketplace.js'), os.path.join(DOCS, 'assets', 'marketplace.js'))
    shutil.copy(os.path.join(HERE, 'usage.js'), os.path.join(DOCS, 'assets', 'usage.js'))
    shutil.copy(os.path.join(HERE, 'catalog.js'), os.path.join(DOCS, 'assets', 'catalog.js'))
    shutil.copy(os.path.join(HERE, 'gallery.js'), os.path.join(DOCS, 'assets', 'gallery.js'))
    if os.path.isdir(UI): shutil.copytree(UI, os.path.join(DOCS, 'assets', 'ui'), ignore=shutil.ignore_patterns('index.json'))
    if os.path.isdir(VIDS) and any(f[:-4] not in REMOTE for f in os.listdir(VIDS) if f.endswith('.mp4')):   # local-only videos (all live in octoloom-videos since #396)
        shutil.copytree(VIDS, os.path.join(DOCS, 'assets', 'videos'))
    global MK
    MK = market_stats()
    version = PKG['version']
    write('index.md', home(version))
    tut = tutorials()
    vg, vg_tut, vg_tpl = video_gallery()
    vg_tut, vg_tpl = vg_tut or {}, vg_tpl or {}
    pre = prereqs()
    qs = quick_starts(E)
    sk = skills()   # AI Skills sit under Agent Networks (nav)
    nav = [('Get started', [('Introduction', 'index.md'), ('Getting started', 'getting-started.md')]
                           + ([('Before you start', pre)] if pre else []) + ([('Quick Starts', qs)] if qs else [])
                           + [('Install from the Marketplace', MARKET)]),
           *([('Video Gallery', vg)] if vg else []),
           ('Using Octoloom', [('All features', 'features/index.md')] + features(E)),
           ('Agent Networks', agent_networks(templates(), tut, vg_tpl or {}, vg_tut or {})
                              + ([('Model Router tutorials', tut['routers'])] if tut.get('routers') else [])
                              + ([('AI Skills', [('Overview', 'skills/index.md')] + sk)] if sk else [])),
           ('UI reference', [('Overview', 'reference/index.md')] + reference(E, G))]
    ref_pages(); team()
    req = open(os.path.join(DOCS, 'about', 'requirements.md')).read()
    write('about/requirements.md', req + '\n\n' + img('setup-connect', '../', 'Setup & Connect → Tooling checks every requirement and installs what is missing'))
    # Public usage (octoloom#334): aggregates written by the usage Action (#333), and what telemetry collects.
    write('usage.md', usage_page.usage_page())
    write('data-we-collect.md', usage_page.data_page(REPO))
    nav.append(('About', [('Requirements', 'about/requirements.md'), ('Tooling versions', 'about/tooling-versions.md'), ('Privacy and security', 'about/privacy.md'),
                          ('Usage', 'usage.md'), ('Data we collect', 'data-we-collect.md'),
                          ('Known limitations', 'about/limitations.md'), ('Meet the Octoloomies', 'team.md')]))
    write('version.md', changelog_page.page(REPO, MK.get('version') or version))
    nav.append(('Version', [('Version history', 'version.md')]))
    yml = f'''# Generated by docs-src/build_docs.py (octoloom#301). Edit the generator, not this file.
site_name: Octoloom for Agent Fabric
site_description: Design, govern, deploy and observe MuleSoft Agent Fabric agent networks, visually, in VS Code.
site_url: {SITE}
repo_url: https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets
repo_name: octoloom-assets
edit_uri: ""
copyright: 'Octoloom for Agent Fabric {version} · <a href="{MARKET}">VS Code Marketplace</a><br>Made with <span class="ol-heart" aria-label="love">&#9829;</span> for AI Engineers'
theme:
  name: material
  custom_dir: docs-src/overrides
  logo: assets/loomi.png
  favicon: assets/loomi.png
  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: custom
      accent: custom
      toggle:
        icon: material/weather-night
        name: Dark mode
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: custom
      accent: custom
      toggle:
        icon: material/weather-sunny
        name: Light mode
  features:
    - navigation.sections
    - navigation.top
    - navigation.indexes
    - navigation.footer
    - search.suggest
    - search.highlight
    - content.code.copy
    - toc.follow
    - navigation.instant
    - content.tabs.link
  font:
    text: Play
    code: JetBrains Mono
extra_css:
  - assets/extra.css
extra_javascript:
  - assets/marketplace.js
  - assets/usage.js
  - assets/catalog.js
  - assets/gallery.js
extra:
  generator: false
  version: "{version}"
  installs: "{MK['installs']:,}"
  marketplace: {MARKET}
  public: {PUBLIC}
  social:
    - icon: material/microsoft-visual-studio-code
      link: {MARKET}
      name: Octoloom on the VS Code Marketplace
    - icon: fontawesome/brands/github
      link: https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets
      name: octoloom-assets on GitHub
markdown_extensions:
  - admonition
  - attr_list
  - md_in_html
  - tables
  - toc:
      permalink: true
  - pymdownx.details
  - pymdownx.tabbed:
      alternate_style: true
  - pymdownx.superfences
  - pymdownx.highlight
  - pymdownx.emoji:
      emoji_index: !!python/name:material.extensions.emoji.twemoji
      emoji_generator: !!python/name:material.extensions.emoji.to_svg
plugins:
  - search
nav:
''' + '\n'.join(nav_yaml(nav)) + '\n'
    open(os.path.join(ROOT, 'mkdocs.yml'), 'w').write(yml)
    print('docs written:', sum(len(f) for _, _, f in os.walk(DOCS)), 'files')


main()
