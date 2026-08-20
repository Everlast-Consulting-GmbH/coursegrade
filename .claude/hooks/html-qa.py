#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lektions-QA als PostToolUse-Hook.

Prueft jede geschriebene HTML-Datei dieses Kurses auf die Fehler, die beim
Bauen von Kursseiten immer wieder auftreten, und meldet sie mit Exit-Code 2
an den Agenten zurueck.

Statisch (ohne Browser):
  GEDANKENSTRICH  em-dash oder en-dash im Text
  GUARD           Zeilenumbruch-Guard fehlt, ist veraltet oder enthaelt
                  ein literales geschuetztes Leerzeichen statt \\u00A0
  RAHMEN          Topbar, Badge oder Footer aus course.config.json fehlt

Gerendert (Headless Chrome, drei Breiten):
  EINWORT   Zeile mit nur einem Wort
  KURZ      Heading-Zeile unter drei Woertern
  TREPPE    letzte Zeile fuellt unter 30 Prozent der Breite
  DELLE     Zeile mittendrin faellt unter 62 Prozent
  WAISE     letztes Element einer Chip-, Karten- oder Button-Reihe steht
            allein in der letzten Zeile

Der Hook sieht nur den Startzustand interaktiver Demos. Umschalter, Regler
und Akkordeons zusaetzlich von Hand in allen Zustaenden pruefen, siehe
.claude/references/qa-zustaende.py

Aufruf als Hook: JSON auf stdin. Aufruf von Hand: html-qa.py <datei.html>
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

BREITEN = [1440, 1024, 620]

