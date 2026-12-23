/* P3, chapter 5: the heat capacity of benzoic acid against the third power of the temperature, with a straight line through zero and the value at 4 K. See figure.yaml. */
chbFigure("p3-cold-end", (function () {
  var HEAT = "#BE123C", STOCK = "#475569", A = 0.1242 / 64;
  /* T in K and C in J/(mol K), from the table of 1951; below 13 K from the formula of Debye */
  var DATA = [[0.0, 0.0], [2.0, 0.0155], [4.0, 0.1242], [6.0, 0.4191], [8.0, 0.9924], [10.0, 1.923], [12.0, 3.242], [14.0, 4.932], [16.0, 6.824]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  /* the two lines of the table round T */
  function pair(rows, T) { for (var i = 1; i < rows.length - 1 && T > rows[i][0];) i += 1; return [rows[i - 1], rows[i]]; }
  function f1(x) { return x.toFixed(1); }
  /* a frame with its curves: box in pixels, ranges, ticks */
  function frame(g, xt, yt) {
    var out = "";
    yt.forEach(function (k) {
      out += (k ? '<line class="grid" x1="' + g.l + '" y1="' + f1(g.y(k)) + '" x2="' + g.r + '" y2="' + f1(g.y(k)) + '"/>' : "") +
        '<text class="num" x="' + (g.l - 5) + '" y="' + f1(g.y(k) + 4) + '" text-anchor="end">' + k + "</text>";
    });
    xt.forEach(function (k) {
      out += '<line class="axis" x1="' + f1(g.x(k)) + '" y1="' + g.b + '" x2="' + f1(g.x(k)) + '" y2="' + (g.b + 4) + '"/><text class="num" x="' + f1(g.x(k)) + '" y="' + (g.b + 16) +
        '" text-anchor="middle">' + k + "</text>";
    });
    return out + '<line class="axis" x1="' + g.l + '" y1="' + g.b + '" x2="' + g.r + '" y2="' + g.b + '"/><line class="axis" x1="' + g.l + '" y1="' + g.b + '" x2="' + g.l + '" y2="' + g.t + '"/>';
  }
  function box(l, r, t, b, xm, ym) {
    return { l: l, r: r, t: t, b: b, x: function (v) { return l + (r - l) * v / xm; }, y: function (v) { return b - (b - t) * v / ym; } };
  }
  function way(g, pts) { return pts.map(function (p) { return f1(g.x(p[0])) + "," + f1(g.y(p[1])); }).join(" "); }
  function line(g, pts, hex, more) { return '<polyline points="' + way(g, pts) + '" fill="none" stroke-width="2.2" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function dot(g, p, hex, hollow) {
    return '<circle cx="' + f1(g.x(p[0])) + '" cy="' + f1(g.y(p[1])) + '" r="' + (hollow ? 3 : 5) + '" stroke-width="1.4" style="' + (hollow ? "fill:var(--paper, #ffffff);" + ink("stroke", hex) : ink("fill", hex)) + '"/>';
  }
  var G = box(36, 428, 24, 214, 4300, 8.6);
  function cube(T) { return T * T * T; }
  function table(T) { var p = pair(DATA, T), a = cube(p[0][0]), b = cube(p[1][0]); return p[0][1] + (p[1][1] - p[0][1]) * (cube(T) - a) / (b - a); }
  return {
    view: "0 0 440 262",
    model: function (v) {
      var line = A * cube(v.T), real = table(v.T), miss = v.T ? 100 * (line - real) / real : 0;
      return { line: line, table: real, miss: miss, say: v.T < 4 ? "tiny" : miss < 2 ? "together" : miss < 5 ? "leaves" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="440" height="262"/>' + frame(G, [], [0, 2, 4, 6, 8]), x = f1(G.x(cube(v.T)));
      [6, 8, 10, 12, 14, 16].forEach(function (T) {
        var u = f1(G.x(cube(T)));
        out += '<line class="axis" x1="' + u + '" y1="214" x2="' + u + '" y2="218"/><text class="num" x="' + u + '" y="230" text-anchor="middle">' + T + ' K</text><text class="num" x="' + u + '" y="243" text-anchor="middle">' + cube(T) + "</text>";
      });
      out += line(G, [[0, 0], [4096, A * 4096]], STOCK, 'stroke-dasharray="6 4"') + line(G, DATA.map(function (r) { return [cube(r[0]), r[1]]; }), HEAT);
      DATA.forEach(function (r) { out += dot(G, [cube(r[0]), r[1]], HEAT, r[0] < 13); });
      out += '<line x1="' + x + '" y1="214" x2="' + x + '" y2="' + f1(G.y(m.line)) + '" stroke-width="1.4" style="' + ink("stroke", STOCK) + '"/>' + dot(G, [cube(v.T), m.line], STOCK) + dot(G, [cube(v.T), m.table], HEAT);
      return out + '<text class="num" x="8" y="13">C, J/(mol K)</text><text class="num" x="232" y="258" text-anchor="middle">T³, K³</text>' +
        [[36, true, vi ? "từ công thức của Debye" : "from the formula of Debye"], [54, false, vi ? "đo được" : "measured"]].map(function (e) {
          return '<circle cx="54" cy="' + e[0] + '" r="' + (e[1] ? 3 : 5) + '" stroke-width="1.4" style="' + (e[1] ? "fill:var(--paper, #ffffff);" + ink("stroke", HEAT) : ink("fill", HEAT)) + '"/><text class="lab" x="64" y="' + (e[0] + 4) + '">' + e[2] + "</text>";
        }).join("");
    }
  };
})());
