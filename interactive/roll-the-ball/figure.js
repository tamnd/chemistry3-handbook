/* O3, chapter 13: a ball on a map of the energy of three equal atoms in a row. See figure.yaml. */
chbFigure("roll-the-ball", (function () {

  var W = 460, H = 330, X0 = 62, Y0 = 270, SIDE = 250, LO = 0.9, HI = 3.5, BLUE = "#1D4ED8", INK = "#334155", MAP = "";
  var DEPTH = 300, WIDTH = 1.9, LONG = 1.2, SATO = 0.05, SCALE = Math.sqrt(3) / 2, MASS = 8;       // kJ/mol, 1/Å, Å, none, none, g/mol

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  // The lines of equal height: each small square of the map is cut at the height, and the cuts are joined to short lines.
  function contours(f, x0, x1, y0, y1, n, levels, X, Y) {
    var g = [], out = [], i, j, k;
    for (i = 0; i <= n; i++) for (g[i] = [], j = 0; j <= n; j++) g[i][j] = f(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * j / n);
    for (k = 0; k < levels.length; k++) {
      var h = levels[k], d = "";
      for (i = 0; i < n; i++) for (j = 0; j < n; j++) {
        var c = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], cut = [], q;
        for (q = 0; q < 4; q++) {
          var a = c[q], b = c[(q + 1) % 4], u = g[a[0]][a[1]] - h, w = g[b[0]][b[1]] - h;
          if ((u < 0) !== (w < 0)) cut.push([a[0] + (b[0] - a[0]) * u / (u - w), a[1] + (b[1] - a[1]) * u / (u - w)]);
        }
        for (q = 0; q + 1 < cut.length; q += 2)
          d += "M" + X(x0 + (x1 - x0) * cut[q][0] / n).toFixed(1) + " " + Y(y0 + (y1 - y0) * cut[q][1] / n).toFixed(1) +
               "L" + X(x0 + (x1 - x0) * cut[q + 1][0] / n).toFixed(1) + " " + Y(y0 + (y1 - y0) * cut[q + 1][1] / n).toFixed(1);
      }
      out.push('<path fill="none" stroke-width="0.9" stroke-opacity="0.75" ' + ink("stroke", k < levels.length / 2 ? "#0F766E" : "#B45309") + ' d="' + d + '"/>');
    }
    return out.join("");
  }

  function pair(r) {
    var u = Math.exp(-WIDTH * (r - LONG)), k = DEPTH / (4 * (1 + SATO));
    return [k * ((3 + SATO) * u * u - (2 + 6 * SATO) * u), k * ((1 + 3 * SATO) * u * u - (6 + 2 * SATO) * u),
            -WIDTH * k * ((3 + SATO) * 2 * u * u - (2 + 6 * SATO) * u), -WIDTH * k * ((1 + 3 * SATO) * 2 * u * u - (6 + 2 * SATO) * u)];
  }
  // The energy of the three atoms and its slopes with the two distances.
  function road(a, b) {
    var p = pair(a), q = pair(b), s = pair(a + b), z = 2 * Math.sqrt(Math.max(0.5 * (Math.pow(p[1] - q[1], 2) + Math.pow(q[1] - s[1], 2) + Math.pow(s[1] - p[1], 2)), 1e-12));
    var far = s[2] - s[3] * (2 * s[1] - p[1] - q[1]) / z;
    return [p[0] + q[0] + s[0] - z / 2 + DEPTH, p[2] - p[3] * (2 * p[1] - q[1] - s[1]) / z + far, q[2] - q[3] * (2 * q[1] - p[1] - s[1]) / z + far];
  }
  function roll(energy, angle) {
    var dt = 0.0005, b = LONG, a = 3.4, q1 = a + b / 2, q2 = SCALE * b, w = Math.sqrt(200 * energy / MASS), t = 0, n = 0;
    var v1 = -w * Math.cos(angle * Math.PI / 180), v2 = w * Math.sin(angle * Math.PI / 180), f = road(a, b), way = [[a, b]], end = "inside";
    function push() {
      v1 -= f[1] * 100 / MASS * dt / 2;
      v2 -= (f[2] - f[1] / 2) / SCALE * 100 / MASS * dt / 2;
    }
    while (t < 1.2) {
      push();
      q1 += v1 * dt;
      q2 += v2 * dt;
      b = q2 / SCALE;
      a = q1 - b / 2;
      f = road(a, b);
      push();
      t += dt;
      if (++n % 4 === 0) way.push([a, b]);
      if (b > 3.4) { end = "through"; break; }
      if (a > 3.45) { end = "back"; break; }
    }
    return { way: way, end: end };
  }
  function X(a) { return X0 + SIDE * (Math.min(Math.max(a, LO), HI) - LO) / (HI - LO); }
  function Y(b) { return Y0 - SIDE * (Math.min(Math.max(b, LO), HI) - LO) / (HI - LO); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = roll(v.energy, v.angle);
      return { swing: 100 * Math.pow(Math.sin(v.angle * Math.PI / 180), 2), way: r.way, say: r.end === "through" ? "through" : v.energy < 32.7 ? "low" : "back" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], last = m.way[m.way.length - 1], k;
      if (!MAP) MAP = contours(function (a, b) { return road(a, b)[0]; }, LO, HI, LO, HI, 64, [10, 20, 30, 40, 50, 60, 70, 80, 90, 100], X, Y);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', MAP);
      out.push('<rect fill="none" stroke-width="1" ' + ink("stroke", INK) + ' x="' + X0 + '" y="' + (Y0 - SIDE) + '" width="' + SIDE + '" height="' + SIDE + '"/>');
      for (k = 1; k <= 3; k++) out.push(text("num", X(k), Y0 + 16, String(k)), text("num", X0 - 8, Y(k) + 4, String(k), "end"));
      out.push(text("lab", X0 + SIDE / 2, Y0 + 36, vi ? "từ A đến B, Å" : "from A to B, Å"));
      out.push(text("lab", 18, Y0 - SIDE / 2, vi ? "từ B đến C, Å" : "from B to C, Å", "middle", ' transform="rotate(-90 18 ' + (Y0 - SIDE / 2) + ')"'));
      out.push(line("", X(1.389) - 6, Y(1.389) - 6, X(1.389) + 6, Y(1.389) + 6, ' stroke-width="2" ' + ink("stroke", INK)), line("", X(1.389) - 6, Y(1.389) + 6, X(1.389) + 6, Y(1.389) - 6, ' stroke-width="2" ' + ink("stroke", INK)));
      out.push('<path fill="none" stroke-width="2.4" stroke-linejoin="round" ' + ink("stroke", BLUE) + ' d="M' + m.way.map(function (p) { return X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("L") + '"/>');
      out.push('<circle stroke-width="2" class="bg" stroke="' + BLUE + '" cx="' + X(3.4).toFixed(1) + '" cy="' + Y(LONG).toFixed(1) + '" r="5"/>');
      out.push('<circle ' + ink("fill", BLUE) + ' cx="' + X(last[0]).toFixed(1) + '" cy="' + Y(last[1]).toFixed(1) + '" r="6"/>');
      out.push(text("lab", 386, 60, vi ? "A + BC ở bên phải" : "A + BC: to the right"), text("lab", 386, 82, vi ? "AB + C ở phía trên" : "AB + C: at the top"));
      out.push(text("lab", 386, 122, vi ? "dấu × : đèo" : "the cross: the pass"), text("lab", 386, 144, vi ? "33 kJ/mol" : "33 kJ/mol"));
      out.push(text("lab", 386, 184, vi ? "đường cách nhau" : "a line for each"), text("lab", 386, 202, "10 kJ/mol"));
      out.push(text("lab", 386, 242, vi ? "mô hình" : "model"));
      return out.join("");
    },
  };
})());
