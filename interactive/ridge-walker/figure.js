/* P1, chapter 7: the photoelectron spectra of the elements 1 to 18 and the rooms that they fill. The depths in eV are those
   of figs/P1/_p1_07.py; see figure.yaml. */
chbFigure("ridge-walker", (function () {
  var W = 400, H = 300, MARK = "#0F6868", X0 = 12, X1 = 292, Y0 = 262, STEP = 12.6, HIGH = 5.6;
  var SYM = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar".split(" ");
  var NAME = ["1s", "2s", "2p", "3s", "3p"], ROOM = [2, 2, 6, 2, 6];
  var E = [[13.598], [24.587], [64.41, 5.392], [123.6, 9.323], [200.7, 12.93, 8.298], [284.2, 16.59, 11.26],
    [409.9, 20.33, 14.534], [543.1, 28.48, 13.618], [696.7, 37.86, 17.423], [870.2, 48.47, 21.565],
    [1070.8, 70.96, 37.99, 5.139], [1303, 88.7, 57.56, 7.646], [1559.6, 117.8, 72.55, 10.62, 5.986],
    [1839, 149.7, 99.42, 13.46, 8.152], [2145.5, 189, 135, 16.15, 10.487], [2472, 230.9, 162.5, 20.2, 10.36],
    [2822.4, 270, 200, 24.54, 12.968], [3205.9, 326.3, 248.4, 29.24, 15.76]];
  var HI = Math.log10(6000), LO = Math.log10(3);

  function fill(z) {
    var out = [], i = 0, n;
    while (z > 0) { n = Math.min(z, ROOM[i]); out.push(n); z -= n; i++; }
    return out;
  }
  function X(e) { return X0 + (X1 - X0) * (HI - Math.log10(e)) / (HI - LO); }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function peak(e, n, y, lit, t) {
    var pts = [], k;
    for (k = -30; k <= 30; k += 3) pts.push(t.f2(X(e) + 0.17 * k) + "," + t.f2(y - HIGH * n * Math.exp(-k * k / 200)));
    return '<polygon stroke-width="' + (lit ? 1.6 : 0.6) + '" fill="' + MARK + '" fill-opacity="' + (lit ? 0.55 : 0.1) + '" stroke="' + MARK +
      '" stroke-opacity="' + (lit ? 1 : 0.45) + '" points="' + pts.join(" ") + '"/>';
  }
  function up(x, y, s) {                       // the arrow of one electron, up (s = 1) or down (s = -1)
    var a = y + s * 6, b = y - s * 6;
    return '<line class="axis" x1="' + x + '" y1="' + a + '" x2="' + x + '" y2="' + b + '"/><path class="dot" d="M' + x + " " + b + "L" +
      (x - 2.2) + " " + (b + s * 4.4) + "L" + (x + 2.2) + " " + (b + s * 4.4) + 'Z"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var held = fill(v.z), i = held.length - 1, n = held[i];
      return { z: v.z, cheap: E[v.z - 1][i], held: n, deepest: E[v.z - 1][0], rows: held,
        say: n === ROOM[i] ? "full" : n === 1 ? "start" : "grow" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], z, y, i, k, x, rooms, n;
      for (z = 18; z > 0; z--) {
        y = Y0 - STEP * (z - 1);
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(y) + '" x2="' + X1 + '" y2="' + t.f2(y) + '"/>');
        fill(z).forEach(function (n, j) { out.push(peak(E[z - 1][j], n, y, false, t)); });
      }
      y = Y0 - STEP * (m.z - 1);
      out.push('<line class="axis" x1="' + X0 + '" y1="' + t.f2(y) + '" x2="' + X1 + '" y2="' + t.f2(y) + '"/>');
      m.rows.forEach(function (n, j) { out.push(peak(E[m.z - 1][j], n, y, true, t)); });
      out.push(text("lab", X1 + 14, y + 4, m.z + " " + SYM[m.z - 1], "start"));
      out.push('<line class="axis" x1="' + X0 + '" y1="' + (Y0 + 6) + '" x2="' + X1 + '" y2="' + (Y0 + 6) + '"/>');
      [1000, 100, 10].forEach(function (e) {
        out.push('<line class="axis" x1="' + t.f2(X(e)) + '" y1="' + (Y0 + 6) + '" x2="' + t.f2(X(e)) + '" y2="' + (Y0 + 10) + '"/>');
        out.push(text("num", X(e), Y0 + 20, e));
      });
      out.push(text("lab", (X0 + X1) / 2, Y0 + 34, t.lang === "vi" ? "độ sâu (eV), thang log" : "depth (eV), log scale"));
      // the rooms, the lowest at the bottom; they stand on the side of the picture that the row leaves free
      for (i = 0; i < 5; i++) {
        rooms = ROOM[i] / 2; n = m.rows[i] || 0;
        x = 336; y = (m.z > 9 ? 276 : 128) - 25 * i;
        out.push(text("num", x - 5, y - 4, NAME[i], "end"));
        for (k = 0; k < rooms; k++) {
          out.push('<rect class="axis" fill="none" x="' + (x + 17 * k) + '" y="' + (y - 17) + '" width="17" height="17"/>');
          if (n > k) out.push(up(x + 17 * k + (n > k + rooms ? 5.5 : 8.5), y - 8.5, 1));
          if (n > k + rooms) out.push(up(x + 17 * k + 11.5, y - 8.5, -1));
        }
      }
      return out.join("");
    },
  };
})());
