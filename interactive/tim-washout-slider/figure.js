/* T1, chapter 10: a stirred tank that washes out, for each volume and each flow; see figure.yaml. */
chbFigure("tim-washout-slider", (function () {
  var W = 460, H = 280, SALT = "#C2255C", WATER = "#1F6FB8", X0 = 178, X1 = 436, Y0 = 226, Y1 = 40;
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function X(t) { return X0 + (X1 - X0) * t / 120; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 100; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tau = v.volume / v.flow, left = 100 * Math.exp(-60 / tau);
      return { tau: tau, left: left, water: v.volume * Math.log(20), say: tau > 60 ? "slow" : tau > 20 ? "middle" : "fast" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', points = [], i;
      function num(x, d) { var s = x.toFixed(d); return vi ? s.replace(".", ",") : s; }
      /* The tank after 60 minutes: its area grows with the volume, its colour is the salt that is left. */
      var side = 100 * Math.sqrt(v.volume / 400), x0 = 74 - side / 2, y0 = 196 - side, wide = 1 + 0.35 * v.flow;
      out += '<rect x="' + x0.toFixed(1) + '" y="' + y0.toFixed(1) + '" width="' + side.toFixed(1) + '" height="' + side.toFixed(1) + '" fill="' + WATER + '" fill-opacity="0.14"/>';
      out += '<rect x="' + x0.toFixed(1) + '" y="' + y0.toFixed(1) + '" width="' + side.toFixed(1) + '" height="' + side.toFixed(1) + '" fill="' + SALT + '" fill-opacity="' + (0.6 * m.left / 100).toFixed(3) + '"/>';
      out += line(x0, y0 - 12, x0, 196) + line(x0 + side, y0 - 12, x0 + side, 196) + line(x0, 196, x0 + side, 196);
      out += '<path d="M' + (x0 - 14).toFixed(1) + " 72 L" + (x0 + 8).toFixed(1) + " 72 L" + (x0 + 8).toFixed(1) + " " + (y0 - 2).toFixed(1) + '" fill="none" stroke="' + WATER + '" stroke-width="' + wide.toFixed(1) + '"/>';
      out += '<path d="M' + (x0 + side).toFixed(1) + " 188 L" + (x0 + side + 16).toFixed(1) + ' 188" fill="none" stroke="' + SALT + '" stroke-width="' + wide.toFixed(1) + '"/>';
      out += text(74, 58, v.flow + (vi ? " L/phút" : " L/min"), "middle", WATER) + text(74, 214, v.volume + " L") + text(74, 236, vi ? "sau 60 phút" : "after 60 minutes") + text(74, 252, vi ? "còn " + num(m.left, 1) + " % muối" : num(m.left, 1) + " % of the salt", "middle", SALT);
      [0, 37, 100].forEach(function (p) { out += line(X0, Y(p), X1, Y(p), "stroke-opacity:" + (p ? 0.2 : 1)) + text(X0 - 6, Y(p) + 4, String(p), "end"); });
      [0, 20, 40, 60, 80, 100, 120].forEach(function (k) { out += line(X(k), Y0, X(k), Y0 + 4) + text(X(k), Y0 + 18, String(k)); });
      out += line(X0, Y0, X0, Y1);
      for (i = 0; i <= 120; i += 1) points.push(X(i).toFixed(1) + " " + Y(100 * Math.exp(-i / m.tau)).toFixed(1));
      out += '<path d="M' + points.join(" L") + '" fill="none" stroke="' + SALT + '" stroke-width="2.4"/>';
      out += line(X(60), Y0, X(60), Y(m.left), "stroke-dasharray:3 3;stroke-opacity:0.6") + '<circle cx="' + X(60) + '" cy="' + Y(m.left).toFixed(1) + '" r="5" fill="' + SALT + '"/>';
      if (m.tau <= 120) out += '<circle cx="' + X(m.tau).toFixed(1) + '" cy="' + Y(100 * Math.exp(-1)).toFixed(1) + '" r="4" fill="' + WATER + '"/>';
      out += text(X0 - 24, 24, vi ? "muối, % so với lúc đầu" : "salt, % of the start", "start") + text((X0 + X1) / 2, Y0 + 38, vi ? "thời gian, phút" : "time, minutes");
      return out + text(X1, 24, (vi ? "thời gian trung bình " : "mean time ") + num(m.tau, 1) + (vi ? " phút" : " min"), "end", WATER);
    },
  };
})());
