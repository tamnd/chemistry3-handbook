/* P8, chapter 9: the packing number as a ruler; see figure.yaml. */
chbFigure("pck-ruler-of-p", (function () {
  var W = 460, H = 300, X0 = 24, X1 = 436, Y = 236, END = 1.45, HEAD = "#BE123C", TAIL = "#B47818";
  /* Volume (nm³) and length (nm) of a straight tail with twelve carbons. */
  var V = 0.0274 + 0.0269 * 12, L = 0.15 + 0.1265 * 12;
  var LAND = [[0, 1 / 3, "#93C5FD", "balls", "quả cầu"], [1 / 3, 0.5, "#86CFA2", "rods", "que"], [0.5, 1, "#F2C94C", "sheets", "tấm"], [1, END, "#F0A58F", "water inside", "nước bên trong"]];
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function X(p) { return X0 + (X1 - X0) * p / END; }
  /* A head at x, y with n tails of the length `long` in the direction a (in degrees). */
  function soap(x, y, a, long, r, n) {
    var out = "", c = Math.cos(a * Math.PI / 180), s = -Math.sin(a * Math.PI / 180), k, q, i, d, path;
    for (i = 0; i < n; i++) {
      q = n === 1 ? 0 : (i ? 1 : -1) * 0.55 * r; path = [];
      for (k = 0; k <= 8; k++) {
        d = q + (k && k < 8 ? (k % 2 ? 1 : -1) * 0.28 * r : 0);
        path.push((x + c * long * k / 8 - s * d).toFixed(1) + " " + (y + s * long * k / 8 + c * d).toFixed(1));
      }
      out += '<path d="M' + path.join(" L") + '" fill="none" stroke="' + TAIL + '" stroke-width="1.5"/>';
    }
    return out + '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + HEAD + '" stroke="#FFFFFF" stroke-width="0.7"/>';
  }
  function crowd(what, cx, cy, n) {
    var out = "", k, a, r = 5.5, q = 48;
    if (what === "ball") {
      for (k = 0; k < 18; k++) { a = 20 * k; out += soap(cx + q * Math.cos(a * Math.PI / 180), cy - q * Math.sin(a * Math.PI / 180), a + 180, k % 2 ? 32 : 43, r, n); }
    } else if (what === "rod") {
      for (k = 0; k < 8; k++) { a = cx - 49 + 14 * k; out += soap(a, cy - q, 270, 43, r, n) + soap(a, cy + q, 90, 43, r, n); }
      for (k = 0; k < 7; k++) {
        a = 90 + 180 * (k + 0.5) / 7;
        out += soap(cx - 56 + q * Math.cos(a * Math.PI / 180), cy - q * Math.sin(a * Math.PI / 180), a + 180, k % 2 ? 32 : 43, r, n);
        out += soap(cx + 56 - q * Math.cos(a * Math.PI / 180), cy - q * Math.sin(a * Math.PI / 180), -a, k % 2 ? 32 : 43, r, n);
      }
    } else if (what === "sheet") {
      for (k = 0; k < 17; k++) { a = cx - 104 + 13 * k; out += soap(a, cy - q, 270, 43, r, n) + soap(a, cy + q, 90, 43, r, n); }
    } else {
      out += '<circle cx="' + cx + '" cy="' + cy + '" r="24" fill="#93C5FD" fill-opacity="0.6"/>';
      for (k = 0; k < 14; k++) { a = 360 * k / 14; out += soap(cx + 28 * Math.cos(a * Math.PI / 180), cy - 28 * Math.sin(a * Math.PI / 180), a, 43, r, n); }
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.tails * V / (v.area * L);
      return { p: p, side: Math.sqrt(v.area), say: p <= 1 / 3 ? "ball" : p <= 0.5 ? "rod" : p <= 1 ? "sheet" : "out" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', S = 58, r = S * Math.sqrt(v.area / Math.PI), x = X(m.p);
      out += text(8, 20, vi ? "một phân tử" : "one molecule", "start") + text(W - 8, 20, vi ? "hình nhỏ nhất được phép" : "the smallest shape allowed", "end");
      /* One molecule, with the room of its head as a disc seen from the side. All on one scale. */
      out += '<ellipse cx="70" cy="56" rx="' + r.toFixed(1) + '" ry="' + (0.28 * r).toFixed(1) + '" fill="' + HEAD + '" fill-opacity="0.22" stroke="' + HEAD + '"/>';
      out += soap(70, 56, 270, S * L, 8, v.tails) + text(70, 176, t.num(v.area, 2) + " nm²", "middle", HEAD);
      out += crowd(m.say, 300, 104, v.tails);
      LAND.forEach(function (l) {
        out += '<rect x="' + X(l[0]).toFixed(1) + '" y="' + Y + '" width="' + (X(l[1]) - X(l[0])).toFixed(1) + '" height="20" fill="' + l[2] + '" fill-opacity="0.45" stroke="currentColor" stroke-width="0.8"/>';
        out += text((X(l[0]) + X(l[1])) / 2, Y + 14, vi ? l[4] : l[3]);
      });
      [[0, "0"], [1 / 3, "1/3"], [0.5, "1/2"], [1, "1"]].forEach(function (p) { out += line(X(p[0]), Y + 20, X(p[0]), Y + 25) + text(X(p[0]), Y + 38, p[1]); });
      out += text(X1, Y + 38, vi ? "số xếp khít" : "packing number", "end");
      out += '<path d="M' + x.toFixed(1) + " " + (Y - 1) + " l-7 -13 h14 z" + '" fill="' + HEAD + '"/>' + text(x, Y - 19, t.num(m.p, 2), "middle", HEAD);
      return out;
    },
  };
})());
