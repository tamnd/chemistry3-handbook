/* I3, chapter 10: the speed of a hydrogenation against free phosphine, computed from rate = k [Rh] / (1 + [P] / K), and the two shares of the metal. See figure.yaml. */
chbFigure("more-phosphine-less-speed", (function () {
  var W = 480, H = 280, WAIT = "#7C3AED", WORK = "#1D4ED8", CURVE = "#BE123C";
  var X0 = 56, X1 = 296, Y0 = 220, Y1 = 50;
  function X(p) { return X0 + (X1 - X0) * p / 20; }
  function Y(s) { return Y0 - (Y0 - Y1) * s / 100; }
  function speed(p) { return 100 / (1 + p); }
  function word(x, y, s, side) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "start") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "phosphine" },
    model: function (v) {
      var s = speed(v.phosphine);
      return { works: s, waits: 100 - s, say: v.phosphine === 0 ? "none" : v.phosphine < 1 ? "little" : v.phosphine === 1 ? "same" : v.phosphine < 10 ? "more" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = [], k;
      [0, 50, 100].forEach(function (s) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(s)) + '" x2="' + X1 + '" y2="' + t.f2(Y(s)) + '"/>', word(X0 - 8, t.f2(Y(s) + 4), String(s), "end"));
      });
      [0, 5, 10, 15, 20].forEach(function (p) { out.push('<line class="axis" x1="' + X(p) + '" y1="' + Y0 + '" x2="' + X(p) + '" y2="' + (Y0 + 5) + '"/>', word(X(p), Y0 + 20, String(p), "middle")); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(word(14, 26, vi ? "tốc độ, %, tính ra" : "speed in %, computed"), word((X0 + X1) / 2, Y0 + 44, vi ? "phosphine tự do, tính bằng số lần K" : "free phosphine, in multiples of K", "middle"));
      for (k = 0; k <= 100; k += 1) d.push(t.f2(X(k / 5)) + "," + t.f2(Y(speed(k / 5))));
      out.push('<polyline points="' + d.join(" ") + '" style="fill:none;stroke:' + CURVE + ';stroke-width:2.4"/>');
      out.push('<line x1="' + t.f2(X(v.phosphine)) + '" y1="' + Y0 + '" x2="' + t.f2(X(v.phosphine)) + '" y2="' + t.f2(Y(m.works)) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1;stroke-dasharray:4 3"/>');
      out.push('<circle cx="' + t.f2(X(v.phosphine)) + '" cy="' + t.f2(Y(m.works)) + '" r="6" style="fill:' + CURVE + ";stroke:" + CURVE + '"/>');
      [[338, m.waits, vi ? "đang chờ" : "waits", WAIT], [416, m.works, vi ? "làm việc" : "works", WORK]].forEach(function (b) {
        out.push('<rect x="' + (b[0] - 20) + '" y="' + Y1 + '" width="40" height="' + (Y0 - Y1) + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1"/>');
        out.push('<rect x="' + (b[0] - 20) + '" y="' + t.f2(Y(b[1])) + '" width="40" height="' + t.f2(Y0 - Y(b[1])) + '" style="fill:' + b[3] + ';fill-opacity:0.55;stroke:' + b[3] + ';stroke-width:1.6"/>');
        out.push(word(b[0], Y0 + 20, b[2], "middle"));
      });
      out.push(word(377, 26, vi ? "phần của kim loại" : "share of the metal", "middle"));
      return out.join("");
    },
  };
})());
