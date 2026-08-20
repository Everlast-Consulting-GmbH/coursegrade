#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Screenshots aller interaktiven Zustaende einer Lektion.

Der QA-Hook und qa-umbruch.sh sehen nur den Startzustand einer Demo. Alles, was
erst nach einem Klick sichtbar wird, faellt dort nicht auf. Dieses Skript klickt
jeden gefundenen Umschalter durch und legt von jedem Zustand einen Screenshot ab.

    python3 .claude/references/qa-zustaende.py <lektion.html> [ziel-ordner]

Gefunden werden Umschalter-Gruppen automatisch: jedes Element, das mindestens
zwei sichtbare, klickbare Kinder hat (Chips, Tabs, Segmente, Knopfreihen). Die
Suche laesst sich per data-Attribut steuern:

    data-qa-group   am Container   diese Gruppe ausdruecklich mitnehmen
    data-qa-skip    am Container   diese Gruppe auslassen
    data-qa-shot    an einem Element   dieses Element statt der Gruppe fotografieren

Voraussetzung: playwright. Fehlt es, sagt das Skript, wie es installiert wird.
"""

import os
import re
import sys

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.stderr.write(
        "playwright fehlt. Installation:\n"
        "  python3 -m pip install playwright\n"
        "  python3 -m playwright install chromium\n")
    sys.exit(1)

KLICKBAR = "button, [role=tab], [role=button], .chip, .seg-b, .tab, summary"

# Gruppen finden: Container mit mindestens zwei sichtbaren klickbaren Kindern.
FINDE_GRUPPEN = """
() => {
  const sichtbar = el => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none';
  };
  const treffer = [];
  const alle = document.querySelectorAll('*');
  for (const box of alle) {
    if (box.hasAttribute('data-qa-skip')) continue;
    if (box.closest('.topbar') || box.closest('.site-footer')) continue;
    const kinder = Array.from(box.children).filter(k =>
      sichtbar(k) && (k.matches(KLICKBAR_SEL) || k.querySelector(KLICKBAR_SEL)));
    if (kinder.length < 2) continue;
    // Nur die unterste Ebene nehmen: enthaelt ein Kind selbst eine Gruppe, ueberspringen
    if (kinder.some(k => Array.from(k.children).filter(x =>
        sichtbar(x) && x.matches(KLICKBAR_SEL)).length >= 2)) continue;
    box.setAttribute('data-qa-id', 'g' + treffer.length);
    treffer.push({ id: 'g' + treffer.length, anzahl: kinder.length,
                   klasse: (box.className || box.tagName).toString().split(' ')[0] });
  }
  return treffer;
}
""".replace("KLICKBAR_SEL", repr(KLICKBAR))

SICHTBAR_MACHEN = """
() => { document.querySelectorAll('.fade-up').forEach(e => e.classList.add('in','visible')); }
"""


def ziel_element(page, gruppen_id):
    """Was fotografiert wird: der markierte Bereich, sonst die umgebende Sektion."""
    handle = page.query_selector('[data-qa-id="%s"]' % gruppen_id)
    if not handle:
        return None
    sektion = handle.evaluate_handle(
        "el => el.closest('[data-qa-shot]') || el.closest('section') || el.parentElement")
    return sektion.as_element()


def main():
    if len(sys.argv) < 2:
        sys.stderr.write("Aufruf: qa-zustaende.py <lektion.html> [ziel-ordner]\n")
        return 1
    lektion = os.path.abspath(sys.argv[1])
    out = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(
        os.path.dirname(lektion), "qa-zustaende")
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        if f.endswith(".png"):
            os.remove(os.path.join(out, f))

    # Videos raus: sie halten den Headless-Renderer auf und aendern das Layout nicht
    quelle = open(lektion, encoding="utf-8").read()
    quelle = re.sub(r"<video[^>]*>\s*</video>", "", quelle)
    tmp = os.path.join(os.path.dirname(lektion), ".pw-tmp.html")
    open(tmp, "w", encoding="utf-8").write(quelle)

    bilder = []
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for breite in (1440, 620):
                page = browser.new_page(viewport={"width": breite, "height": 1200},
                                        device_scale_factor=2)
                page.goto("file://" + tmp)
                page.wait_for_timeout(2200)
                page.evaluate(SICHTBAR_MACHEN)
                page.wait_for_timeout(400)

                gruppen = page.evaluate(FINDE_GRUPPEN)
                if not gruppen:
                    print("Keine Umschalter-Gruppen gefunden bei %dpx." % breite)

                for g in gruppen:
                    sel = '[data-qa-id="%s"] > *' % g["id"]
                    for i in range(g["anzahl"]):
                        page.eval_on_selector_all(
                            sel,
                            "(els, i) => { const e = els[i]; "
                            "const k = e.matches('button,summary,[role=tab]') ? e "
                            ": (e.querySelector('button,summary,[role=tab]') || e); "
                            "k.dispatchEvent(new MouseEvent('click', {bubbles:true})); }",
                            i)
                        page.wait_for_timeout(650)
                        el = ziel_element(page, g["id"])
                        if not el:
                            continue
                        name = "%s-%s-zustand%d-%d.png" % (g["id"], g["klasse"], i, breite)
                        try:
                            el.screenshot(path=os.path.join(out, name))
                            bilder.append(name)
                        except Exception as e:
                            print("Screenshot fehlgeschlagen (%s): %s" % (name, e))
                page.close()
            browser.close()
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)

    if bilder:
        print("%d Screenshots in %s:" % (len(bilder), out))
        print("\n".join("  " + b for b in sorted(bilder)))
        print("\nDie Bilder jetzt wirklich ansehen. Haeufigste Fundstelle: "
              "Kartentitel in schmalen Spalten und Felder, die beim Umschalten "
              "nicht mitwechseln.")
    else:
        print("Keine Zustands-Screenshots erzeugt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
