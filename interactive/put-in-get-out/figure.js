/* S14, chapter 1: 2 H2 + O2 -> 2 H2O, one bond at a time, with a pile for the energy that goes in and one for the energy that
   comes out. The numbers are in figure.yaml. The still twin is figs/S14/s14-01-bill-of-water.py. */
chbFigure("put-in-get-out", (function () {
  var W = 400, H = 218, PUSH = "#B3471B", PULL = "#1D4ED8", MARK = "#0F6868", RED = "#BE123C";
  var HH = 4.52, OO = 5.17, OH = 4.80, BASE = 184, UNIT = 7.6;
  // the places of the six atoms; each oxygen stands beside the two hydrogen atoms that it will hold
  var P = { a: [34, 66], b: [34, 142], c: [214, 66], d: [214, 142], p: [92, 104], q: [156, 104] };
  var BROKEN = [["a", "b", 1], ["c", "d", 1], ["p", "q", 2]], MADE = [["p", "a", 1], ["p", "b", 1], ["q", "c", 1], ["q", "d", 1]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function bond(b, hex, gone) {
    var p = P[b[0]], q = P[b[1]], n = Math.hypot(q[0] - p[0], q[1] - p[1]), u = -(q[1] - p[1]) / n, v = (q[0] - p[0]) / n, out = "", k, s;
    for (k = 0; k < b[2]; k++) {
      s = (k - (b[2] - 1) / 2) * 7;
      out += '<line stroke-width="' + (gone ? 1 : 3) + '"' + (gone ? ' stroke-dasharray="2 5" stroke-opacity="0.6"' : "") + " " + ink("stroke", hex) + ' x1="' + (p[0] + s * u).toFixed(1) +
        '" y1="' + (p[1] + s * v).toFixed(1) + '" x2="' + (q[0] + s * u).toFixed(1) + '" y2="' + (q[1] + s * v).toFixed(1) + '"/>';
    }
    return out;
  }
  function pile(x, n, price, hex, from) {
    var out = "", y = from, i;
    for (i = 0; i < n; i++) {
      out += '<rect fill="' + hex + '" fill-opacity="0.25" stroke-width="1" ' + ink("stroke", hex) + ' x="' + (x - 20) + '" y="' + (y - price * UNIT).toFixed(1) + '" width="40" height="' + (price * UNIT).toFixed(1) + '"/>';
      y -= price * UNIT;
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.step, paid = Math.min(n, 2) * HH + (n > 2 ? OO : 0), got = Math.max(n - 3, 0) * OH;
      return { paid: paid, got: got, more: got - paid, say: n === 0 ? "start" : n < 3 ? "breaking" : n === 3 ? "single" : n < 7 ? "making" : "done" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", n = v.step, i, k, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 3; i++) out.push(bond(BROKEN[i], i < n ? PUSH : MARK, i < n));
      for (i = 0; i < n - 3; i++) out.push(bond(MADE[i], MARK, false));
      for (k in P) {
        var oxygen = k === "p" || k === "q";
        out.push('<circle fill="var(--paper, #fff)" stroke-width="1.5" ' + ink("stroke", oxygen ? RED : "#6B7280") + ' cx="' + P[k][0] + '" cy="' + P[k][1] + '" r="' + (oxygen ? 17 : 13) + '"/>');
        out.push(text("lab", P[k][0], P[k][1] + 4.5, oxygen ? "O" : "H"));
      }
      [0, 5, 10, 15, 20].forEach(function (e) {
        y = BASE - e * UNIT;
        out.push('<line class="grid" x1="276" y1="' + y + '" x2="392" y2="' + y + '"/>' + text("num", 270, y + 3.5, t.num(e, 0), "end"));
      });
      out.push(text("num", 270, 20, "eV", "end"));
      out.push(pile(306, Math.min(n, 2), HH, PUSH, BASE) + (n > 2 ? pile(306, 1, OO, PUSH, BASE - 2 * HH * UNIT) : "") + pile(362, Math.max(n - 3, 0), OH, PULL, BASE));
      out.push('<line class="axis" x1="276" y1="' + BASE + '" x2="392" y2="' + BASE + '"/>');
      out.push(text("lab", 306, BASE + 16, vi ? "đưa vào" : "put in") + text("lab", 362, BASE + 16, vi ? "thu được" : "got out"));
      return out.join("");
    },
  };
})());
