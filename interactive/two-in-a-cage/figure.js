/* P4, chapter 12: two walkers on squared paper by the rules of the lab. See figure.yaml. The throws come from the short rule in
   figs/P4/_p4_12.py, so that the reader and the page play the same games. */
chbFigure("two-in-a-cage", (function () {

  var W = 460, H = 250, S = 19, LONG = 2147483647, STEP = { 1: [0, 1], 2: [1, 0], 3: [0, -1], 4: [-1, 0], 5: [0, 0], 6: [0, 0] };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function apart(s) { return Math.abs(s[0][0] - s[1][0]) + Math.abs(s[0][1] - s[1][1]); }
  function game(n) {
    var x = 1000 * n + 7, a = [0, 0], b = [1, 0], out = [[a, b]];
    function go(me, other) {
      x = x * 48271 % LONG;
      var d = STEP[1 + Math.floor(6 * x / LONG)], q = [me[0] + d[0], me[1] + d[1]];
      return q[0] === other[0] && q[1] === other[1] ? me : q;
    }
    while (apart([a, b]) < 4) { a = go(a, b); b = go(b, a); out.push([a, b]); }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var run = game(v.visit), n = Math.min(v.turn, run.length - 1), touches = 0, i;
      for (i = 1; i <= n; i++) if (apart(run[i]) === 1) touches++;
      return { turns: n, touches: touches, apart: apart(run[n]),
        say: n === 0 ? "start" : n === run.length - 1 ? "parted" : apart(run[n]) === 1 ? "beside" : "near" };
    },
    draw: function (v, m, t) {
      var out = [], run = game(v.visit), all = run.reduce(function (o, s) { return o.concat(s); }, []), i, k, x0 = 14, y0 = 11, N = 12;
      function mid(j) { var u = all.map(function (p) { return p[j]; }); return Math.floor((Math.min.apply(null, u) + Math.max.apply(null, u)) / 2); }
      var cx = 5 - mid(0), cy = 5 - mid(1);
      function X(p) { return x0 + S * (p[0] + cx + 0.5); }
      function Y(p) { return y0 + S * (N - (p[1] + cy) - 0.5); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i <= N; i++) out.push(line("grid", x0 + S * i, y0, x0 + S * i, y0 + S * N), line("grid", x0, y0 + S * i, x0 + S * N, y0 + S * i));
      [["#1D4ED8", -2, "A"], ["#BE123C", 2, "B"]].forEach(function (who, j) {
        var pts = run.slice(0, m.turns + 1).map(function (s) { return t.f2(X(s[j]) + who[1]) + "," + t.f2(Y(s[j]) + who[1]); });
        out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", who[0]) + ' points="' + pts.join(" ") + '"/>');
        out.push('<circle r="2.6" ' + ink("fill", who[0]) + ' cx="' + pts[0].split(",")[0] + '" cy="' + pts[0].split(",")[1] + '"/>');
        var p = run[m.turns][j];
        out.push('<circle r="8.6" fill="' + who[0] + '" cx="' + t.f2(X(p)) + '" cy="' + t.f2(Y(p)) + '"/>', text("num", X(p), Y(p) + 4, who[2], "middle", ' style="fill:#fff"'));
      });
      out.push(text("lab", 262, 40, t.lang === "vi" ? "sau mỗi lượt: chạm hay không" : "after each turn: a touch or not", "start"));
      for (k = 1; k <= m.turns; k++) {
        var hit = apart(run[k]) === 1;
        out.push('<circle r="6" stroke-width="1.6" ' + ink("stroke", "#86198F") + ' fill="' + (hit ? "#86198F" : "none") + '" cx="' + t.f2(270 + 20 * ((k - 1) % 9)) + '" cy="' + t.f2(64 + 22 * Math.floor((k - 1) / 9)) + '"/>');
      }
      return out.join("");
    },
  };
})());
