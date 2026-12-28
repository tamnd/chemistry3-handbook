/* S14, chapter 5: two elements that the reader chooses, the cloud of the shared pair between them, and below it the scale of
   the electronegativities, where the distance of the two marks is the difference. */
chbFigure("choose-a-bond", (function () {
  var W = 420, H = 230, PLUS = "#BE123C", MINUS = "#1D4ED8", X0 = 40, UNIT = 106;
  var ROW = [["Na", 0.93], ["Li", 0.98], ["Mg", 1.31], ["Al", 1.61], ["Si", 1.90], ["H", 2.20], ["C", 2.55], ["S", 2.58], ["I", 2.66],
    ["Br", 2.96], ["N", 3.04], ["Cl", 3.16], ["O", 3.44], ["F", 3.98]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(t, x, y, s, extra) {
    return '<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (extra || "") + ">" + s + "</text>";
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = Math.round(100 * Math.abs(ROW[v.a - 1][1] - ROW[v.b - 1][1])) / 100;
      return { diff: d, say: v.a <= 4 && v.b <= 4 ? "metals" : v.a === v.b ? "same" : d < 0.4 ? "near" : d <= 1.7 ? "polar" : "far" };
    },
    draw: function (v, m, t) {
      var p = ROW[v.a - 1], q = ROW[v.b - 1], lean = (q[1] - p[1]) / 3.05, y = 68, xa = 140, xb = 280, out = "";
      function at(chi) { return X0 + UNIT * (chi - 0.7); }
      out += '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<line class="stick" x1="' + xa + '" y1="' + y + '" x2="' + xb + '" y2="' + y + '"/>';
      [[36, 20], [24, 13], [12, 7]].forEach(function (r) {
        out += '<ellipse cx="' + t.f2(210 + 34 * lean) + '" cy="' + y + '" rx="' + r[0] + '" ry="' + r[1] + '" fill="' + MINUS + '" fill-opacity="0.25"/>';
      });
      [[xa, p[0]], [xb, q[0]]].forEach(function (z) {
        out += '<circle cx="' + z[0] + '" cy="' + y + '" r="23" fill="#ffffff" stroke="#1a1a1a"/>';
        out += text(t, z[0], y + 5, z[1], 'style="fill:#1a1a1a"');
      });
      if (m.diff > 0) {
        [[xa - 46, lean > 0], [xb + 46, lean < 0]].forEach(function (z) {
          out += text(t, z[0], y + 6, "\u03b4" + (z[1] ? "+" : "\u2212"), ink("fill", z[1] ? PLUS : MINUS));
        });
      }
      /* the scale, with one tick for each element of the row */
      var base = 172;
      out += '<line class="axis" x1="' + X0 + '" y1="' + base + '" x2="' + t.f2(at(4.1)) + '" y2="' + base + '"/>';
      ROW.forEach(function (e) {
        out += '<line class="tick" x1="' + t.f2(at(e[1])) + '" y1="' + (base - 4) + '" x2="' + t.f2(at(e[1])) + '" y2="' + (base + 4) + '"/>';
      });
      if (m.diff > 0) {
        out += '<line x1="' + t.f2(at(p[1])) + '" y1="' + base + '" x2="' + t.f2(at(q[1])) + '" y2="' + base + '" style="stroke:var(--accent, #0f6868);stroke-width:5"/>';
      }
      [[p, -1], [q, 1]].forEach(function (z) {
        var x = at(z[0][1]);
        out += '<circle cx="' + t.f2(x) + '" cy="' + base + '" r="5" style="fill:var(--accent, #0f6868)"/>';
        out += text(t, x, base + (z[1] < 0 ? -13 : 24), z[0][0] + " " + t.f2(z[0][1]));
      });
      out += text(t, W / 2, 222, t.lang === "vi" ? "độ âm điện" : "electronegativity");
      return decimals(out, t);
    },
  };
})());
