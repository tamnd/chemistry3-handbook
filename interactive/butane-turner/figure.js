/* F4, chapter 6: butane as seen along its middle bond, and the distance of its end carbons. The shape is the ideal one of
   figs/F4/f4-06-butane-distance.py: bonds of 1.53 angstroms and angles of 109.47 degrees. */
chbFigure("butane-turner", (function () {
  var W = 440, H = 232, B = 1.53, SIN = Math.sqrt(8 / 9), ALONG = B + 2 * B / 3, OUT = B * SIN;
  function across(deg) { return 2 * OUT * Math.sin(deg * Math.PI / 360); }
  function ends(deg) { return Math.hypot(ALONG, across(deg)); }
  function small(s) { return s.replace(/(\d)/g, '<tspan dy="3" font-size="9">$1</tspan><tspan dy="-3">\u200b</tspan>'); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.angle;
      return { across: across(a), ends: ends(a),
        say: a % 360 === 0 ? "syn" : a === 60 || a === 300 ? "gauche" : a === 180 ? "anti" : a === 120 || a === 240 ? "eclipsed" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = [104, 112], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function at(deg, r) { var a = deg * Math.PI / 180; return [c[0] + r * Math.sin(a), c[1] - r * Math.cos(a)]; }
      function hands(first, from, to, letter, cls, width) {
        [0, 120, 240].forEach(function (k, i) {
          var p = at(first + k, from), q = at(first + k, to), l = at(first + k, letter), left = l[0] < c[0] - 30;
          out += '<line class="' + cls + '" style="stroke-width:' + width + '" x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '"/>' +
            '<text class="lab' + (cls === "path" ? " a" : "") + '" style="font-size:13px" x="' + t.f2(l[0] + (left ? 5 : -5)) + '" y="' + t.f2(l[1] + 4.5) + '"' + (left ? ' text-anchor="end"' : "") + ">" +
            small(i ? "H" : left ? "H3C" : "CH3") + "</text>";
        });
      }
      hands(v.angle, 30, 76, 86, "path", 2.2);                       /* the back carbon, farther out so that it can be read */
      out += '<circle class="body" cx="' + c[0] + '" cy="' + c[1] + '" r="30"/>';
      hands(0, 0, 46, 56, "line", 2);
      /* the graph */
      var X = function (a) { return 242 + a * 0.5; }, Y = function (d) { return 190 - 92 * (d - 2.3); }, k, d = "";
      [2.5, 3, 3.5, 4].forEach(function (y) {
        out += '<line class="grid" x1="242" x2="422" y1="' + Y(y) + '" y2="' + Y(y) + '"/><text class="num" x="236" y="' + (Y(y) + 3.5) + '" text-anchor="end">' + t.num(y, 1) + "</text>";
      });
      for (k = 0; k <= 360; k += 60) out += '<line class="tick" x1="' + X(k) + '" x2="' + X(k) + '" y1="190" y2="194"/><text class="num" x="' + X(k) + '" y="206" text-anchor="middle">' + k + "</text>";
      out += '<path class="axis" d="M242 28V190H422"/>';
      for (k = 0; k <= 360; k += 4) d += (k ? "L" : "M") + t.f2(X(k)) + " " + t.f2(Y(ends(k)));
      out += '<path class="path" d="' + d + '"/><line class="ref" x1="' + X(v.angle) + '" x2="' + X(v.angle) + '" y1="190" y2="' + t.f2(Y(m.ends)) + '"/><circle class="dot" cx="' + X(v.angle) + '" cy="' + t.f2(Y(m.ends)) + '" r="4.5"/>';
      return out + '<text class="num" x="242" y="18" text-anchor="middle">' + (vi ? "khoảng cách, Å" : "distance, Å") + '</text><text class="num" x="332" y="223" text-anchor="middle">' + (vi ? "góc xoay, °" : "turn angle, °") +
        '</text><text class="num" x="104" y="223" text-anchor="middle">' + (vi ? "đen: carbon trước; màu: carbon sau" : "black: front carbon; colour: back carbon") + "</text>";
    },
  };
})());
