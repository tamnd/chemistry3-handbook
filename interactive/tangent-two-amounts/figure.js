/* P3, chapter 7: the tangent rule on the volume of one mole of alcohol and water at 20 °C; see figure.yaml. The sag is drawn
   eight times too large, and the numbers are the true ones. The colours are those of the still picture. */
chbFigure("tangent-two-amounts", (function () {
  var W = 420, H = 236, MA = 18.015, MB = 46.069, WATER = "#1F6FB8", ALCOHOL = "#A8601C", CURVE = "#6D28D9", TIMES = 8;
  var X0 = 92, X1 = 336, Y0 = 200, Y1 = 26, LO = -6, HI = 62;
  // the density in 0.00001 g/mL at 0, 1, 2 ... 100 percent of alcohol by weight, Osborne, McKelvy and Bearce (1913)
  var RHO = [
    99823, 99636, 99453, 99275, 99103, 98938, 98780, 98627, 98478, 98331, 98187, 98047, 97910, 97775, 97643, 97514,
    97387, 97259, 97129, 96997, 96864, 96729, 96592, 96453, 96312, 96168, 96020, 95867, 95710, 95548, 95382, 95212,
    95038, 94860, 94679, 94494, 94306, 94114, 93919, 93720, 93518, 93314, 93107, 92897, 92685, 92472, 92257, 92041,
    91823, 91604, 91384, 91160, 90936, 90711, 90485, 90258, 90031, 89803, 89574, 89344, 89113, 88882, 88650, 88417,
    88183, 87948, 87713, 87477, 87241, 87004, 86766, 86527, 86287, 86047, 85806, 85564, 85322, 85079, 84835, 84590,
    84344, 84096, 83848, 83599, 83348, 83095, 82840, 82583, 82323, 82062, 81797, 81529, 81257, 80983, 80705, 80424,
    80138, 79846, 79547, 79243, 78934
  ];
  var XB = RHO.map(function (r, w) { return w / MB / (w / MB + (100 - w) / MA); });
  var VM = RHO.map(function (r, w) { return 1e7 / r / (w / MB + (100 - w) / MA); });
  var PA = VM[0], PB = VM[100];

  // the slope at the row i, from a parabola through five rows (least squares, x counted from the row)
  function rooms(i) {
    var s = [0, 0, 0, 0, 0], q = [0, 0, 0], k, x, d;
    for (k = i - 2; k <= i + 2; k++) {
      x = (XB[k] - XB[i]) * 100;
      for (d = 0; d < 5; d++) s[d] += Math.pow(x, d);
      for (d = 0; d < 3; d++) q[d] += VM[k] * Math.pow(x, d);
    }
    function det(a, b, c, d, e, f, g, h, j) { return a * (e * j - f * h) - b * (d * j - f * g) + c * (d * h - e * g); }
    var all = det(s[0], s[1], s[2], s[1], s[2], s[3], s[2], s[3], s[4]);
    var v = det(q[0], s[1], s[2], q[1], s[2], s[3], q[2], s[3], s[4]) / all;
    var m = 100 * det(s[0], q[0], s[2], s[1], q[1], s[3], s[2], q[2], s[4]) / all;
    return [v - XB[i] * m, v + (1 - XB[i]) * m];
  }
  function X(x) { return X0 + (X1 - X0) * x; }
  function Y(v) { return Y0 - (Y0 - Y1) * (v - LO) / (HI - LO); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function dot(x, y, hex) { return '<circle r="3.4" ' + ink("fill", hex) + ' cx="' + X(x).toFixed(1) + '" cy="' + Y(y).toFixed(1) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = rooms(v.w);
      return { x: XB[v.w], va: r[0], vb: r[1], lostA: Math.round((PA - r[0]) * 100) / 100, lostB: Math.round((PB - r[1]) * 100) / 100,
        say: r[0] > PA ? "hollow" : XB[v.w] < 0.5 ? "middle" : "rich" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], i;
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      [X0, X1].forEach(function (x) { out.push('<line class="axis" x1="' + x + '" y1="' + Y0 + '" x2="' + x + '" y2="' + (Y1 - 6) + '"/>'); });
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (x) { out.push(text("num", X(x), Y0 + 14, t.num(x, x % 1 ? 1 : 0))); });
      out.push(text("lab", X1, Y0 + 30, vi ? "phần mol của cồn" : "mole fraction of alcohol", "end"));
      out.push(text("lab", X0, 12, vi ? "thể tích, cm³/mol" : "volume, cm³/mol"));
      out.push('<line class="ref" x1="' + X(0) + '" y1="' + Y(PA).toFixed(1) + '" x2="' + X(1) + '" y2="' + Y(PB).toFixed(1) + '"/>');
      for (i = 0; i <= 100; i++) {
        var line = PA + XB[i] * (PB - PA);
        pts.push(t.f2(X(XB[i])) + "," + t.f2(Y(line + TIMES * (VM[i] - line))));
      }
      out.push('<polyline fill="none" stroke-width="1.8" ' + ink("stroke", CURVE) + ' points="' + pts.join(" ") + '"/>');
      var a = PA + TIMES * (m.va - PA), b = PB + TIMES * (m.vb - PB);
      out.push('<line class="path" x1="' + X0 + '" y1="' + Y(a).toFixed(1) + '" x2="' + X1 + '" y2="' + Y(b).toFixed(1) + '"/>');
      out.push(dot(0, a, WATER), dot(1, b, ALCOHOL));
      out.push('<circle class="dot-a" r="4" cx="' + t.f2(X(m.x)) + '" cy="' + t.f2(Y(a + m.x * (b - a))) + '"/>');
      out.push(text("lab", X0 - 8, Y(a) + 4, vi ? "nước " + t.num(m.va, 1) : "water " + t.num(m.va, 1), "end"));
      out.push(text("lab", X1 + 8, Y(b) + 4, vi ? "cồn " + t.num(m.vb, 1) : "alcohol " + t.num(m.vb, 1), "start"));
      out.push(text("lab", X(0.03), Y(56), vi ? "độ võng vẽ lớn gấp 8" : "sag drawn 8 times too large", "start"));
      return out.join("");
    },
  };
})());
