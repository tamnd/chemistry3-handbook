/* Q1, chapter 1: the fall of the electron in the old picture. Left the atom from the front, right the distance against the time. */
chbFigure("fall-frame-by-frame", (function () {
  var W = 420, H = 230, A0 = 52.9177, LIFE = 15.556, TURN = 151.98, LIGHT = 0.299792, RED = "#BE123C", BLUE = "#1D4ED8";
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function dot(x, y, r, hex) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" ' + ink("fill", hex) + '/>'; }
  function curve(f, a, b, X, Y, hex, w, dash) {               // a line through 121 points of f
    var p = [], i, x;
    for (i = 0; i <= 120; i += 1) { x = a + (b - a) * i / 120; p.push(X(x).toFixed(1) + "," + Y(f(x)).toFixed(1)); }
    return '<polyline fill="none" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + ' points="' + p.join(" ") + '"/>';
  }
  function far(p) { return A0 * Math.cbrt(1 - p); }
  function X(p) { return 230 + 170 * p; }
  function Y(r) { return 190 - 150 * r / 60; }
  function rd(x, d) { var k = Math.pow(10, d); return Math.round(x * k) / k + 0; }   // the digits that the readout shows
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.part / 100, r = far(p), turn = TURN * Math.pow(r / A0, 1.5);
      return { time: rd(LIFE * p, 2), r: rd(r, 1), turn: rd(turn, 0), wave: rd(turn * LIGHT, 1), say: v.part === 0 ? "start" : v.part <= 50 ? "slow" : r > 20 ? "fast" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], s = 80 / A0, i, q, p = [];
      out.push('<circle cx="100" cy="115" r="80" fill="none" class="grid" stroke-dasharray="3 4"/>');
      out.push('<circle cx="100" cy="115" r="' + t.f2(s * m.r) + '" fill="none" stroke-width="1.6" ' + ink("stroke", RED) + '/>');
      q = 0.7 + v.part * 0.9;
      out.push(dot(100 + s * m.r * Math.cos(q), 115 - s * m.r * Math.sin(q), 5, RED), dot(100, 115, 4, "#111827"));
      [0, 20, 40, 60].forEach(function (r) { out.push(line("grid", X(0), Y(r), X(1), Y(r)), text("num", X(0) - 6, Y(r) + 4, r, "end")); });
      [0, 5, 10, 15].forEach(function (x) { out.push(text("num", X(x / LIFE), 206, x)); });
      for (i = 0; i <= 200; i += 1) p.push(t.f2(X(i / 200)) + "," + t.f2(Y(far(i / 200))));
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", BLUE) + ' points="' + p.join(" ") + '"/>');
      out.push(line("axis", X(0), Y(0), X(1), Y(0)), line("axis", X(0), Y(0), X(0), Y(60)));
      out.push(dot(X(v.part / 100), Y(m.r), 5, RED));
      out.push(text("lab", X(0), 24, vi ? "khoảng cách (pm)" : "distance (pm)", "start"), text("lab", X(1), 223, vi ? "thời gian (ps)" : "time (ps)", "end"));
      return out.join("");
    },
  };
})());
