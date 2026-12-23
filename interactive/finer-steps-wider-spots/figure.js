/* S14, chapter 3: a film with fine lines from above, and the pictures of the lamp behind it; the numbers are in figure.yaml.
   The still twin is figs/S14/s14-03-finer-steps-wider-spots.py. */
chbFigure("finer-steps-wider-spots", (function () {
  var W = 400, H = 262, X = 200, Y = 212, R = 178, RAD = Math.PI / 180;

  function colour(w) {
    var c = w < 440 ? [(440 - w) / 60, 0, 1] : w < 490 ? [0, (w - 440) / 50, 1] : w < 510 ? [0, 1, (510 - w) / 20] :
      w < 580 ? [(w - 510) / 70, 1, 0] : w < 645 ? [1, (645 - w) / 65, 0] : [1, 0, 0];
    return "#" + c.map(function (x) { return ("0" + Math.round(255 * Math.pow(x, 0.8)).toString(16)).slice(-2); }).join("");
  }
  function angle(v, n) { return Math.asin(n * v.wave / v.step) / RAD; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var count = Math.floor(v.step / v.wave);
      return { angle: angle(v, 1), count: count, lines: 1e6 / v.step, say: count > 4 ? "many" : count > 1 ? "few" : "one" };
    },
    draw: function (v, m, t) {
      var ink = colour(v.wave), out = ['<rect x="0" y="0" width="' + W + '" height="' + H + '" fill="#161A22"/>'];
      out.push('<path d="M' + (X - R) + " " + Y + " A" + R + " " + R + " 0 0 1 " + (X + R) + " " + Y + '" fill="none" stroke="#8A93A3" stroke-width="1"/>');
      out.push('<line x1="' + X + '" y1="' + (H - 8) + '" x2="' + X + '" y2="' + (Y + 6) + '" stroke="' + ink + '" stroke-width="4"/>');
      for (var n = -m.count; n <= m.count; n++) {
        var a = angle(v, n) * RAD, x = X + R * Math.sin(a), y = Y - R * Math.cos(a), near = Math.abs(n) < 2;
        out.push('<line x1="' + X + '" y1="' + Y + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '" stroke="' + ink + '" stroke-width="' + (near ? 2 : 1) + '" opacity="' + (near ? 1 : 0.6) + '"/>');
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + (n ? near ? 6 : 4 : 8) + '" fill="' + ink + '"/>');
      }
      // the lines of the film: 60 units of the drawing are 16000 nm
      var gap = 60 * v.step / 16000;
      for (var u = 0; u <= 60; u += gap) {
        [1, -1].forEach(function (s) { out.push('<line x1="' + t.f2(X + s * u) + '" x2="' + t.f2(X + s * u) + '" y1="' + (Y - 5) + '" y2="' + (Y + 5) + '" stroke="#fff" stroke-width="1.2"/>'); });
      }
      out.push('<text x="' + t.f2(X + 188 * Math.sin(m.angle * RAD)) + '" y="' + t.f2(Y - 188 * Math.cos(m.angle * RAD)) + '" fill="#fff" font-size="15">' + m.angle.toFixed(1).replace(".", t.lang === "vi" ? "," : ".") + "°</text>");
      return out.join("");
    },
  };
})());
