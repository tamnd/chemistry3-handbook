/* I3, chapter 11: the speed of the reactor with rhodium against the amounts of its four partners, as multiples of the start. rate = k [Rh] [CH3I]; methanol and carbon
   monoxide have the order zero until they get scarce. See figure.yaml. */
chbFigure("turn-up-the-iodomethane", (function () {
  var W = 480, H = 250, S = 0.01, X0 = 158, X1 = 338, SPEED = "#1D4ED8";
  var ROWS = [["rhodium", "#64748B", "rhodium"], ["iodomethane", "#9D174D", "iodomethane"], ["methanol", "#B45309", "methanol"], ["monoxide", "#0F6868", "carbon monoxide"]];
  function X(v) { return X0 + (X1 - X0) * v / 3; }
  function Y(s) { return 212 - 162 * Math.min(s, 9) / 9; }
  function enough(x) { return (1 + S) * x / (S + x); }          // 1 at the start, nearly 1 with more, 0 when nothing is left
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "start") + '" style="' + (style || "") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.rhodium * v.iodomethane * enough(v.methanol) * enough(v.monoxide), food = v.methanol !== 1 || v.monoxide !== 1, tools = v.rhodium !== 1 || v.iodomethane !== 1;
      return { speed: s, say: s === 0 ? "still" : v.methanol < 0.3 || v.monoxide < 0.3 ? "scarce" : tools ? (food ? "both" : "tools") : food ? "food" : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      ROWS.forEach(function (r, i) {
        var y = 50 + 40 * i, x = t.f2(X(v[r[0]]));
        out.push(word(12, y + 5, r[2]), '<line x1="' + X0 + '" y1="' + y + '" x2="' + X1 + '" y2="' + y + '" style="stroke:#94A3B8;stroke-width:4"/>');
        out.push('<line x1="' + X0 + '" y1="' + y + '" x2="' + x + '" y2="' + y + '" style="stroke:' + r[1] + ';stroke-width:4"/>');
        out.push('<line x1="' + X(1) + '" y1="' + (y - 9) + '" x2="' + X(1) + '" y2="' + (y + 9) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.4"/>');
        out.push('<circle cx="' + x + '" cy="' + y + '" r="8" style="fill:' + r[1] + ";stroke:" + r[1] + '"/>');
      });
      [0, 1, 2, 3].forEach(function (n) { out.push(word(X(n), 202, String(n), "middle")); });
      out.push(word((X0 + X1) / 2, 228, vi ? "số lần so với lúc đầu" : "times the amount at the start", "middle"));
      out.push('<rect x="404" y="' + Y(9) + '" width="44" height="' + (Y(0) - Y(9)) + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1"/>');
      out.push('<rect x="404" y="' + t.f2(Y(m.speed)) + '" width="44" height="' + t.f2(Y(0) - Y(m.speed)) + '" style="fill:' + SPEED + ";fill-opacity:0.55;stroke:" + SPEED + ';stroke-width:1.6"/>');
      [0, 3, 6, 9].forEach(function (s) { out.push(word(396, t.f2(Y(s) + 5), String(s), "end")); });
      out.push(word(426, 28, vi ? "tốc độ" : "speed", "middle"));
      return out.join("");
    },
  };
})());
