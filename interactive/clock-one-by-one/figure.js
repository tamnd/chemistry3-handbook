/* P2, chapter 6: the vitamin C clock in three views, the glass, a box with single molecules and the curves. The glass
   and the curves follow the rate equations (chbSim.oneByOne.curve); the box is one run with random events
   (chbSim.oneByOne.box) in a volume that holds 42 iodine atoms and n molecules of vitamin C. Both are the Go
   simulation sims/P2/one-by-one in the WebAssembly bundle of P2. The same colour means the same substance in the three
   views: blue is iodine, the accent is vitamin C, grey is iodide. The glass is drawn blue as soon as the curve
   has more iodine than vitamin C; the depth of the blue is drawn and not measured. */
chbFigure("clock-one-by-one", (function () {
  var W = 400, H = 216, BLUE = "#3f63c4";
  var ATOMS = 42, M0 = 6.8718, C1 = 3.263 / 20;   // mmol/L: all iodine atoms, and one molecule of vitamin C in the box
  var K0 = 0.57e-3, K1 = 5.7, SEED = 2019, END = 300, NT = 301;
  var BX = 104, BY = 34, COLS = 7, ROWS = 9, CELL = 13;                // the box of the molecules
  var X0 = 238, X1 = 384, Y0 = 152, Y1 = 40, TOP = 7;                 // the graph

  function need(x, what) {
    if (x === null) throw new Error("the bundle P2 refuses " + what);
    return x;
  }
  var kept = {};
  function mix(n) {                         // the smooth clock with the vitamin C of n molecules in the box
    var c0 = n * C1;
    if (!kept[n]) {
      kept[n] = { c0: c0, y: need(chbSim.oneByOne.curve(c0, M0, K0, K1, END, NT), "the curve"),
        at: need(chbSim.oneByOne.switch(c0, M0, K0, K1), "the switch") };
    }
    return kept[n];
  }
  function box(n, run) {
    var key = n + "/" + run, c0 = n * C1;
    if (!kept[key]) {
      kept[key] = { y: need(chbSim.oneByOne.box(c0, M0, K0, K1, n, SEED, run, END, NT), "the box"),
        at: need(chbSim.oneByOne.boxSwitch(c0, M0, K0, K1, n, SEED, run), "the switch of the box") };
    }
    return kept[key];
  }

  // The cells of the box in a mixed order: a fixed shuffle, so that a molecule keeps its place.
  var cells = (function () {
    var out = [], x = 2019, i, j, c;
    for (i = 0; i < COLS * ROWS; i++) out.push(i);
    for (i = out.length - 1; i > 0; i--) {
      x = x * 16807 % 2147483647;
      j = x % (i + 1);
      c = out[i]; out[i] = out[j]; out[j] = c;
    }
    return out.map(function (k) { return [BX + CELL * (k % COLS + 0.5), BY + CELL * (Math.floor(k / COLS) + 0.5)]; });
  })();

  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(c) { return Y0 - (Y0 - Y1) * c / TOP; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function ion(x, y) { return '<circle class="gone" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="2.5"/>'; }
  function iodine(x, y) {
    return '<circle fill="' + BLUE + '" cx="' + (x - 2.6).toFixed(1) + '" cy="' + y.toFixed(1) + '" r="3.1"/>' +
      '<circle fill="' + BLUE + '" cx="' + (x + 2.6).toFixed(1) + '" cy="' + y.toFixed(1) + '" r="3.1"/>';
  }
  function diamond(cls, x, y) {
    return '<path class="' + cls + '" d="M' + x.toFixed(1) + "," + (y - 4.4).toFixed(1) + " l4.4,4.4 -4.4,4.4 -4.4,-4.4 z" + '"/>';
  }
  function line(cls, y, k, scale, stroke) {     // one substance of a list with three numbers for each time
    var pts = [], i, last = null, v;
    for (i = 0; i < NT; i++) {
      v = y[3 * i + k] * scale;
      if (cls === "stair" && last !== null && v !== last) pts.push(X(i).toFixed(2) + "," + Y(last).toFixed(2));
      if (cls !== "stair" || v !== last || i === NT - 1) pts.push(X(i).toFixed(2) + "," + Y(v).toFixed(2));
      last = v;
    }
    return '<polyline fill="none" stroke-linejoin="round" ' + stroke + ' points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = mix(v.n), b = box(v.n, v.run), i = 3 * v.t;
      var glass = v.t >= s.at, small = v.t >= b.at;
      return { t: v.t, c0: s.c0, at: s.at, mine: b.at, i2: b.y[i + 1], vc: b.y[i + 2],
        say: v.t === 0 ? "start" : glass ? (small ? "blue" : "late") : small ? "early" : "clear" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = mix(v.n).y, b = box(v.n, v.run).y, out = [], i;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 48, 18, vi ? "điều ta thấy" : "what you see"));
      out.push(text("lab", 149, 18, vi ? "điều các hạt làm" : "what the particles do"));
      out.push(text("lab", 311, 18, vi ? "điều ta viết" : "what the symbols say"));

      // the glass: the starch turns blue at the switch, and a small excess of iodine is enough
      var more = s[3 * v.t + 1] - s[3 * v.t + 2], deep = more > 0 ? 0.3 + 0.62 * (1 - Math.exp(-more / 0.08)) : 0;
      out.push('<rect class="fill-grid" x="15" y="66" width="66" height="85" rx="5" fill-opacity="0.45"/>');
      out.push('<rect fill="' + BLUE + '" x="15" y="66" width="66" height="85" rx="5" fill-opacity="' + t.f2(deep) + '"/>');
      out.push('<line class="level" x1="14" y1="66" x2="82" y2="66"/>');
      out.push('<path class="glass" d="M10,34 Q14,35 14,40 L14,145 Q14,152 21,152 L75,152 Q82,152 82,145 L82,34"/>');
      out.push(text("lab", 48, 172, t.num(v.t, 0) + " s"));

      // the box: 21 cells for pairs of iodine atoms, then the vitamin C
      out.push('<rect class="box" x="' + BX + '" y="' + BY + '" width="' + COLS * CELL + '" height="' + ROWS * CELL + '" rx="3"/>');
      for (i = 0; i < ATOMS / 2; i++) {
        var p = cells[i];
        out.push(i < m.i2 ? iodine(p[0], p[1]) : ion(p[0] - 3.2, p[1] + 1.6) + ion(p[0] + 3.2, p[1] - 1.6));
      }
      for (i = 0; i < v.n; i++) {
        var q = cells[ATOMS / 2 + i];
        out.push(diamond(i < m.vc ? "fill-a" : "gone", q[0], q[1]));
      }
      out.push(ion(108, 163), text("num", 114, 166.5, "I⁻", "start"));
      out.push(iodine(150, 163), text("num", 159, 166.5, "iodine", "start"));
      out.push(diamond("fill-a", 108, 178), text("num", 116, 181.5, "vitamin C", "start"));
      out.push(diamond("gone", 108, 193), text("num", 116, 196.5, vi ? "vitamin C đã dùng" : "vitamin C, used", "start"));

      // the graph: smooth curves for the glass, stairs for the box
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 6) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [0, 100, 200, 300].forEach(function (x) {
        out.push('<line class="tick" x1="' + X(x) + '" y1="' + Y0 + '" x2="' + X(x) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(text("num", X(x), Y0 + 15, x));
      });
      [0, 2, 4, 6].forEach(function (c) {
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + Y(c) + '" x2="' + X0 + '" y2="' + Y(c) + '"/>');
        out.push(text("num", X0 - 6, Y(c) + 3.5, c, "end"));
      });
      out.push(text("num", X1 + 6, Y0 + 29, vi ? "thời gian (s)" : "time (s)", "end"));
      out.push(text("num", X0 + 5, Y1 - 5, "mmol/L", "start"));
      out.push(line("smooth", s, 0, 1, 'class="muted"'));
      out.push(line("stair", b, 1, C1, 'stroke="' + BLUE + '" stroke-width="0.9" stroke-opacity="0.8"'));
      out.push(line("stair", b, 2, C1, 'class="soft-line" stroke="currentColor" stroke-width="0.9" stroke-opacity="0.55"'));
      out.push(line("smooth", s, 1, 1, 'stroke="' + BLUE + '" stroke-width="2"'));
      out.push(line("smooth", s, 2, 1, 'class="path"'));
      out.push('<line class="ref" x1="' + t.f2(X(v.t)) + '" y1="' + Y0 + '" x2="' + t.f2(X(v.t)) + '" y2="' + Y1 + '"/>');
      out.push('<circle class="dot-a" cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(Y(s[3 * v.t + 2])) + '" r="3.2"/>');
      out.push('<circle fill="' + BLUE + '" cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(Y(s[3 * v.t + 1])) + '" r="3.2"/>');
      return out.join("");
    },
  };
})());
