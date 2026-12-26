/* O3, chapter 14: the bridge as a pass and as a valley, with a slider for the middle; see figure.yaml. */
chbFigure("lower-the-middle", (function () {
  var W = 420, H = 262, A = "#4C5FA8", B = "#8A6A2B", LOW = 206, UP = 3.2;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function energy(x, h) { return 50 * (x * x + 1) - Math.sqrt(1e4 * x * x + h * h); }
  function rest(h) { return h < 100 ? Math.sqrt(1 - h * h / 1e4) : 0; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pass = v.help < 100 ? 50 * (1 - v.help / 100) * (1 - v.help / 100) : 0;
      return { pass: pass, rest: 100 * rest(v.help), say: v.help >= 100 ? "one" : pass < 3 ? "low" : "two" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", h = v.help, r = rest(h), low = energy(r, h), hex = h < 100 ? A : B, pts = [], i, x, e;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function px(u) { return 222 + 98 * u; }
      function py(w) { return LOW - UP * w; }
      function text(x0, y0, s, where, style) {
        return '<text class="lab" x="' + t.f2(x0) + '" y="' + t.f2(y0) + '" text-anchor="' + (where || "middle") + '"' + (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
      }
      for (i = 0; i <= 200; i++) {
        x = -1.8 + 3.6 * i / 200;
        e = energy(x, h) - low;
        if (e <= 54) pts.push(t.f2(px(x)) + "," + t.f2(py(e)));
      }
      out.push('<line class="axis" x1="40" y1="24" x2="40" y2="222"/><line class="axis" x1="40" y1="222" x2="404" y2="222"/>');
      for (i = 0; i <= 50; i += 10) {
        out.push('<line class="tick" x1="36" y1="' + py(i) + '" x2="40" y2="' + py(i) + '"/><text class="num" x="32" y="' + t.f2(py(i) + 3.5) + '" text-anchor="end">' + i + "</text>");
      }
      out.push(text(8, 14, vi ? "năng lượng, kJ/mol" : "energy, kJ/mol", "start"));
      out.push('<polyline points="' + pts.join(" ") + '" style="fill:none;stroke-width:2.6;stroke-linejoin:round;' + ink("stroke", hex) + '"/>');
      out.push((h < 100 ? [-r, r] : [0]).map(function (u) {
        return '<circle cx="' + t.f2(px(u)) + '" cy="' + t.f2(py(0) - 10) + '" r="9" style="stroke:none;' + ink("fill", hex) + '"/><text x="' + t.f2(px(u)) + '" y="' + t.f2(py(0) - 6.4) + '" text-anchor="middle" font-size="9" fill="#FFFFFF">C6</text>';
      }).join(""));
      if (m.pass > 0) {
        out.push('<circle cx="' + px(0) + '" cy="' + t.f2(py(m.pass)) + '" r="4" style="stroke:none;' + ink("fill", hex) + '"/>');
        out.push(text(px(0), Math.min(py(m.pass) - 12, py(0) - 32), vi ? "cầu nối là đèo" : "the bridge is a pass", "middle", ink("fill", hex)));
      } else {
        out.push(text(px(0), py(0) - 32, vi ? "cầu nối là thung lũng" : "the bridge is a valley", "middle", ink("fill", hex)));
      }
      out.push(text(px(-1), 238, "C1") + text(px(1), 238, "C2") + text(px(0), 238, vi ? "giữa" : "middle"));
      out.push(text(px(0), 256, vi ? "vị trí của C6" : "place of C6"));
      return out.join("");
    },
  };
})());
