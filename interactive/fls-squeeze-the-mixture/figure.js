/* T1, chapter 7: a piston comes down on propane and butane at 20 °C, and the point climbs through the lens; see figure.yaml. */
chbFigure("fls-squeeze-the-mixture", (function () {
  var W = 460, H = 292, A = 8.36, B = 2.08, Z = 0.5, N = 24, PROP = "#C81E3A", BUT = "#6B7688", LIQ = "#2563EB", VAP = "#A16207";
  var X0 = 40, X1 = 214, Y0 = 232, Y1 = 40, TL = 292, TR = 432, FLOOR = 250;
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function at(share, p) { return [X0 + (X1 - X0) * share, Y0 - (Y0 - Y1) * (p - 1) / 8]; }
  function path(points, colour, width, dash) { return '<path d="M' + points.map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join(" L") + '" fill="none" stroke="' + colour + '" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="4 4"' : "") + "/>"; }
  function ring(q, colour, full) { return '<circle cx="' + q[0].toFixed(1) + '" cy="' + q[1].toFixed(1) + '" r="5" fill="' + (full ? colour : "none") + '" stroke="' + colour + '" stroke-width="2"/>'; }
  function molecule(x, y, light, turn) {
    var n = light ? 3 : 4, r = turn * Math.PI / 180, s = "";
    for (var i = 0; i < n; i += 1) {
      var u = 4.2 * (i - (n - 1) / 2), w = i % 2 ? -1.4 : 1.4;
      s += '<circle cx="' + (x + u * Math.cos(r) - w * Math.sin(r)).toFixed(1) + '" cy="' + (y + u * Math.sin(r) + w * Math.cos(r)).toFixed(1) + '" r="2.7" fill="' + (light ? PROP : BUT) + '"/>';
    }
    return s;
  }
  /* n molecules, of which k are propane, mixed evenly. */
  function mix(n, k) { var out = []; for (var i = 0; i < n; i += 1) { out.push(Math.floor((i + 1) * k / n) > Math.floor(i * k / n)); } return out; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var bubble = Z * A + (1 - Z) * B, dew = 1 / (Z / A + (1 - Z) / B), x, y, b, say;
      if (v.p >= bubble) { x = Z; y = 0; b = 0; say = "liquid"; }
      else if (v.p <= dew) { x = 0; y = Z; b = 1; say = "vapour"; }
      else { x = (v.p - B) / (A - B); y = x * A / v.p; b = (Z - x) / (y - x); say = "both"; }
      return { gas: 100 * b, inliquid: 100 * x, invapour: 100 * y, x: x, y: y, b: b, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, k, up = [], low = [];
      [2, 4, 6, 8].forEach(function (p) { var q = at(0, p); out += '<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + q[1].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" style="stroke-opacity:0.2"/>' + text(X0 - 6, q[1] + 4, String(p), "end"); });
      out += path([[X0, Y1], [X0, Y0], [X1, Y0]], "#6B7280", 1.2);
      [0, 0.5, 1].forEach(function (s) { out += text(at(s, 1)[0], Y0 + 16, vi ? String(s).replace(".", ",") : String(s)); });
      out += text(8, 18, vi ? "áp suất, bar" : "pressure, bar", "start") + text((X0 + X1) / 2, Y0 + 38, vi ? "tỉ lệ propane" : "share of propane");
      for (i = 0; i <= 40; i += 1) { k = i / 40; up.push(at(k, k * A + (1 - k) * B)); low.push(at(k, 1 / (k / A + (1 - k) / B))); }
      out += '<path d="M' + up.concat(low.slice().reverse()).map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join(" L") + ' Z" fill="#94A3B8" fill-opacity="0.25"/>' + path(up, LIQ, 2) + path(low, VAP, 2);
      out += path([at(Z, 1), at(Z, v.p)], "#6B7280", 1.2, true);
      if (m.say === "both") { out += path([at(m.x, v.p), at(Z, v.p)], LIQ, 3.5) + path([at(Z, v.p), at(m.y, v.p)], VAP, 3.5) + ring(at(m.x, v.p), LIQ) + ring(at(m.y, v.p), VAP); }
      out += ring(at(Z, v.p), "#6B7280", true);
      out += text(66, 62, vi ? "lỏng" : "liquid", "start", LIQ) + text(X1 - 4, 224, vi ? "hơi" : "vapour", "end", VAP);
      /* the tank: 24 molecules, half of each kind */
      var nl = Math.round(N * (1 - m.b)), pl = Math.round(nl * m.x), ng = N - nl, pg = N / 2 - pl, cols = 6, step = (TR - TL) / cols, rows;
      if (m.say === "both") { nl = Math.max(1, Math.min(N - 1, nl)); pl = Math.min(nl, Math.round(nl * m.x)); ng = N - nl; pg = N / 2 - pl; }
      if (pg > ng) { pg = ng; pl = N / 2 - pg; }
      /* the piston only goes down when the pressure goes up: 87 high at the first drop, 80 at the last bubble */
      var hl = nl ? 6 + 14 * Math.ceil(nl / cols) : 0, hg = m.say === "both" ? 80 + 7 * m.b - hl : ng ? 290 / v.p : 0, top = FLOOR - hl - hg;
      if (hl) { out += '<rect x="' + TL + '" y="' + (FLOOR - hl) + '" width="' + (TR - TL) + '" height="' + hl + '" fill="#3B82F6" fill-opacity="0.18"/>'; }
      mix(nl, pl).forEach(function (light, j) { var r = Math.floor(j / cols); out += molecule(TL + step * (j % cols + 0.5), FLOOR - 10 - 14 * r, light, (j * 37) % 30 - 15); });
      rows = Math.ceil(ng / cols);
      mix(ng, pg).forEach(function (light, j) { var r = Math.floor(j / cols), h = hg / rows, free = Math.max(0, h / 2 - 8); out += molecule(TL + step * (j % cols + 0.5), FLOOR - hl - h * (r + 0.5) + free * (((j * 5) % 7) / 3 - 1), light, free > 4 ? (j * 53) % 180 : (j * 37) % 30 - 15); });
      out += path([[TL, 30], [TL, FLOOR], [TR, FLOOR], [TR, 30]], "#6B7280", 2);
      out += '<rect x="' + (TL + 2) + '" y="' + (top - 10).toFixed(1) + '" width="' + (TR - TL - 4) + '" height="9" fill="#9CA3AF"/><rect x="' + ((TL + TR) / 2 - 4) + '" y="22" width="8" height="' + (top - 32).toFixed(1) + '" fill="#9CA3AF"/>';
      return out + text(TL + 2, 280, "propane", "start", PROP) + text(TR - 2, 280, "butane", "end", BUT);
    },
  };
})());
