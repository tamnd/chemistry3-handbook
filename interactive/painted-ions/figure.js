/* P2, chapter 10: marked ions go from a full solution into the outer layer of a crystal, ion by ion. The game and the exact mean
   come from the Go model sims/P2/painted-ions in the bundle of P2. The colour of the marks is that of the chapter
   (figs/P2/_p2_02.py), mixed with the ink of the page so that it is light on a dark page. */
chbFigure("painted-ions", (function () {
  var W = 420, H = 262, WATER = 100, LAST = 60, MARK = "#0F6868";
  var COLS = 25, STEP = 7.6, L0 = 8, WET = 24, DRY = 108, X0 = 246, X1 = 410, Y0 = 214, Y1 = 34;

  function need(x, what) {
    if (x === null) throw new Error("the bundle P2 refuses " + what);
    return x;
  }
  var MIXED = "color-mix(in srgb, " + MARK + " 82%, var(--ink, #1a1a1a))";
  function X(k) { return X0 + (X1 - X0) * k / LAST; }
  function Y(m) { return Y0 - (Y0 - Y1) * m / WATER; }
  function line(cls, x1, y1, x2, y2) {
    return '<line class="' + cls + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>';
  }
  function text(cls, x, y, s, anchor, style) {
    return '<text class="' + cls + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function trace(v, end) { return need(chbSim.paintedIons.trace(WATER, v.layer, v.swap, v.seed, end), "the game"); }
  function places(v) { return need(chbSim.paintedIons.places(WATER, v.layer, v.swap, v.seed, v.t), "the ions"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = trace(v, v.t), wet = x[2 * v.t], at = places(v), i, never = 0, end = 100 * WATER / (WATER + v.layer);
      for (i = 0; i < WATER; i++) if (at[i] & 2) never++;
      return { wet: wet, dry: WATER - wet, mean: x[2 * v.t + 1], never: never, swap: v.swap, end: end,
        say: v.t === 0 ? "start" : x[2 * v.t + 1] - end < 1 ? "even" : "moving" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var at = places(v), x = trace(v, LAST), i, k, cx, cy, painted, fresh, pts = [];

      for (i = 0; i < at.length; i++) {
        painted = at[i] & 1; fresh = at[i] & 4;
        if (i < WATER) {       /* in the water: rows that are a little out of order, the same for every minute */
          k = (i * 37 + 11) % 100;
          cx = L0 + STEP * (i % COLS + 0.5) + (k % 10 - 4.5) * 0.22;
          cy = WET + 15 * (Math.floor(i / COLS) + 0.5) + (Math.floor(k / 10) - 4.5) * 0.8;
        } else {
          k = i - WATER;
          cx = L0 + STEP * (k % COLS + 0.5);
          cy = DRY + STEP * (Math.floor(k / COLS) + 0.5);
        }
        out.push('<circle cx="' + t.f2(cx) + '" cy="' + t.f2(cy) + '" r="' + (fresh ? 3.1 : 2.8) + '" style="fill:' +
          (painted ? MIXED : "color-mix(in srgb, var(--ink, #1a1a1a) 22%, transparent)") + (fresh ? ";stroke:var(--ink, #1a1a1a);stroke-width:1.1" : "") + '"/>');
      }
      out.push(text("num", L0, 14, vi ? "trong nước" : "in the water", "start"));
      out.push(text("num", L0, DRY - 5, vi ? "lớp ngoài của tinh thể" : "outer layer of the crystal", "start"));
      out.push('<circle cx="' + (L0 + 4) + '" cy="' + (H - 14) + '" r="3.1" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1.1"/>');
      out.push(text("num", L0 + 12, H - 10.5, vi ? "vừa đến trong phút cuối" : "came in the last minute", "start"));

      out.push(line("axis", X0, Y0, X1, Y0), line("axis", X0, Y0, X0, Y1 - 8));
      [0, 25, 50, 75, 100].forEach(function (q) { out.push(line("tick", X0 - 4, Y(q), X0, Y(q)), text("num", X0 - 7, Y(q) + 3.5, q, "end")); });
      [0, 20, 40, 60].forEach(function (q) { out.push(line("tick", X(q), Y0, X(q), Y0 + 4), text("num", X(q), Y0 + 16, q)); });
      out.push(text("num", (X0 + X1) / 2, Y0 + 31, vi ? "thời gian (phút)" : "time (min)"));
      out.push(text("num", X0 - 22, 14, vi ? "ion đánh dấu trong nước" : "marked ions in the water", "start"));
      for (k = 0; k <= LAST; k++) pts.push(t.f2(X(k)) + "," + t.f2(Y(x[2 * k + 1])));
      out.push('<polyline class="alt" points="' + pts.join(" ") + '"/>');
      for (k = 0; k <= v.t; k++) out.push('<circle cx="' + t.f2(X(k)) + '" cy="' + t.f2(Y(x[2 * k])) + '" r="' + (k === v.t ? 3.4 : 1.7) + '" style="fill:' + MIXED + '"/>');
      out.push(text("num", X1, Y(100) + 10, vi ? "chấm: ván này" : "dots: this game", "end"));
      out.push(text("num", X1, Y(100) + 23, vi ? "đường: trung bình" : "line: mean of many", "end"));
      return out.join("");
    },
  };
})());
