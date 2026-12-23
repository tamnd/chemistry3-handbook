/* P3, chapter 1: one mole of an ideal gas of single atoms goes from 10 L and 300 K to 20 L and 360 K. The reader takes way 1 or way 2
   and walks along it; see figure.yaml. The colours are those of figs/P3/p3-01-two-ways-one-state.py. */
chbFigure("two-ways-one-state", (function () {
  var W = 400, H = 240, R = 8.314462618, V1 = 10, V2 = 20, T1 = 300, T2 = 360;
  var ONE = "#BE123C", TWO = "#1D4ED8", X0 = 44, X1 = 376, Y0 = 196, Y1 = 26;

  function X(v) { return X0 + (X1 - X0) * (v - 6) / 18; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 3.5; }
  function bar(v, k) { return R * k / v / 100; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  // Warming takes 40 % of the way and expanding 60 %. Way 1 warms first, way 2 expands first.
  function now(way, g) {
    var first = way === 1, warm = first ? Math.min(1, g / 0.4) : Math.max(0, (g - 0.6) / 0.4);
    var grow = first ? Math.max(0, (g - 0.4) / 0.6) : Math.min(1, g / 0.6);
    return { v: V1 + (V2 - V1) * grow, k: T1 + (T2 - T1) * warm, warms: first ? g < 0.4 : g >= 0.6 };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = now(v.way, v.go / 100), u = 1.5 * R * (s.k - T1), w = -R * (v.way === 1 ? T2 : T1) * Math.log(s.v / V1);
      return { kelvin: s.k, heat: u - w, work: s.v === V1 ? 0 : w, energy: u, say: v.go >= 100 ? (v.way === 1 ? "one" : "two") : s.warms ? "warms" : "grows" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], s = now(v.way, v.go / 100), hex = v.way === 1 ? ONE : TWO, area = [], i, p;
      function curve(k) { var q = [], j; for (j = 0; j <= 40; j++) q.push(t.f2(X(V1 + j / 4)) + "," + t.f2(Y(bar(V1 + j / 4, k)))); return q.join(" "); }
      function at(q) { return t.f2(X(q.v)) + "," + t.f2(Y(bar(q.v, q.k))); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 1, 2, 3].forEach(function (y) {
        if (y) out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(y)) + '" x2="' + X1 + '" y2="' + t.f2(Y(y)) + '"/>');
        out.push(text("num", X0 - 6, Y(y) + 3.5, y, "end"));
      });
      [10, 15, 20].forEach(function (x) {
        out.push('<line class="grid" x1="' + t.f2(X(x)) + '" y1="' + Y0 + '" x2="' + t.f2(X(x)) + '" y2="' + Y1 + '"/>');
        out.push(text("num", X(x), Y0 + 14, x));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X0 + 8, Y1 - 10, vi ? "áp suất (bar)" : "pressure (bar)", "start"));
      out.push(text("lab", X1 + 8, Y0 + 32, vi ? "thể tích (L)" : "volume (L)", "end"));
      [T1, T2].forEach(function (k) { out.push('<polyline fill="none" stroke-width="1.1" stroke-dasharray="4 3" ' + ink("stroke", "#6B7280") + ' points="' + curve(k) + '"/>'); });
      out.push(text("num", X(20.3), Y(bar(20, 300)) + 12, "300 K", "start"));
      out.push(text("num", X(20.3), Y(bar(20, 360)) - 5, "360 K", "start"));
      if (s.v > V1) {
        area.push(t.f2(X(V1)) + "," + Y0);
        for (i = 0; i <= 30; i++) { p = V1 + (s.v - V1) * i / 30; area.push(t.f2(X(p)) + "," + t.f2(Y(bar(p, v.way === 1 ? T2 : T1)))); }
        area.push(t.f2(X(s.v)) + "," + Y0);
        out.push('<polygon points="' + area.join(" ") + '" fill="' + hex + '" fill-opacity="0.2"/>');
      }
      p = [];
      for (i = 0; i <= 50; i++) p.push(at(now(v.way, v.go / 100 * i / 50)));
      if (v.go >= 40 && v.way === 1) p.splice(Math.ceil(50 * 40 / v.go), 0, at({ v: V1, k: T2 }));
      if (v.go >= 60 && v.way === 2) p.splice(Math.ceil(50 * 60 / v.go), 0, at({ v: V2, k: T1 }));
      out.push('<polyline fill="none" stroke-width="2.6" ' + ink("stroke", hex) + ' points="' + p.join(" ") + '"/>');
      [[V1, T1], [V2, T2]].forEach(function (e) { out.push('<circle class="dot-b" r="3.4" cx="' + t.f2(X(e[0])) + '" cy="' + t.f2(Y(bar(e[0], e[1]))) + '"/>'); });
      out.push('<circle class="dot-a" r="5" cx="' + t.f2(X(s.v)) + '" cy="' + t.f2(Y(bar(s.v, s.k))) + '"/>');
      out.push(text("lab", X(V1) - 8, Y(bar(V1, T1)) + 16, vi ? "đầu" : "start", "end"));
      if (-m.work > 600) out.push(text("lab", (X(V1) + X(s.v)) / 2, Y(0.55), Math.round(-m.work) + " J"));
      return out.join("");
    }
  };
})());
