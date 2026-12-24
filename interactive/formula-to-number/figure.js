/* F4, chapter 5: from the counts of a formula to the number of rings and double bonds. The numbers are in figure.yaml.
   The still twin is figs/F4/f4-05-unsaturation-ledger.py. */
chbFigure("formula-to-number", (function () {
  var W = 420, H = 178, X = 16, MARK = "#0F6868", COUNT = "#B45309", MINUS = "#BE123C";
  // formulas of substances that the volume names, each with C, H, N and O as in its record in structures/
  var KNOWN = { "6-14-0-0": ["hexane", "hexane"], "6-12-0-0": ["cyclohexane, or hex-1-ene", "cyclohexane, hoặc hex-1-ene"],
    "8-10-4-2": ["caffeine", "caffeine"], "9-8-0-4": ["aspirin", "aspirin"], "13-18-0-2": ["ibuprofen", "ibuprofen"],
    "8-9-1-2": ["paracetamol", "paracetamol"], "20-30-0-1": ["retinol", "retinol"], "6-6-0-0": ["benzene", "benzene"],
    "10-16-0-0": ["limonene", "limonene"], "8-8-0-3": ["vanillin", "vanillin"], "2-6-0-1": ["ethanol", "ethanol"], "10-16-0-1": ["camphor", "camphor"],
    "18-36-0-2": ["stearic acid", "stearic acid"], "5-5-1-0": ["pyridine", "pyridine"], "1-4-0-0": ["methane", "methane"], "10-20-0-1": ["menthol", "menthol"] };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function box(x, w, hex, solid) {
    return '<rect stroke-width="1" fill-opacity="' + (solid ? 0.45 : 0.14) + '" ' + ink("fill", hex) + ' x="' + x.toFixed(1) + '" y="78" width="' + w.toFixed(1) +
      '" height="26"/><rect fill="none" stroke-width="1.2" ' + ink("stroke", hex) + ' x="' + x.toFixed(1) + '" y="78" width="' + w.toFixed(1) + '" height="26"/>';
  }
  function words(x, y, text, more) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y + '" ' + (more || "") + ">" + text + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var most = 2 * v.c + 2 + v.n, number = (most - v.h) / 2, whole = (most - v.h) % 2 === 0;
      return { most: most, number: number, say: number < 0 ? "over" : !whole ? "half" : number === 0 ? "full" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var u = (W - 2 * X) / Math.max(m.most, v.h, 24), name = KNOWN[[v.c, v.h, v.n, v.o].join("-")], x = X, k;
      var parts = [["C", v.c], ["H", v.h], ["N", v.n], ["O", v.o]].filter(function (p) { return p[1] > 0; }).map(function (p) {
        return p[0] + (p[1] > 1 ? '<tspan dy="4" font-size="70%">' + p[1] + '</tspan><tspan dy="-4">\u200b</tspan>' : "");
      });
      out.push('<text class="lab" x="' + X + '" y="34" font-size="140%">' + parts.join("") + "</text>");
      if (name) out.push(words(X + 170, 34, vi ? name[1] : name[0], ink("fill", MARK)));
      out.push(words(X, 68, vi ? "hydrogen có trong công thức" : "hydrogens in the formula", ink("fill", MARK)));
      out.push(box(X, u * Math.min(v.h, m.most), MARK, true));
      x += u * Math.min(v.h, m.most);
      if (m.number < 0) out.push(box(x, u * (v.h - m.most), MINUS, true));
      for (k = 0; k < Math.floor(m.number); k++) out.push(box(x + 2 * u * k, 2 * u, COUNT, false));
      if (m.say === "half" && m.number > 0) out.push(box(x + 2 * u * Math.floor(m.number), u, MINUS, false));
      out.push('<line class="axis" stroke-width="1" x1="' + X + '" y1="114" x2="' + (X + u * m.most).toFixed(1) + '" y2="114"/>');
      out.push(words(X, 130, (vi ? "nhiều nhất: " : "the most that fit: ") + m.most));
      out.push(words(X, 160, (vi ? "vòng + liên kết pi: " : "rings + extra bonds: ") + t.num(m.number, m.number % 1 ? 1 : 0),
        ink("fill", m.say === "over" || m.say === "half" ? MINUS : COUNT) + ' font-size="120%"'));
      return out.join("");
    },
  };
})());
