#!/usr/bin/env python3
"""Check AO configs against references/standards.md. Usage: verify_configs.py <config_dir>
Searches the dir recursively. Missing files are reported as SKIP, wrong values as FAIL."""
import json, re, sys
from pathlib import Path
try: import tomllib
except ImportError: tomllib = None

root = Path(sys.argv[1]); fails = 0
def find(name):
    m = list(root.rglob(name)); return m[0] if m else None
def ok(msg): print("OK  ", msg)
def bad(msg):
    global fails; fails += 1; print("FAIL", msg)
def skip(msg): print("SKIP", msg, "(not found)")
def jload(p): return json.loads(p.read_text(encoding="utf-8"))
def props(p):
    d = {}
    for l in p.read_text(encoding="utf-8").splitlines():
        l = l.strip()
        if l and not l.startswith("#") and "=" in l:
            k, v = l.split("=", 1); d[k.strip()] = v.strip()
    return d
def tomlload(p):
    t = p.read_text(encoding="utf-8")
    if tomllib: return tomllib.loads(t)
    return {k: v.strip().strip('"') for k, v in re.findall(r'^\s*([\w-]+)\s*=\s*(.+)$', t, re.M)}
def walk(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: yield v
            yield from walk(v, key)
    elif isinstance(o, list):
        for i in o: yield from walk(i, key)
def check(label, got, want):
    (ok if str(got).lower() == str(want).lower() else bad)(f"{label}: {got!r} (want {want!r})")

def run(name, fn):
    p = find(name)
    if not p: return skip(name)
    try: fn(p)
    except Exception as e: bad(f"{name}: unreadable ({e})")

def f_midnight(p): check("midnightcontrols controlsMode", jload(p).get("controlsMode"), "TOUCHSCREEN")
def f_desc(p):
    d = jload(p); (ok if d == {} else bad)(f"debugify-descriptions.json must be {{}} (has {len(d)} keys)")
def f_sodium(p):
    d = jload(p); banned = [k for k in ("leaves_quality","enable_vignette","advanced","performance") if list(walk(d, k)) or k in d]
    (bad if banned else ok)(f"sodium-options.json bloat keys: {banned}" if banned else "sodium-options.json minimal")
    w = list(walk(d, "weather_quality")); check("sodium weather_quality", w[0] if w else None, "FAST")
def f_debugify(p):
    d = jload(p); check("debugify opt_out_updater", d.get("opt_out_updater"), True); check("debugify default_disabled", d.get("default_disabled"), True)
def f_entity(p):
    d = jload(p)
    for k, v in (("tracingDistance",64),("hitboxLimit",20),("sleepDelay",5)): check(f"entityculling {k}", d.get(k), v)
def f_smooth(p):
    v = list(walk(jload(p), "main")); check("smoothboot threadCount.main", v[0] if v else None, 3)
def f_modmenu(p):
    h = sorted(jload(p).get("hidden_mods", [])); w = sorted(["minecraft","caffeineconfig","fabric-language-kotlin"])
    (ok if h == w else bad)(f"modmenu hidden_mods {h}")
def f_iris(p):
    d = props(p); check("iris enableShaders", d.get("enableShaders"), "false"); check("iris maxShadowRenderDistance", d.get("maxShadowRenderDistance"), 4)
def f_rrp(p): check("rrp threads", props(p).get("threads"), 2)
def f_indium(p):
    d = props(p)
    for k, v in (("ambient-occlusion-mode","vanilla"),("always-tesselate-blocks","false"),("debug-compare-lighting","false"),("fix-exterior-vertex-lighting","true"),("fix-smooth-lighting-offset","true"),("fix-luminous-block-ambient-occlusion","false")): check(f"indium {k}", d.get(k), v)
def f_mf(p):
    d = props(p)
    for k in ("dynamic_resources","remove_spawn_chunks","faster_item_rendering","deduplicate_location","clear_fabric_mapping_tables","clear_mixin_classinfo"):
        v = next((val for key, val in d.items() if key == k or key.endswith("." + k)), None)
        check(f"modernfix mixin {k}", v, "true")
def f_bes(p):
    d = props(p); check("enhanced_bes bell_ao", d.get("bell_ao"), "false"); check("enhanced_bes experimental_chests", d.get("experimental_chests"), "false")
def f_cull(p):
    d = tomlload(p); check("cull-less-leaves enabled", d.get("enabled"), "true"); check("cull-less-leaves depth", d.get("depth"), 4)
def f_more(p): check("moreculling leavesCullingDepth", tomlload(p).get("leavesCullingDepth"), 4)
def f_c2me(p):
    v = list(walk(tomlload(p), "maxViewDistance")); check("c2me maxViewDistance", v[0] if v else None, 12)
def f_opts(p):
    d = dict(l.split(":", 1) for l in p.read_text(encoding="utf-8").splitlines() if ":" in l)
    for k, v in (("renderDistance",4),("renderClouds",'"fast"'),("prioritizeChunkUpdates",0),("guiScale",3),("entityDistanceScaling","0.5"),("mipmapLevels",0),("biomeBlendRadius",0),("ao",0),("entityShadows","false"),("darkMojangStudiosBackground","true"),("skipMultiplayerWarning","true"),("joinedFirstServer","true"),("advancedItemTooltips","true")):
        if k in d: check(f"options.txt {k}", d.get(k), v)
    check("options.txt snooperEnabled", d.get("snooperEnabled"), "false")
def f_credits(p):
    t = p.read_text(encoding="utf-8")
    (ok if "Android Optimized 4.0.0" in t else bad)("credits main_menu text 'Android Optimized 4.0.0'")
    (ok if "modrinth.com/modpack/android-optimized" in t else bad)("credits Modrinth link")
    (ok if "Screenshot (4K) — F9" in t else bad)("credits pause_menu 'Screenshot (4K) — F9'")
    (bad if "isxander-main-menu-credits.fabrishot" in t else ok)("credits pause_menu has no translate key")

for name, fn in [("midnightcontrols.json",f_midnight),("debugify-descriptions.json",f_desc),("sodium-options.json",f_sodium),("debugify.json",f_debugify),("entityculling.json",f_entity),("smoothboot.json",f_smooth),("modmenu.json",f_modmenu),("iris.properties",f_iris),("rrp.properties",f_rrp),("indium-renderer.properties",f_indium),("modernfix-mixins.properties",f_mf),("enhanced_bes.properties",f_bes),("cull-less-leaves.toml",f_cull),("moreculling.toml",f_more),("c2me.toml",f_c2me),("options.txt",f_opts),("isxander-main-menu-credits.json",f_credits)]:
    run(name, fn)
print(f"\n{fails} problem(s)"); sys.exit(1 if fails else 0)
