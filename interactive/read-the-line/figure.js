/* F5, chapter 11: a line of SMILES, one sign after the other, by the six rules of the card. The places of the atoms are those
   of structures/menthol.yaml and structures/caffeine.yaml. The still twin is figs/F5/f5-11-reading.py. */
chbFigure("read-the-line", (function () {
  var W = 460, H = 330, BLUE = "#1D4ED8", LOST = "#B45309";
  var ALL = [
    { line: "CC(C)C1CCC(C)CC1O", scale: 50, at: [[-1.3, 1.5], [-1.3, 0.5], [-2.17, 0], [-0.43, 0], [0.43, 0.5], [1.3, 0], [1.3, -1],
      [2.17, -1.5], [0.43, -1.5], [-0.43, -1], [-1.3, -1.5]] },
    { line: "Cn1cnc2c1c(=O)n(C)c(=O)n2C", scale: 48, at: [[1.79, -1.76], [1.48, -0.81], [2.07, 0], [1.48, 0.81], [0.53, 0.5],
      [0.53, -0.5], [-0.34, -1], [-0.34, -2], [-1.2, -0.5], [-2.07, -1], [-1.2, 0.5], [-2.07, 1], [-0.34, 1], [-0.34, 2]] },
  ];

  function walk(line) {
    var s = { atoms: [], bonds: [], pile: [], waits: {}, last: 0, order: 1, read: 0, say: "start" }, out = [];
    function keep() { out.push(JSON.parse(JSON.stringify(s))); }
    keep();
    line.split("").forEach(function (sign) {
      if (sign === "(") { s.pile.push(s.last); s.say = "open"; } else if (sign === ")") { s.last = s.pile.pop(); s.say = "close"; } else if (sign === "=") {
        s.order = 2;
        s.say = "double";
      } else if (/\d/.test(sign)) {
        if (s.waits[sign]) { s.bonds.push([s.waits[sign], s.last, s.order]); delete s.waits[sign]; s.say = "second"; } else { s.waits[sign] = s.last; s.say = "first"; }
        s.order = 1;
      } else {
        s.atoms.push(sign.toUpperCase());
        if (s.last) s.bonds.push([s.last, s.atoms.length, s.order]);
        s.last = s.atoms.length;
        s.order = 1;
        s.say = "letter";
      }
      s.read += 1;
      keep();
    });
    out[out.length - 1].say = "done";
    return out;
  }
  var STATES = ALL.map(function (m) { return walk(m.line); });
  function state(v) { var a = STATES[v.which - 1]; return a[Math.min(v.read, a.length - 1)]; }
  function hue(what, colour) { return what + ":color-mix(in srgb, " + colour + " 76%, var(--ink, #1a1a1a))"; }
  function text(x, y, words, size, more) { return '<text x="' + x + '" y="' + y + '" font-size="' + size + '" fill="currentColor"' + (more || "") + ">" + words + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = state(v);
      return { atoms: s.atoms.length, bonds: s.bonds.length, pile: s.pile.length, waits: Object.keys(s.waits).length, say: s.say };
    },
    draw: function (v, m, t) {
      var mol = ALL[v.which - 1], s = state(v), vi = t.lang === "vi", n = mol.line.length, w = Math.min(24, 440 / n), x0 = (W - w * n) / 2;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      mol.line.split("").forEach(function (sign, i) {
        var x = x0 + w * i;
        out.push('<rect x="' + t.f2(x) + '" y="14" width="' + t.f2(w) + '" height="28" stroke="currentColor" stroke-width="0.8" fill="' + (i < s.read ? BLUE : "none") + '" fill-opacity="0.2"/>' +
          text(t.f2(x + w / 2), 33, sign, 15, ' font-family="monospace" text-anchor="middle"'));
      });
      var edge = t.f2(x0 + w * s.read);
      out.push('<path d="M' + edge + ' 8V48" stroke-width="3" style="' + hue("stroke", BLUE) + '"/>');
      var at = mol.at.map(function (p) { return [136 + mol.scale * p[0], 188 - mol.scale * p[1]]; });
      s.bonds.forEach(function (b) {
        var p = at[b[0] - 1], q = at[b[1] - 1], d = Math.hypot(q[0] - p[0], q[1] - p[1]);
        (b[2] === 2 ? [-3, 3] : [0]).forEach(function (k) {
          var dx = -k * (q[1] - p[1]) / d, dy = k * (q[0] - p[0]) / d;
          out.push('<path d="M' + t.f2(p[0] + dx) + " " + t.f2(p[1] + dy) + "L" + t.f2(q[0] + dx) + " " + t.f2(q[1] + dy) + '" stroke="currentColor" stroke-width="2"/>');
        });
      });
      var waiting = Object.keys(s.waits).map(function (k) { return s.waits[k]; });
      s.atoms.forEach(function (a, i) {
        var p = at[i], here = i + 1 === s.last, held = waiting.indexOf(i + 1) >= 0, r = 16, c = 'cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + r + '"';
        out.push("<circle " + c + ' class="bg"/><circle ' + c + ' fill="' + (here ? BLUE : held ? LOST : "none") + '" fill-opacity="0.22" stroke-width="' + (here || held ? 2.6 : 1.2) + '" style="' +
          (here || held ? hue("stroke", here ? BLUE : LOST) : "stroke:currentColor") + '"/>');
        out.push('<text x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 5) + '" font-size="' + (i < 9 ? 13 : 12) + '" text-anchor="middle" fill="currentColor">' + (i + 1) + "&#160;" + a + "</text>");
      });
      var x = 276, waits = Object.keys(s.waits).map(function (k) { return k + ": " + (vi ? "nguyên tử " : "atom ") + s.waits[k]; });
      out.push(text(x, 84, (vi ? "Ngón tay: " : "The finger: ") + (s.last ? (vi ? "nguyên tử " : "atom ") + s.last : (vi ? "chưa có" : "nowhere yet")), 14, ' style="' + hue("fill", BLUE) + '"'));
      out.push(text(x, 112, vi ? "Chữ số đang chờ:" : "Digits that wait:", 14));
      (waits.length ? waits : [vi ? "không có" : "none"]).forEach(function (words, i) { out.push(text(x + 14, 132 + 19 * i, words, 14, waits.length ? ' style="' + hue("fill", LOST) + '"' : "")); });
      out.push(text(x, 184, vi ? "Chồng số:" : "The pile:", 14));
      out.push('<path d="M' + x + ' 262H400" stroke="currentColor" stroke-width="1.5"/>');
      s.pile.forEach(function (a, i) {
        var y = 238 - 26 * i;
        out.push('<rect x="' + (x + 12) + '" y="' + y + '" width="100" height="23" fill="' + BLUE + '" fill-opacity="0.12" stroke="currentColor" stroke-width="1"/>' + text(x + 62, y + 16, (vi ? "nguyên tử " : "atom ") + a, 13, ' text-anchor="middle"'));
      });
      if (!s.pile.length) out.push(text(x + 62, 253, vi ? "rỗng" : "empty", 14, ' text-anchor="middle"'));
      return out.join("");
    },
  };
})());