CHROME_KANDIDATEN = [
    os.environ.get("CHROME_BIN", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
]

REPORTER = r"""
<script>
setTimeout(function(){
  var SKIP=/^(SCRIPT|STYLE|SVG|PATH|CIRCLE|LINE|POLYLINE|RECT|CODE|PRE|IFRAME|VIDEO|IMG|INPUT|TEXTAREA|SELECT|OPTION)$/;
  var out=[];

  /* ---- 1. Zeilenumbruch ---- */
  function cands(){
    var res=[],all=document.body.querySelectorAll("*");
    for(var i=0;i<all.length;i++){var el=all[i];
      if(SKIP.test(el.tagName))continue;
      if(el.getAttribute("data-guard")==="off")continue;
      if(el.closest(".topbar")||el.closest(".site-footer"))continue;
      if(el.textContent.trim().length<24)continue;
      if(getComputedStyle(el).display==="inline")continue;
      var hasText=false,hasBlock=false;
      for(var c=0;c<el.childNodes.length;c++){var n=el.childNodes[c];
        if(n.nodeType===3&&n.nodeValue.trim())hasText=true;
        if(n.nodeType===1&&!SKIP.test(n.tagName)){var d=getComputedStyle(n).display;
          if(d!=="inline"&&d!=="inline-block"&&d!=="contents")hasBlock=true;}}
      if(hasText&&!hasBlock)res.push(el);}
    return res;
  }
  function lines(el){
    var w=[],tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,null),n;
    while((n=tw.nextNode())){ if(!n.nodeValue.trim())continue;
      var t=n.nodeValue,s=-1;
      for(var c=0;c<=t.length;c++){var sp=c===t.length||/[\s ]/.test(t[c]);
        if(!sp&&s===-1)s=c;
        if(sp&&s!==-1){var r=document.createRange();r.setStart(n,s);r.setEnd(n,c);
          var rc=r.getBoundingClientRect(); if(rc.width||rc.height)w.push({top:Math.round(rc.top),l:rc.left,r:rc.right}); s=-1;}}}
    var ls=[];
    for(var i=0;i<w.length;i++){var last=ls[ls.length-1];
      if(last&&Math.abs(last.top-w[i].top)<=3){last.n++;last.r=w[i].r;}
      else ls.push({top:w[i].top,n:1,l:w[i].l,r:w[i].r});}
    return ls;
  }
  var els=cands();
  for(var i=0;i<els.length;i++){
    var el=els[i],ls=lines(el); if(ls.length<2)continue;
    var isH=/^H[1-6]$/.test(el.tagName);
    var min=Infinity,widest=0;
    for(var k=0;k<ls.length;k++){min=Math.min(min,ls[k].n);widest=Math.max(widest,ls[k].r-ls[k].l);}
    var last=ls[ls.length-1], ratio=widest?(last.r-last.l)/widest:1;
    var mid=1;
    for(var m=0;m<ls.length-1;m++) mid=Math.min(mid,widest?(ls[m].r-ls[m].l)/widest:1);
    var counts=ls.map(function(x){return x.n;}).join(",");
    var txt=el.textContent.trim().replace(/\s+/g," ").slice(0,58);
    if(min<2) out.push("EINWORT ["+counts+"] "+txt);
    else if(isH&&min<3) out.push("KURZ    ["+counts+"] "+txt);
    else if(ratio<0.3) out.push("TREPPE  ["+Math.round(ratio*100)+"%] "+txt);
    else if(mid<0.62) out.push("DELLE   ["+Math.round(mid*100)+"%] "+txt);
  }

  /* ---- 2. Waisen-Element in Chip-, Button- und Kartenreihen ---- */
  var boxes=document.body.querySelectorAll("*");
  for(var b=0;b<boxes.length;b++){
    var box=boxes[b];
    var disp=getComputedStyle(box).display;
    if(disp!=="flex"&&disp!=="grid")continue;
    // Bewusst gesetzte Diagramm-Layouts (z.B. Kreuz, Pyramide) ausnehmen:
    // dort ist eine einelementige Zeile die Aussage, keine Waise.
    if(box.getAttribute("data-qa")==="layout")continue;
    var kids=[];
    for(var c2=0;c2<box.children.length;c2++){
      var kid=box.children[c2];
      if(SKIP.test(kid.tagName))continue;
      var r2=kid.getBoundingClientRect();
      if(!r2.width||!r2.height)continue;
      if(getComputedStyle(kid).position==="absolute")continue;
      /* Mitte statt Oberkante, sonst sind zentrierte Grid-Zeilen falsch positiv */
      kids.push({el:kid,top:Math.round(r2.top + r2.height / 2)});
    }
    if(kids.length<3)continue;
    var rows=[];
    for(var k2=0;k2<kids.length;k2++){
      var lr=rows[rows.length-1];
      if(lr&&Math.abs(lr.top-kids[k2].top)<=10) lr.n++;
      else rows.push({top:kids[k2].top,n:1});
    }
    if(rows.length<2)continue;
    var maxRow=0;
    for(var r3=0;r3<rows.length;r3++) maxRow=Math.max(maxRow,rows[r3].n);
    if(maxRow<2)continue;                       /* echte Einspalter sind ok */
    if(rows[rows.length-1].n!==1)continue;
    var cls=box.className||box.tagName.toLowerCase();
    var letzte=kids[kids.length-1].el.textContent.trim().replace(/\s+/g," ").slice(0,34);
    out.push("WAISE   ["+kids.length+" Elemente, letzte Reihe 1] ."+cls+" -> "+letzte);
  }

  var pre=document.createElement("pre"); pre.id="qa";
  pre.textContent = out.length ? out.join("\n") : "SAUBER";
  document.body.appendChild(pre);
},2200);
</script>
"""


def chrome_pfad():
    for kandidat in CHROME_KANDIDATEN:
        if not kandidat:
            continue
        if os.path.isabs(kandidat) and os.access(kandidat, os.X_OK):
            return kandidat
        gefunden = shutil.which(kandidat)
        if gefunden:
            return gefunden
    return ""


def projekt_wurzel(pfad):
    """Wurzel ist CLAUDE_PROJECT_DIR, sonst der naechste Ordner mit .claude darin."""
    aus_env = os.environ.get("CLAUDE_PROJECT_DIR", "")
    if aus_env and os.path.isdir(aus_env):
        return os.path.realpath(aus_env)
    ordner = os.path.dirname(os.path.realpath(pfad))
    while True:
        if os.path.isdir(os.path.join(ordner, ".claude")):
            return ordner
        eltern = os.path.dirname(ordner)
        if eltern == ordner:
            return ""
        ordner = eltern


def rahmen_soll(wurzel):
    """Topbar-, Badge- und Footer-Text aus course.config.json lesen.

    Fehlt die Datei, ist der Kurs noch nicht eingerichtet: dann wird der
    Rahmen nicht geprueft, statt mit erfundenen Erwartungen zu melden.
    """
    datei = os.path.join(wurzel, "course.config.json")
    if not os.path.exists(datei):
        return []
    try:
        with open(datei, encoding="utf-8") as f:
            cfg = json.load(f)
    except Exception:
        return []
    rahmen = cfg.get("frame") or {}
    soll = []
    for schluessel, name in (("topbarLeft", "Topbar links"),
                             ("topbarBadge", "Badge rechts"),
                             ("footer", "Footer")):
        wert = (rahmen.get(schluessel) or "").strip()
        if wert:
            soll.append((wert, name))
    return soll


def statisch(h, guard_soll, rahmen):
    fehler = []
    body = h.split("<body", 1)[-1]
    ohne_code = re.sub(r"<(script|style)[\s\S]*?</\1>", "", body)
    for treffer in re.findall(r"[^\n]*[–—][^\n]*", ohne_code):
        fehler.append("GEDANKENSTRICH  " + treffer.strip()[:70])
    if guard_soll and guard_soll not in h:
        fehler.append("GUARD   Zeilenumbruch-Guard fehlt oder weicht von no-orphans.js ab")
    if "\u00a0" in h:
        fehler.append("GUARD   literales geschuetztes Leerzeichen im Quelltext, muss \\u00A0 sein")
    for wert, name in rahmen:
        if wert not in h:
            fehler.append("RAHMEN  %s fehlt: erwartet \"%s\"" % (name, wert))
    return fehler


def gerendert(chrome, pfad, h):
    tmp = tempfile.NamedTemporaryFile(
        mode="w", suffix=".html", delete=False,
        dir=os.path.dirname(pfad), encoding="utf-8", prefix=".qa-hook-")
    inhalt = re.sub(r"<video[^>]*>\s*</video>", "", h)
    tmp.write(inhalt.replace("</body>", REPORTER + "</body>"))
    tmp.close()
    fehler = []
    try:
        for breite in BREITEN:
            try:
                dom = subprocess.run(
                    [chrome, "--headless", "--disable-gpu", "--no-sandbox",
                     "--window-size=%d,1000" % breite,
                     "--virtual-time-budget=7000", "--dump-dom",
                     "file://" + tmp.name],
                    capture_output=True, text=True, timeout=60).stdout
            except Exception as e:
                return ["QA      Chrome-Pruefung nicht moeglich: %s" % e]
            m = re.search(r'<pre id="qa">([\s\S]*?)</pre>', dom)
            if not m:
                continue
            text = m.group(1)
            for ent, zeichen in (("&lt;", "<"), ("&gt;", ">"), ("&amp;", "&"), ("&quot;", '"')):
                text = text.replace(ent, zeichen)
            if text.strip() == "SAUBER":
                continue
            for zeile in text.strip().split("\n"):
                eintrag = "%s  (bei %dpx)" % (zeile, breite)
                if eintrag not in fehler:
                    fehler.append(eintrag)
    finally:
        os.unlink(tmp.name)
    return fehler


def main():
    if len(sys.argv) > 1:
        pfad = sys.argv[1]
    else:
        try:
            daten = json.load(sys.stdin)
        except Exception:
            return 0
        ti = daten.get("tool_input") or {}
        tr = daten.get("tool_response") or {}
        pfad = tr.get("filePath") or ti.get("file_path") or ""

    if not pfad.endswith(".html"):
        return 0
    if not os.path.exists(pfad):
        return 0

    wurzel = projekt_wurzel(pfad)
    if not wurzel:
        return 0
    # Nur Dateien innerhalb des Kurses pruefen, nie fremde HTML anderer Projekte
    if not os.path.realpath(pfad).startswith(wurzel + os.sep):
        return 0

    name = os.path.basename(pfad)
    if name.startswith(".") or name.startswith("state-") or name.startswith("qa-"):
        return 0
    # Vorlagen und Beispiele des Templates selbst nicht als Kursseite pruefen
    rel = os.path.relpath(os.path.realpath(pfad), wurzel)
    if rel.split(os.sep)[0] in ("node_modules", ".git"):
        return 0

    guard_soll = ""
    guard_datei = os.path.join(wurzel, ".claude", "references", "no-orphans.js")
    if os.path.exists(guard_datei):
        with open(guard_datei, encoding="utf-8") as f:
            guard_soll = f.read().strip()

    with open(pfad, encoding="utf-8") as f:
        h = f.read()

    # Die Vorlage in templates/ traegt bewusst die neutralen Platzhalter-Texte
    # und wird deshalb nicht gegen die Rahmen-Texte des Kurses geprueft.
    rahmen = [] if rel.split(os.sep)[0] == "templates" else rahmen_soll(wurzel)

    fehler = statisch(h, guard_soll, rahmen)

    chrome = chrome_pfad()
    if chrome:
        fehler += gerendert(chrome, pfad, h)
    else:
        fehler.append("QA      Kein Chrome gefunden, gerenderte Pruefung uebersprungen. "
                      "CHROME_BIN setzen oder Chrome installieren.")

    if not fehler:
        return 0

    sys.stderr.write(
        "Lektions-QA hat %d Problem(e) in %s gefunden. Bitte beheben, bevor die Datei "
        "als fertig gilt:\n\n%s\n\nRegeln dazu stehen in AGENTS.md und "
        "course-standards/AGENTS.md.\n"
        % (len(fehler), name, "\n".join("  " + f for f in fehler[:25])))
    return 2


if __name__ == "__main__":
    sys.exit(main())
