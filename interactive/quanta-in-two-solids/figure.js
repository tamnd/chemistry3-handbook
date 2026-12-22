/* P2, chapter 4: two solids that share packets of energy. Left, the places at the start; middle, the same places after
   the chosen steps; right, the packets in solid A against the steps, with the long-run average as a dashed line. All
   numbers come from the Go simulation sims/P2/two-blocks (chbSim.twoBlocks) in the WebAssembly bundle of P2. Solid A is
   drawn in orange and solid B in the accent, as in the still picture. */
chbFigure("quanta-in-two-solids", (function () {
  var W = 400, H = 236, HOT = "#c2681c", SEED = 1877, RUN = 1, QB = 10, END = 1000;
  var CELL = 11, COLS = 10, XS = [18, 138], TOP = 34, GAP = 14;        // two blocks one above the other, ten places wide
  var X0 = 282, X1 = 388, Y0 = 176, Y1 = 44;
  var SPOTS = [[], [[0, 0]], [[-1, 0], [1, 0]], [[-1, -1], [1, -1], [0, 1]], [[-1, -1], [1, -1], [-1, 1], [1, 1]],
    [[-1, -1], [1, -1], [-1, 1], [1, 1], [0, 0]], [[-1, -1], [1, -1], [-1, 0], [1, 0], [-1, 1], [1, 1]]];

  function need(x, what) {
    if (x === null) throw new Error("the bundle P2 refuses " + what);
    return x;
  }
  var kept = {};
  function trace(v) {
    var key = [v.a, v.b, v.q].join("/");
    if (!kept[key]) kept[key] = need(chbSim.twoBlocks.trace(v.a, v.b, v.q, QB, SEED, RUN, END), "the trace");
    return kept[key];
  }
  function places(v, steps) { return need(chbSim.twoBlocks.places(v.a, v.b, v.q, QB, SEED, RUN, steps), "the places"); }

  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>";
  }
  function solid(x, y, list, look) {
    var out = [];
    list.forEach(function (n, i) {
      var px = x + CELL * (i % COLS), py = y + CELL * Math.floor(i / COLS), mx = px + CELL / 2, my = py + CELL / 2;
      out.push('<rect class="box" x="' + px + '" y="' + py + '" width="' + CELL + '" height="' + CELL + '" stroke-width="0.5"/>');
      if (n < SPOTS.length) {
        SPOTS[n].forEach(function (s) { out.push("<circle " + look + ' cx="' + (mx + 2.9 * s[0]).toFixed(1) + '" cy="' + (my + 2.9 * s[1]).toFixed(1) + '" r="1.5"/>'); });
      } else {
        out.push(text("num", mx, my + 3.2, n, "middle", ' style="font-size:8.5px"'));
      }
    });
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var na = trace(v)[v.t], q = v.q + QB, n = v.a + v.b, mean = q * v.a / n;
      var sd = Math.sqrt(q * v.a * v.b * (n + q) / (n * n * (n + 1)));   // the spread of the counted ways
      return { t: v.t, na: na, nb: q - na, pa: na / v.a, pb: (q - na) / v.b, mean: mean,
        say: v.t === 0 ? "start" : Math.abs(na - mean) <= sd ? "near" : na > mean ? "above" : "below" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", y = trace(v), q = v.q + QB, i;
      var hot = 'fill="' + HOT + '"', yb = TOP + CELL * Math.ceil(v.a / COLS) + GAP;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, v.t].forEach(function (steps, k) {
        var list = Array.from(places(v, steps));
        out.push(text("lab", XS[k] + 55, 20, k ? (vi ? "sau " + steps + " bước" : "after " + steps + " steps") : (vi ? "lúc đầu" : "at the start")));
        out.push(solid(XS[k], TOP, list.slice(0, v.a), hot), solid(XS[k], yb, list.slice(v.a), 'class="fill-a"'));
      });
      out.push(text("lab", 9, TOP + 10, "A"), text("lab", 9, yb + 10, "B"));
      out.push(text("num", 18, H - 10, vi ? "mỗi ô là một chỗ, mỗi chấm là một gói" : "a square is a place, a dot is a packet", "start"));

      function X(s) { return X0 + (X1 - X0) * s / END; }
      function Y(n) { return Y0 - (Y0 - Y1) * n / q; }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 5) + '" y2="' + Y0 + '"/>', '<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [0, 500, 1000].forEach(function (s) { out.push(text("num", X(s), Y0 + 15, s)); });
      [0, q].forEach(function (n) { out.push(text("num", X0 - 5, Y(n) + 3.5, n, "end")); });
      out.push(text("lab", (X0 + X1) / 2, Y0 + 32, vi ? "số bước" : "steps"), text("lab", (X0 + X1) / 2, 20, vi ? "số gói trong A" : "packets in A"));
      out.push('<line class="ref" x1="' + X0 + '" y1="' + t.f2(Y(m.mean)) + '" x2="' + X1 + '" y2="' + t.f2(Y(m.mean)) + '"/>');
      var pts = [];
      for (i = 0; i <= v.t; i += 5) pts.push(t.f2(X(i)) + "," + t.f2(Y(y[i])));
      out.push('<polyline fill="none" stroke="' + HOT + '" stroke-width="1.4" points="' + pts.join(" ") + '"/>');
      out.push("<circle " + hot + ' cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(Y(m.na)) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());
