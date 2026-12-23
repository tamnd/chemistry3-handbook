/* I1, chapter 10: liquid sulfur between 120 and 330 °C, with 32 rings of eight atoms. See figure.yaml. */
chbFigure("heat-the-sulfur", (function () {
  var W = 440, H = 300, COLS = 8, ROWS = 4, CW = 52, CH = 68, X0 = 12, Y0 = 14, DH = 16000, R = 8.314, FLOOR = 432, SULFUR = "#E6C62F";
  var LIQUID = [[120, 247, 226, 120], [160, 244, 212, 90], [190, 226, 150, 60], [300, 170, 50, 30], [330, 160, 40, 26]];
  // a path through all the cells, to the right in one row and to the left in the next
  function cell(i) {
    var row = Math.floor(i / COLS), col = i % COLS;
    return [X0 + CW * ((row % 2 ? COLS - 1 - col : col) + 0.5), Y0 + CH * (row + 0.5)];
  }
  function between(list, x) {
    var i = 1, a, b, k;
    while (i < list.length - 1 && list[i][0] < x) i++;
    a = list[i - 1]; b = list[i]; k = Math.max(0, Math.min(1, (x - a[0]) / (b[0] - a[0])));
    return "rgb(" + [1, 2, 3].map(function (j) { return Math.round(a[j] + k * (b[j] - a[j])); }).join(",") + ")";
  }
  function open(m) { return Math.round(COLS * ROWS * (1 - m)); }
  // how the opened rings are shared out. The number of chains is drawn, not computed.
  function chains(n, t) {
    var many = Math.min(n, n ? t < 200 ? 1 : t < 240 ? 2 : t < 290 ? 3 : 4 : 0), out = [], k;
    for (k = 0; k < many; k++) out.push(Math.floor((n + k) / many));
    return out;
  }
  function ball(p, dark, t) {
    return '<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="4.2" fill="' + SULFUR + '" stroke="#1a1a1a" stroke-width="0.8"/>' + (dark ? '<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="2" fill="#1a1a1a"/>' : "");
  }
  function row(pts, closed, t) {
    var d = pts.map(function (p, i) { return (i ? "L" : "M") + t.f2(p[0]) + " " + t.f2(p[1]); }).join("") + (closed ? "Z" : "");
    return '<path d="' + d + '" style="fill:none;stroke:#3F4650;stroke-width:2"/>' + pts.map(function (p, i) { return ball(p, !closed && (i === 0 || i === pts.length - 1), t); }).join("");
  }
  function ring(i) {
    var c = cell(i), spin = i * 1.9, out = [], k, x, y;
    for (k = 0; k < 8; k++) {
      x = 14 * Math.cos(Math.PI * k / 4 + 0.2); y = 7 * Math.sin(Math.PI * k / 4 + 0.2) + (k % 2 ? 4 : -4);
      out.push([c[0] + x * Math.cos(spin) - y * Math.sin(spin), c[1] + 5 * Math.sin(3 * i) + x * Math.sin(spin) + y * Math.cos(spin)]);
    }
    return out;
  }
  // a wavy line through n cells, then 8 n atoms at equal steps on it, a little to the left and to the right
  function chain(first, n) {
    var fine = [], far = [0], out = [], k, s, i, a, b, d, w, step, f;
    for (k = 0; k <= 60 * n; k++) {
      s = first - 0.42 + (n - 0.16) * k / (60 * n);
      i = Math.max(first, Math.min(first + n - 2, Math.floor(s)));
      a = cell(i); b = cell(i + 1); f = s - i;
      if (a[1] !== b[1] && f > 1) { a = b; f -= 1; i += 1; }          // the line has turned into the next row
      if (n === 1 || a[1] !== b[1] && f < 0 || a === b) b = [a[0] + (Math.floor(i / COLS) % 2 ? -CW : CW), a[1]];
      w = (a[1] === b[1] ? 15 : 4) * Math.sin(2 * Math.PI * (s - first) / 1.4);
      fine.push(a[1] === b[1] ? [a[0] + f * (b[0] - a[0]), a[1] + w] : [a[0] + w, a[1] + f * (b[1] - a[1])]);
      if (k) far.push(far[k - 1] + Math.hypot(fine[k][0] - fine[k - 1][0], fine[k][1] - fine[k - 1][1]));
    }
    step = far[far.length - 1] / (8 * n - 1);
    for (k = 0, i = 1; k < 8 * n; k++) {
      while (i < far.length - 1 && far[i] < k * step) i++;
      a = fine[i - 1]; b = fine[i]; d = far[i] - far[i - 1]; f = (k * step - far[i - 1]) / d; w = k % 2 ? 2.2 : -2.2;
      out.push([a[0] + f * (b[0] - a[0]) - w * (b[1] - a[1]) / d, a[1] + f * (b[1] - a[1]) + w * (b[0] - a[0]) / d]);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var T = v.t + 273.15, r = T <= FLOOR ? 1 : Math.exp(DH / R * (1 / T - 1 / FLOOR));
      return { kelvin: T, rings: 100 * r, chains: 100 * (1 - r), say: T <= FLOOR ? "below" : v.t < 200 ? "stiff" : v.t < 290 ? "more" : "hot" };
    },
    draw: function (v, m, t) {
      var list = chains(open(m.rings / 100), v.t), used = list.reduce(function (a, b) { return a + b; }, 0), free = COLS * ROWS - used, i = 0, out = [], k, j, gap;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '" fill="' + between(LIQUID, v.t) + '" style="fill:' + between(LIQUID, v.t) + '"/>');
      for (k = 0; k <= list.length; k++) {
        gap = Math.floor((free + k) / (list.length + 1));
        for (j = 0; j < gap; j++) out.push(row(ring(i++), true, t));
        if (k < list.length) { out.push(row(chain(i, list[k]), false, t)); i += list[k]; }
      }
      return out.join("");
    }
  };
})());
