/* F3, chapter 1: the display D = c m + z of a balance, for a container of 30 g and the container with 50 g of powder. */
chbFigure("offset-and-factor", (function () {
  var W = 400, H = 256, READ = "#4C7391", MEAN = "#B3471B", LATER = "#8A5A00", X0 = 44, X1 = 380, Y0 = 200, Y1 = 26, LOW = -20, HIGH = 160;
  var EMPTY = 30, FULL = 80;

  function X(m) { return X0 + (X1 - X0) * m / 100; }
  function Y(d) { return Y0 - (Y0 - Y1) * (d - LOW) / (HIGH - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f(x) { return x.toFixed(2); }
  function text(c, x, y, s, anchor, colour) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (colour ? ' style="' + ink("fill", colour) + '"' : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour, more) {
    return '<line x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '" style="' + ink("stroke", colour) + '" ' + (more || "") + "/>";
  }
  function box(x1, y1, x2, y2, colour, opacity) {
    return '<rect x="' + f(x1) + '" y="' + f(y1) + '" width="' + f(x2 - x1) + '" height="' + f(y2 - y1) + '" style="' + ink("fill", colour) + ";fill-opacity:" + opacity + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.c * EMPTY + v.z, b = v.c * FULL + v.z;
      return { empty: a, full: b, diff: b - a, say: Math.abs(v.c - 1) > 1e-6 ? "factor" : v.z !== 0 ? "zero" : "good" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      [0, 40, 80, 120, 160].forEach(function (d) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + f(Y(d)) + '" x2="' + X1 + '" y2="' + f(Y(d)) + '"/>');
        out.push(text("num", X0 - 6, Y(d) + 3.5, d, "end"));
      });
      [0, 20, 40, 60, 80, 100].forEach(function (k) { out.push(text("num", X(k), Y0 + 15, k)); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + f(Y(0)) + '" x2="' + X1 + '" y2="' + f(Y(0)) + '"/>');
      out.push(line(X(0), Y(0), X(100), Y(100), READ, 'stroke-dasharray="4 4"'));
      out.push(line(X(0), Y(v.z), X(100), Y(100 * v.c + v.z), READ, 'stroke-width="2.5"'));
      out.push(line(X(EMPTY), Y(m.empty), X(FULL), Y(m.empty), LATER));
      out.push(line(X(FULL), Y(m.empty), X(FULL), Y(m.full), LATER, 'stroke-width="2"'));
      out.push(text("lab", X(FULL) + 6, (Y(m.empty) + Y(m.full)) / 2 + 4, t.num(m.diff, 1) + " g", "start", LATER));
      [[EMPTY, m.empty], [FULL, m.full]].forEach(function (p) {
        out.push('<circle cx="' + f(X(p[0])) + '" cy="' + f(Y(p[1])) + '" r="5" style="' + ink("fill", MEAN) + '"/>');
        out.push(text("lab", X(p[0]) - 8, Y(p[1]) - 8, t.num(p[1], 1) + " g", "end", MEAN));
      });
      out.push(text("lab", 6, 14, vi ? "số hiện trên cân (g)" : "display (g)", "start"));
      out.push(text("lab", X1, Y0 + 34, vi ? "khối lượng trên đĩa cân (g)" : "mass on the pan (g)", "end"));
      return out.join("");
    },
  };
})());
