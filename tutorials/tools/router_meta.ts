// Router data for the Model Router tutorials (octoloom#538): bundled by router.py against an Octoloom checkout (REPO).
// Prints JSON: per template the router key, the chat models, the sample prompts, the chat path, the auth hint and the Blank router yaml.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { parse } from 'yaml';
import { routerPrompts, routerChatPath, routerChatAuth } from 'REPO/src/model/routerChat';
import { exposedModels, routerFormats, routerProjectYaml } from 'REPO/src/model/modelRouter';
const T = join(process.argv[2], 'media', 'router-templates');
const out: any = {};
for (const t of JSON.parse(readFileSync(join(T, 'index.json'), 'utf8')).templates) {
  const text = readFileSync(join(T, t.id, 'agent-network.yaml'), 'utf8');
  const js = parse(text);
  const key = Object.keys(js.modelRouters)[0];
  const r = js.modelRouters[key];
  const f = routerFormats(r)[0];
  const prompts = routerPrompts(r).map((p) => ({ ...p, path: routerChatPath(r, p.model, p.headers).path }));
  out[t.id] = { key, format: f?.format ?? 'openai', path: f?.path ?? '/chat/completions', models: exposedModels(r).map((m: any) => ({ id: m.id, virtual: !!m.virtual })), prompts,
    authHint: routerChatAuth(r).hint, blank: routerProjectYaml(js.info?.label ?? key, key, 'blank') };
}
console.log(JSON.stringify(out));
