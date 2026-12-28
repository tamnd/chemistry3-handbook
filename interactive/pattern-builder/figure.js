/* P1, chapter 4: the mass spectrum of a molecule with atoms of chlorine and bromine; see figure.yaml. The colours are those
   of the chapter (figs/P1/_p1_04.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("pattern-builder", (function () {
  var W = 400, H = 228, X0 = 40, X1 = 386, YB = 190, YT = 34, KEY = "#2B6CB0";
  var CL = [[35, 34.96885, 0.758], [37, 36.9659, 0.242]], BR = [[79, 78.91834, 0.5065], [81, 80.91629, 0.4935]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function add(parts, atom) {              // one more atom: every line splits in two
    var i, out = [];
    for (i = 0; i <= parts.length; i++) out.push((i < parts.length ? parts[i] * atom[0][2] : 0) + (i ? parts[i - 1] * atom[1][2] : 0));
    return out;
  }
  function pattern(v) {
    var parts = [1], i;
    for (i = 0; i < v.cl; i++) parts = add(parts, CL);
    for (i = 0; i < v.br; i++) parts = add(parts, BR);
    return parts;
  }
  function mean(atom) { return atom[0][1] * atom[0][2] + atom[1][1] * atom[1][2]; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.cl + v.br, parts = pattern(v), best = parts.indexOf(Math.max.apply(null, parts));
      return {
        lines: n ? parts.length : 0,
        top: n ? 35 * v.cl + 79 * v.br + 2 * best : 0,
        mean: v.cl * mean(CL) + v.br * mean(BR),
        say: n === 0 ? "none" : n === 1 ? "one" : best === 0 ? "light" : "middle",
      };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", parts = pattern(v), low = 35 * v.cl + 79 * v.br, step = (X1 - X0) / 9, x, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 20, 40, 60, 80].forEach(function (p) {
        y = t.f2(YB - p * (YB - YT) / 80);
        if (p) out.push('<line class="grid" x1="' + X0 + '" y1="' + y + '" x2="' + X1 + '" y2="' + y + '"/>');
        out.push(text("num", X0 - 6, y + 4, p, "end"));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + YB + '" x2="' + X1 + '" y2="' + YB + '"/>');
      if (m.lines) parts.forEach(function (p, i) {
        x = t.f2(X0 + (i + 1) * step);
        y = t.f2(YB - 100 * p * (YB - YT) / 80);
        out.push('<line x1="' + x + '" y1="' + YB + '" x2="' + x + '" y2="' + y + '" stroke-width="5" ' + ink("stroke", KEY) + "/>");
        out.push(text("num", x, y - 5, (100 * p).toFixed(1)));
        out.push(text("num", x, YB + 15, low + 2 * i));
      });
      out.push(text("lab", X0 - 26, 16, vi ? "phần trăm phân tử" : "percent of the molecules", "start"));
      out.push(text("lab", X1, YB + 32, vi ? "số khối của phân tử" : "mass number of the molecule", "end"));
      return decimals(out.join(""), t);
    },
  };
})());
