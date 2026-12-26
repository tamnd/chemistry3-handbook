/* P7, chapter 13: the curve of the fuel cell with a faster step, another resistance or another ceiling. The still twin is figs/P7/p7-13-fuel-cell-dial.py. */
chbFigure("fuel-cell-losses", (function () {
  var W = 400, H = 262, X0 = 44, Y0 = 212, UX = 132, UY = 270, LOW = 0.4;
  var REST = 1.18, U1 = 0.7514, B = 0.0843, R = 0.0343, TOP = 2.4, LOAD = 1;
  var TEAL = "#0F766E", GREY = "#6B7280", BROWN = "#C2410C";
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function losses(j, v) {
    return [REST - U1 - B * v.fast + B * lg(j), v.res * R * j, B * lg(1 / (1 - j / v.top))];
  }
  function volts(j, v) { var a = losses(j, v); return REST - a[0] - a[1] - a[2]; }
  function at(j, u) { return [X0 + UX * j, Y0 - UY * (u - LOW)]; }
  function curve(v, hex, width) {
    var pts = [], k, j, u;
    for (k = 0; k <= 500; k++) {
      j = 0.012 + 0.005 * k;
      if (j >= v.top || j > 2.5) break;
      u = volts(j, v);
      if (u < LOW || u > 1.05) continue;
      pts.push(at(j, u));
    }
    return '<polyline fill="none" stroke-width="' + width + '" points="' + pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" ' + ink("stroke", hex) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = losses(LOAD, v), n = (v.fast > 0) + (v.res !== 1) + (v.top !== TOP), best = 0, k, j;
      for (k = 1; k < 1000; k++) {
        j = v.top * k / 1000;
        best = Math.max(best, j * volts(j, v));
      }
      return {
        volt: volts(LOAD, v), step: 1000 * a[0], walk: 1000 * a[1], way: 1000 * a[2], power: best,
        say: n === 0 ? "same" : n > 1 ? "more" : v.fast > 0 ? "step" : v.res !== 1 ? "walk" : "way",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p = at(LOAD, m.volt);
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X0 + UX * 2.5 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="30"/>');
      [0, 0.5, 1, 1.5, 2, 2.5].forEach(function (x) { out.push(text("num", X0 + UX * x, Y0 + 15, t.num(x, 1))); });
      [0.4, 0.6, 0.8, 1].forEach(function (u) { out.push(text("num", X0 - 6, at(0, u)[1] + 4, t.num(u, 1), "end")); });
      out.push(text("lab", 6, 16, vi ? "điện áp của một pin, V" : "voltage of one cell, V", "start"));
      out.push(text("lab", X0 + UX * 1.25, Y0 + 32, vi ? "mật độ dòng, A/cm²" : "current density, A/cm²"));
      out.push(curve({ fast: 0, res: 1, top: TOP }, GREY, 4), curve(v, TEAL, 2));
      out.push('<line stroke-width="1" stroke-dasharray="3 3" x1="' + f1(p[0]) + '" y1="' + Y0 + '" x2="' + f1(p[0]) + '" y2="' + f1(p[1]) + '" ' + ink("stroke", BROWN) + "/>");
      out.push('<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="4.5" ' + ink("fill", BROWN) + "/>");
      out.push(m.volt > 0.696 ? text("lab", p[0] + 6, p[1] - 10, t.num(m.volt, 2) + " V", "start", BROWN) : text("lab", p[0] - 7, p[1] + 16, t.num(m.volt, 2) + " V", "end", BROWN));
      return out.join("");
    },
  };
})());
