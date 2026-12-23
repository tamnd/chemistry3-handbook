/* P3, chapter 5: the entropy of butadiene and of water from 0 to 400 K, two stairs with two steps each. See figure.yaml. */
chbFigure("p3-stairs-of-entropy", (function () {
  var MATTER = "#B45309", WORK = "#1D4ED8", MELT = 164.24, BOIL = 268.74, ICE = 273.15, STEAM = 373.13;
  /* T in K, C and S in J/(mol K): butadiene as crystal and as liquid (1945), and ice with its rest of 3.4 at zero */
  var CRYSTAL = [[0.0, 0.0, 0.0], [5.0, 0.1574, 0.0541], [10.0, 1.2562, 0.422], [15.0, 4.0412, 1.3904], [20.0, 8.0716, 3.0728],
    [25.0, 12.6646, 5.3612], [30.0, 17.2739, 8.077], [35.0, 21.7046, 11.0741], [40.0, 25.7621, 14.2443], [45.0, 29.4679, 17.4957],
    [50.0, 32.8978, 20.7795], [55.0, 35.9977, 24.0634], [60.0, 38.6053, 27.3201], [65.0, 40.7476, 30.4958], [70.0, 43.0847, 33.5957],
    [75.0, 45.4055, 36.6523], [80.0, 47.6074, 39.6494], [85.0, 49.7822, 42.6032], [90.0, 51.8542, 45.5083], [95.0, 53.8504, 48.3648],
    [100.0, 55.7331, 51.1779], [105.0, 57.54, 53.937], [110.0, 59.3091, 56.6582], [115.0, 61.1971, 59.3361], [120.0, 63.215, 61.9816],
    [125.0, 65.3033, 64.6054], [130.0, 67.5213, 67.2076], [135.0, 69.9288, 69.7989], [140.0, 72.558, 72.3903], [145.0, 75.4252, 74.987],
    [150.0, 78.5576, 77.5946], [155.0, 82.1552, 80.2293], [160.0, 86.3858, 82.9018], [164.24, 90.573, 85.2172]];
  var LIQUID = [[164.24, 103.3838, 133.8363], [165.0, 103.3838, 134.3123], [170.0, 103.4379, 137.4014], [175.0, 103.6002, 140.3985], [180.0, 103.7625, 143.3199],
    [185.0, 103.9789, 146.1655], [190.0, 104.3035, 148.9408], [195.0, 104.628, 151.6566], [200.0, 105.0067, 154.3128], [205.0, 105.4936, 156.9096],
    [210.0, 106.0887, 159.4577], [215.0, 106.7379, 161.9625], [220.0, 107.2789, 164.424], [225.0, 108.0363, 166.8422], [230.0, 108.7396, 169.2226],
    [235.0, 109.5511, 171.5705], [240.0, 110.3085, 173.886], [245.0, 111.1741, 176.169], [250.0, 112.1478, 178.4249], [255.0, 113.0134, 180.6538],
    [260.0, 113.9872, 182.8556], [265.0, 115.0151, 185.0358], [270.0, 116.1512, 187.1998], [275.0, 117.3955, 189.3421], [280.0, 118.6398, 191.4682],
    [285.0, 119.9922, 193.5781], [290.0, 121.2906, 195.6772], [295.0, 122.7513, 197.7654], [298.16, 123.671, 199.08], [300.0, 124.212, 199.8428]];
  var COLD = [[0.0, 0.0, 3.4], [10.0, 0.267, 3.489], [20.0, 2.007, 4.208], [30.0, 4.155, 5.4279], [40.0, 6.087, 6.8878],
    [50.0, 7.882, 8.4389], [60.0, 9.594, 10.0273], [70.0, 11.24, 11.6298], [80.0, 12.817, 13.2337], [90.0, 14.321, 14.8301],
    [100.0, 15.748, 16.4128], [110.0, 17.103, 17.9773], [120.0, 18.399, 19.5211], [130.0, 19.651, 21.0432], [140.0, 20.876, 22.5443],
    [150.0, 22.09, 24.026], [160.0, 23.303, 25.4904], [170.0, 24.523, 26.9397], [180.0, 25.753, 28.3762], [190.0, 26.997, 29.802],
    [200.0, 28.254, 31.2187], [210.0, 29.524, 32.6279], [220.0, 30.807, 34.031], [230.0, 32.099, 35.4289], [240.0, 33.402, 36.8226],
    [250.0, 34.712, 38.2127], [260.0, 36.03, 39.5998], [270.0, 37.354, 40.9844], [273.15, 37.773, 41.4201]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  /* the two lines of a table round T, and the cubic curve between them with the slopes C/T at both ends */
  function pair(rows, T) { for (var i = 1; i < rows.length - 1 && T > rows[i][0];) i += 1; return [rows[i - 1], rows[i]]; }
  function ratio(r) { return r[0] ? r[1] / r[0] : 0; }
  function entropy(rows, T) {
    var p = pair(rows, T), a = p[0], b = p[1], w = b[0] - a[0], x = (T - a[0]) / w, y = 1 - x;
    return (1 + 2 * x) * y * y * a[2] + x * y * y * w * ratio(a) + x * x * (3 - 2 * x) * b[2] - x * x * y * w * ratio(b);
  }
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
  var G = box(38, 428, 26, 246, 400, 300), GAS = entropy(LIQUID, BOIL) + 83.64;
  function butadiene(T) { return T <= MELT ? entropy(CRYSTAL, T) : T <= BOIL ? entropy(LIQUID, T) : GAS + (278.8 - GAS) * Math.min(1, (T - BOIL) / (298.15 - BOIL)); }
  function fluid(T) { return 69.95 + 75.4 * Math.log(T / 298.15); }
  function water(T) { return T <= ICE ? entropy(COLD, T) : T <= STEAM ? fluid(T) : fluid(STEAM) + 108.95 + 36 * Math.log(T / STEAM); }
  function stairs(f, stops) {
    var pts = [], i, k;
    for (i = 1; i < stops.length; i++) for (k = 0; k <= 40; k++) { var T = stops[i - 1] + (stops[i] - stops[i - 1]) * k / 40; pts.push([T, f(k ? T : T + 1e-7)]); }
    return pts;
  }
  return {
    view: "0 0 440 282",
    model: function (v) {
      return { b: butadiene(v.T), w: water(v.T), say: v.T <= MELT ? "solid" : v.T <= BOIL ? "first" : v.T <= ICE ? "second" : v.T <= STEAM ? "third" : "fourth" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", x = f1(G.x(v.T));
      return '<rect class="bg" x="0" y="0" width="440" height="282"/>' + frame(G, [0, 100, 200, 300, 400], [0, 50, 100, 150, 200, 250, 300]) +
        '<line x1="' + x + '" y1="246" x2="' + x + '" y2="26" stroke-width="1.2" stroke-dasharray="4 4" style="' + ink("stroke", "#475569") + '"/>' +
        line(G, stairs(butadiene, [0, MELT, BOIL, 298.15]), MATTER) + line(G, stairs(water, [0, ICE, STEAM, 400]), WORK) +
        dot(G, [Math.min(v.T, 298.15), m.b], MATTER) + dot(G, [v.T, m.w], WORK) +
        '<text class="lab" x="60" y="150" style="' + ink("fill", MATTER) + '">butadien' + (vi ? "" : "e") + '</text><text class="lab" x="250" y="236" style="' + ink("fill", WORK) + '">' + (vi ? "nước" : "water") + "</text>" +
        '<text class="num" x="8" y="13">S, J/(mol K)</text><text class="num" x="233" y="278" text-anchor="middle">' + (vi ? "nhiệt độ, K" : "temperature in K") + "</text>";
    }
  };
})());
