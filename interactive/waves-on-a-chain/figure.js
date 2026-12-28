/* M2, chapter 7: the orbital of a long chain for one k, cos(k a i) on atom i, and its place on the band, -2 cos(ka) above alpha in units of
   |beta|. See figure.yaml. */
chbFigure("waves-on-a-chain", (function () {

  var W = 460, H = 262, N = 9, X0 = 40, STEP = 47.5, Y = 62, PLUS = "#1D4ED8", MINUS = "#B45309", BAND = "#6D28D9";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex)); }
  function high(q) { return -2 * Math.cos(q); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = v.turn * Math.PI / 180;
      return { energy: high(q), atoms: v.turn > 0 ? 360 / v.turn : null,
        say: v.turn < 1 ? "bottom" : v.turn < 90 ? "binds" : v.turn < 91 ? "middle" : v.turn < 180 ? "pushes" : "top" };
    },
    draw: function (v, m, t) {
      var out = [], q = v.turn * Math.PI / 180, i, p = [], c, hex, bx = 150, bw = 220, by = 188, un = 25;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(line("grid", X0, Y, X0 + STEP * (N - 1), Y));
      for (i = 0; i <= 160; i++) p.push(t.f2(X0 + STEP * (N - 1) * i / 160) + "," + t.f2(Y - 38 * Math.cos(q * (N - 1) * i / 160)));
      out.push('<polyline fill="none" stroke-width="1.4" ' + ink("stroke", BAND) + ' points="' + p.join(" ") + '"/>');
      for (i = 0; i < N; i++) {
        c = Math.cos(q * i); hex = c > 0 ? PLUS : MINUS;
        if (Math.abs(c) < 0.05) { out.push('<circle r="2.4" ' + ink("fill", "#4B5563") + ' cx="' + t.f2(X0 + STEP * i) + '" cy="' + Y + '"/>'); continue; }
        out.push('<circle fill="' + hex + '" fill-opacity="0.35" stroke-width="1.2" ' + ink("stroke", hex) + ' cx="' + t.f2(X0 + STEP * i) + '" cy="' + Y + '" r="' + t.f2(20 * Math.abs(c)) + '"/>');
        if (Math.abs(c) > 0.4) out.push(text("num", X0 + STEP * i, Y + 4.5, c > 0 ? "+" : "−"));
      }
      out.push(line("axis", bx, by + 2 * un + 8, bx + bw + 14, by + 2 * un + 8), line("axis", bx, by + 2 * un + 8, bx, by - 2 * un - 10));
      [[-2, "α − 2β"], [0, "α"], [2, "α + 2β"]].forEach(function (g) { out.push(text("num", bx - 8, by + un * g[0] + 4, g[1], "end")); });
      p = [];
      for (i = 0; i <= 80; i++) p.push(t.f2(bx + bw * i / 80) + "," + t.f2(by - un * high(Math.PI * i / 80)));
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", BAND) + ' points="' + p.join(" ") + '"/>');
      out.push('<circle r="6" ' + ink("fill", "#111827") + ' cx="' + t.f2(bx + bw * v.turn / 180) + '" cy="' + t.f2(by - un * high(q)) + '"/>');
      out.push(text("num", bx, by + 2 * un + 22, "0"), text("num", bx + bw, by + 2 * un + 22, "π/a"), text("lab", bx + bw + 26, by + 2 * un + 12, '<tspan font-style="italic">k</tspan>', "start"));
      return out.join("");
    },
  };
})());
